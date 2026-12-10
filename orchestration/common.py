import hashlib
import json
from pathlib import Path

from skills.registry import validate as registry

require = registry.require
ROOT = registry.ROOT
RELEASE = "vr-release-engineer"
BUILD = "vr-build-engineer"
QA = ("vr-functional-qa-engineer", "vr-visual-qa-engineer", "vr-device-qa-engineer",
      "vr-performance-qa-engineer", "vr-regression-qa-engineer")
RELEASE_ROLES = {RELEASE, BUILD, *QA}


def digest(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode()).hexdigest()


def artifact(location):
    path = registry.local_path(location)
    require(path.stat().st_size > 0, f"Empty evidence file: {location}")
    require(path.suffix not in {".sqlite3", ".sqlite3-journal"}, "Runtime database is not evidence")
    with path.open("rb") as stream:
        sha = hashlib.file_digest(stream, "sha256").hexdigest()
    return {"path": location, "sha256": sha}


def strings(values, label, nonempty=True):
    require(isinstance(values, list) and (values or not nonempty), f"Expected an array for {label}")
    require(all(isinstance(v, str) and v.strip() for v in values), f"Empty or invalid {label}")
    require(len(set(values)) == len(values), f"Duplicate {label}")
    return values


def knowledge_path(knowledge):
    path = Path(knowledge).resolve()
    folder = path.parent.parent
    require(folder.parent == ROOT / "projects" and path == folder / "knowledge" / "project-knowledge.json",
            "Use the project's canonical knowledge file")
    return path
