"""Local catalog, immutable artifact storage and transactional studio events."""
import base64
import hashlib
import io
import json
import mimetypes
import re
import shutil
import sqlite3
import subprocess
import uuid
import zipfile
from contextlib import contextmanager, closing
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree

from skills.registry import validate as registry

ROOT = registry.ROOT
LIMIT = 32 * 1024 * 1024
REGISTERS = ("requirements", "decisions", "assumptions", "components", "research", "product_claims",
             "concepts", "experience_states", "interactions", "events", "visual_references",
             "architecture", "assets", "performance_budgets", "risks", "defects", "approvals")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def uid(prefix):
    return prefix + "-" + uuid.uuid4().hex[:14]


def check(ok, message):
    if not ok:
        raise ValueError(message)


def required(obj, key):
    value = obj.get(key)
    check(isinstance(value, str) and value.strip(), f"Enter {key.replace('_', ' ')}")
    return value.strip()


def unpack_file(obj):
    data = base64.b64decode(obj["data"], validate=True)
    check(0 < len(data) <= LIMIT, "File must be between 1 byte and 32 MiB")
    name = required(obj, "name")
    check(Path(name).name == name and not re.search(r'[\x00-\x1f/\\:]', name), "Invalid file name")
    return name, data


def entries(data):
    """Inspect names and sizes before reading. No archive member is extracted to disk."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            files = z.infolist()
            check(len(files) <= 2000 and sum(i.file_size for i in files) <= LIMIT, "Archive exceeds import limits")
            result = {}
            for item in files:
                name = item.filename
                path = PurePosixPath(name)
                check(not path.is_absolute() and ".." not in path.parts and not re.search(r'[\\:\x00-\x1f]', name)
                      and (item.external_attr >> 28) != 10 and not item.flag_bits & 1, "Unsafe archive member")
                if not item.is_dir():
                    check(name not in result, "Duplicate archive member")
                    result[name] = z.read(item)
            return result
    except (zipfile.BadZipFile, RuntimeError, NotImplementedError) as exc:
        raise ValueError("Unreadable archive") from exc


def extract_text(name, data):
    ext = Path(name).suffix.lower()
    if ext in {".md", ".txt", ".json", ".yaml", ".yml", ".log", ".csv"}:
        return data[:1000000].decode("utf-8-sig", errors="replace")
    if ext == ".docx":
        xml = entries(data).get("word/document.xml", b"")
        check(xml and b"<!DOCTYPE" not in xml.upper(), "Unsupported Word document")
        try:
            root = ElementTree.fromstring(xml)
        except ElementTree.ParseError as exc:
            raise ValueError("Invalid Word document") from exc
        return "\n".join("".join(p.itertext()) for p in root.findall(".//{*}p"))[:1000000]
    if ext == ".pdf":
        binary = shutil.which("pdftotext") or Path("C:/Program Files/Git/mingw64/bin/pdftotext.exe")
        if Path(binary).is_file():
            try:
                proc = subprocess.run([str(binary), "-f", "1", "-l", "100", "-enc", "UTF-8", "-", "-"],
                                      input=data, capture_output=True, timeout=12)
                return proc.stdout[:1000000].decode("utf-8", errors="replace") if not proc.returncode else ""
            except (OSError, subprocess.TimeoutExpired):
                return ""
    return ""


SCHEMA = """
CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS projects(id TEXT PRIMARY KEY, name TEXT, info TEXT, created TEXT, demo INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS skills(name TEXT PRIMARY KEY, data TEXT);
CREATE TABLE IF NOT EXISTS versions(name TEXT, version TEXT, definition TEXT, files TEXT, PRIMARY KEY(name,version));
CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY, project TEXT, skill TEXT, data TEXT, UNIQUE(project,skill));
CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, project TEXT, task TEXT, skill TEXT, type TEXT, at TEXT,
 status TEXT, summary TEXT, artifact TEXT, meta TEXT);
CREATE INDEX IF NOT EXISTS event_project ON events(project,id);
CREATE TABLE IF NOT EXISTS artifacts(id TEXT PRIMARY KEY, project TEXT, name TEXT, hash TEXT, size INTEGER, version INTEGER,
 task TEXT, skill TEXT, at TEXT, preview TEXT, meta TEXT);
CREATE TABLE IF NOT EXISTS records(project TEXT, kind TEXT, id TEXT, version INTEGER, data TEXT, at TEXT,
 PRIMARY KEY(project,kind,id,version));
CREATE TABLE IF NOT EXISTS requests(key TEXT PRIMARY KEY, result TEXT);
"""


class Studio:
    def __init__(self, home):
        self.home = Path(home).resolve()
        self.blobs = self.home / "files"
        self.blobs.mkdir(parents=True, exist_ok=True)
        self.db = self.home / "studio.sqlite3"
        self.catalog = registry.read_json(registry.REGISTRY / "skills.json")
        self.tools = registry.read_json(registry.REGISTRY / "tool-capabilities.json")["tools"]
        with self.connect() as db:
            db.executescript(SCHEMA)
            db.execute("PRAGMA journal_mode=WAL")
            db.execute("BEGIN IMMEDIATE")
            for row in self.catalog["skills"]:
                source = (ROOT / row["skill_path"]).resolve()
                existing = db.execute("SELECT data FROM skills WHERE name=?", (row["name"],)).fetchone()
                if existing and json.loads(existing[0]).get("origin") == "import":
                    continue
                old = json.loads(existing[0]) if existing else {}
                skill = {**row, "enabled": old.get("enabled", True), "registered": source.is_file(),
                         "origin": "registry", "overrides": old.get("overrides", {})}
                skill.update(skill["overrides"])
                db.execute("INSERT OR REPLACE INTO skills VALUES (?,?)", (row["name"], json.dumps(skill)))
                if source.is_file():
                    prior = db.execute("SELECT definition,files FROM versions WHERE name=? AND version=?",
                                       (row["name"],row["version"])).fetchone()
                    if prior and isinstance(json.loads(prior["files"]),dict):
                        continue
                    definition = prior["definition"] if prior else source.read_text(encoding="utf-8-sig")
                    files = {p.relative_to(source.parent).as_posix(): self.store(p.read_bytes())
                             for p in source.parent.rglob("*") if p.is_file() and p.resolve().is_relative_to(source.parent)}
                    files["SKILL.md"] = self.store(definition.encode())
                    db.execute("INSERT OR REPLACE INTO versions VALUES(?,?,?,?)",
                               (row["name"],row["version"],definition,json.dumps(files)))
            db.execute("INSERT OR IGNORE INTO settings VALUES('offline','true')")
            db.commit()

    @contextmanager
    def connect(self, write=False):
        with closing(sqlite3.connect(self.db, timeout=15, isolation_level=None)) as db:
            db.row_factory = sqlite3.Row
            if write:
                db.execute("BEGIN IMMEDIATE")
            try:
                yield db
                db.commit()
            except BaseException:
                db.rollback()
                raise

    def store(self, data):
        digest = hashlib.sha256(data).hexdigest()
        path = self.blobs / digest
        if not path.exists():
            tmp = self.blobs / uid("tmp")
            tmp.write_bytes(data)
            tmp.replace(path)
        return digest

    def add_file(self, db, pid, name, data, task=None, skill=None, meta=None):
        digest = self.store(data)
        version = db.execute("SELECT COALESCE(MAX(version),0)+1 FROM artifacts WHERE project=? AND name=?",
                             (pid, name)).fetchone()[0]
        aid = uid("ART")
        db.execute("INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                   (aid, pid, name, digest, len(data), version, task, skill, now(), extract_text(name, data),
                    json.dumps(meta or {})))
        event(db, pid, "ArtifactGenerated" if task else "ArtifactRegistered", name, task, skill, artifact=aid)
        return aid

    def package(self, db, pid):
        snap = snapshot(db, pid)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("manifest.json", json.dumps(snap, indent=2, ensure_ascii=False))
            for art in snap["artifacts"]:
                z.write(self.blobs / art["hash"], f"artifacts/{art['id']}/{art['name']}")
        return buf.getvalue()


def event(db, pid, kind, summary, task=None, skill=None, status="", artifact=None, **meta):
    db.execute("INSERT INTO events(project,task,skill,type,at,status,summary,artifact,meta) VALUES(?,?,?,?,?,?,?,?,?)",
               (pid, task, skill, kind, now(), status, summary, artifact, json.dumps(meta)))


def project(db, pid):
    row = db.execute("SELECT * FROM projects WHERE id=?", (pid,)).fetchone()
    check(row, "Project not found")
    return {**dict(row), "info": json.loads(row["info"])}


def tasks(db, pid):
    return [json.loads(r[0]) for r in db.execute("SELECT data FROM tasks WHERE project=? ORDER BY rowid", (pid,))]


def save_task(db, task):
    db.execute("INSERT INTO tasks VALUES(?,?,?,?) ON CONFLICT(id) DO UPDATE SET data=excluded.data",
               (task["id"], task["project"], task["skill"], json.dumps(task)))


def skills(db):
    return {r[0]: json.loads(r[1]) for r in db.execute("SELECT name,data FROM skills ORDER BY rowid")}


def events(db, pid, after=0):
    return [{**dict(r), "meta": json.loads(r["meta"])} for r in db.execute(
        "SELECT * FROM events WHERE project=? AND id>? ORDER BY id", (pid, after))]


def snapshot(db, pid):
    p = project(db, pid)
    arts = [{**dict(r), "meta": json.loads(r["meta"]), "mime": mimetypes.guess_type(r["name"])[0] or "application/octet-stream"}
            for r in db.execute("SELECT id,project,name,hash,size,version,task,skill,at,meta FROM artifacts WHERE project=? ORDER BY rowid DESC", (pid,))]
    rows = [{**dict(r), "data": json.loads(r["data"])} for r in db.execute(
        "SELECT * FROM records WHERE project=? ORDER BY rowid DESC", (pid,))]
    journal=events(db,pid)
    verdicts={aid: e["meta"]["verdict"] for e in journal if e["type"]=="ValidationCompleted"
              for aid in e["meta"].get("artifacts",[])}
    for a in arts:
        a["review_status"]={"accept":"Accepted","reject":"Rejected"}.get(verdicts.get(a["id"]),
                              "Awaiting review" if a["task"] else "Source material")
    return {"project": p, "tasks": tasks(db, pid), "events": journal, "artifacts": arts, "records": rows}


def record(db, pid, kind, rid, data):
    check(kind in REGISTERS, "Unknown knowledge register")
    version = db.execute("SELECT COALESCE(MAX(version),0)+1 FROM records WHERE project=? AND kind=? AND id=?",
                         (pid, kind, rid)).fetchone()[0]
    db.execute("INSERT INTO records VALUES(?,?,?,?,?,?)", (pid, kind, rid, version, json.dumps(data), now()))
