"""Run IGRIS locally with python -m igris."""
from contextlib import contextmanager
import argparse
import hashlib
import json
import mimetypes
import os
import platform
import secrets
import shutil
import sqlite3
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit

from . import adapters
from .production import assign, create, decision, graph, import_skills, reference_project, refresh, transition
from .storage import (LIMIT, REGISTERS, ROOT, Studio, check, event, events, now, project, record,
                      required, save_task, skills, snapshot, tasks, uid, unpack_file)

WEB = Path(__file__).parent / "web"


def bootstrap(studio, db):
    cfg = adapters.configuration(studio)
    return {"projects":[project(db,r[0]) for r in db.execute("SELECT id FROM projects ORDER BY created DESC")],
            "skills":list(skills(db).values()), "stages":studio.catalog["stages"], "registers":REGISTERS,
            "settings":adapters.settings(db), "providers":adapters.providers(cfg),
            "connections":[{"name":n,"transport":v.get("transport","Streamable HTTP"),"allowed_tools":v.get("allowed_tools",[])}
                           for n,v in cfg["mcp"].items()], "catalog_tools":studio.tools,
            "codex_installed":bool(shutil.which("codex.exe" if os.name=="nt" else "codex")),
            "hardware":{"system":platform.system(),"cpu_threads":os.cpu_count(),"free_bytes":shutil.disk_usage(studio.home).free}}


def command(studio, db, d):
    op, pid = d["op"], d.get("project","")
    if pid:
        project(db,pid)
    if op == "create":
        return create(studio,db,d)
    if op == "demo":
        n = "vr-business-analyst"
        pid = create(studio,db,{"name":"Demo · Aurora training cell","category":"Industrial VR training",
                         "client":"Demo studio","selected":[n,"industrial-domain-researcher"],
                         "objective":"Demonstrate a reviewed requirements handoff.","concept":"Synthetic training brief."},True)
        decision(db,pid,{"id":"STAGE-1","actor":"Demo owner","decision":"Approve","evidence":"Synthetic authorization"})
        t = tasks(db,pid)[0]
        transition(db,pid,{"task":t["id"],"actor":"Demo author","action":"start"})
        t = tasks(db,pid)[0]
        t["outputs"] = [studio.add_file(db,pid,"requirements.md",b"# Training outcomes\n\nIdentify the inspection point.",t["id"],n)]
        save_task(db,t)
        transition(db,pid,{"task":t["id"],"actor":"Demo author","action":"submit"})
        transition(db,pid,{"task":t["id"],"actor":"Demo reviewer","action":"accept","evidence":"Synthetic comparison against the demo brief"})
        transition(db,pid,{"task":tasks(db,pid)[1]["id"],"actor":"Demo author","action":"start"})
        return pid
    if op == "settings":
        check(isinstance(d["offline"],bool),"Invalid offline setting")
        if d["offline"]:
            check(not any(json.loads(r[0]).get("job") for r in db.execute("SELECT data FROM tasks")),
                  "Wait for the active provider job to finish before switching offline")
        db.execute("INSERT OR REPLACE INTO settings VALUES('offline',?)",(json.dumps(d["offline"]),))
        return True
    if op == "import":
        return import_skills(studio,db,d)
    if op == "skill":
        catalog = skills(db)
        s = catalog[d["name"]]
        if d.get("test"):
            graph(catalog,[s["name"]])
            check(s["registered"] and db.execute("SELECT 1 FROM versions WHERE name=? AND version=?", (s["name"],s["version"])).fetchone(),
                  "No registered definition for this version")
            s["validation_status"] = "STRUCTURE_CHECKED"
        else:
            stage = int(d["stage"])
            check(stage in {r["stage"] for r in studio.catalog["stages"]} and isinstance(d["enabled"],bool),"Invalid skill configuration")
            check(isinstance(d["dependencies"],list) and set(d["dependencies"]) <= catalog.keys(),"Unknown dependency")
            s.update(stage=stage,enabled=d["enabled"],dependencies=d["dependencies"])
            graph(catalog,[s["name"]])
        s["overrides"] = {k:s[k] for k in ("enabled","stage","dependencies","validation_status")}
        db.execute("UPDATE skills SET data=? WHERE name=?",(json.dumps(s),s["name"]))
        for row in db.execute("SELECT id FROM projects").fetchall():
            refresh(db,row[0])
        event(db,"","SkillValidated" if d.get("test") else "SkillConfigured",s["name"],skill=s["name"])
        return True
    check(pid,"Select a project")
    if op == "requestApproval":
        subject = required(d,"task")
        t = next((t for t in tasks(db,pid) if t["id"]==subject),None)
        check(t and t["status"] not in {"Completed","Skipped"}, "Select an outstanding assignment")
        category,actor = required(d,"category"),required(d,"actor")
        rid=uid("APR")
        record(db,pid,"approvals",rid,{"title":required(d,"title"),"category":category,"authority":"Project owner",
               "requester":actor,"related_task":subject,"stage":t["stage"],"scope":[t["skill"]],"status":"Pending",
               **{k:d.get(k,"") for k in ("evidence","alternatives","recommendation","risks")}})
        event(db,pid,"ApprovalRequested",category,subject,t["skill"],record=rid)
        refresh(db,pid)
        return rid
    if op == "decision":
        decision(db,pid,d)
    elif op == "workflow":
        ids=d.get("inputs",[])
        check(isinstance(ids,list) and all(db.execute("SELECT 1 FROM artifacts WHERE project=? AND id=?",(pid,a)).fetchone() for a in ids),
              "Select inputs from this project")
        return assign(db,pid,d,ids)
    elif op == "reveal":
        check(os.name=="nt","Open location is available on Windows")
        a=db.execute("SELECT hash FROM artifacts WHERE project=? AND id=?",(pid,d["id"])).fetchone()
        check(a,"Unknown artifact")
        import subprocess
        subprocess.Popen(["explorer.exe","/select,"+str(studio.blobs/a["hash"])])
    elif op == "task":
        transition(db,pid,d)
    elif op == "stage":
        stage = int(d["stage"])
        started=[]
        for t in tasks(db,pid):
            if t["stage"]==stage and t["status"]=="Ready":
                try:
                    started.append(transition(db,pid,{**d,"action":"start","task":t["id"]}))
                except ValueError as exc:
                    if "shared production tool" not in str(exc):
                        raise
        check(started,"No eligible tasks in this stage")
        return started
    elif op == "upload":
        tid = d.get("task")
        t = next((x for x in tasks(db,pid) if x["id"]==tid),None)
        check(not tid or t and t["status"]=="Running" and not t.get("job"),"Outputs require a running manual assignment")
        actor = required(d,"actor") if t else None
        aid=studio.add_file(db,pid,*unpack_file(d),tid,t["skill"] if t else None,meta={"requirement":d.get("requirement",""),"dependencies":t["inputs"] if t else []})
        if t:
            t["outputs"].append(aid)
            if actor.casefold() not in t["authors"]:
                t["authors"].append(actor.casefold())
            save_task(db,t)
        return aid
    elif op == "record":
        kind=required(d,"kind")
        check(kind!="approvals","Use the approval center")
        rid = required(d,"id")
        record(db,pid,kind,rid,{"title":required(d,"title"),"detail":d.get("detail",""),"status":d.get("status","Proposed")})
        event(db,pid,"RecordUpdated",rid,register=kind)
    elif op == "editProject":
        p = project(db,pid)
        info={**p["info"],**{k:d[k] for k in ("objective","description","deadline","client","mode") if k in d}}
        db.execute("UPDATE projects SET name=?,info=? WHERE id=?", (required(d,"name"),json.dumps(info),pid))
        event(db,pid,"ProjectUpdated",d["name"])
    else:
        raise ValueError("Unknown operation")
    return True


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "IGRIS/1"

    def send(self, value, mime="application/json", code=200, download=None):
        raw = value if isinstance(value,bytes) else json.dumps(value,ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type",mime)
        self.send_header("Content-Length",str(len(raw)))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Referrer-Policy","no-referrer")
        self.send_header("Content-Security-Policy","default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' blob:; connect-src 'self' blob: data:; frame-src 'self' blob:; font-src 'self'; base-uri 'none'; frame-ancestors 'self'")
        if download:
            self.send_header("Content-Disposition","attachment; filename*=UTF-8''"+quote(download,safe=""))
        self.end_headers()
        self.wfile.write(raw)

    def guard(self, write=False):
        port=self.server.server_port
        hosts={f"localhost:{port}",f"127.0.0.1:{port}"}
        check(self.headers.get("Host") in hosts,"Local host required")
        if write:
            check(self.headers.get("Origin") in {"http://"+h for h in hosts} and
                  secrets.compare_digest(self.headers.get("X-Studio-Token",""),self.server.token),"Local session required")

    def do_GET(self):
        try:
            self.guard()
            u=urlsplit(self.path)
            q={k:v[0] for k,v in parse_qs(u.query).items()}
            if not u.path.startswith("/api/"):
                allowed={"/":"index.html","/app.js":"app.js","/model.js":"model.js","/studio.css":"studio.css","/logo.svg":"logo.svg"}
                if u.path not in allowed:
                    return self.send({"error":"Not found"},code=404)
                f=WEB/allowed[u.path]
                return self.send(f.read_bytes(),mimetypes.guess_type(f.name)[0] or "text/plain")
            studio=self.server.studio
            if u.path=="/api/live":
                return self.stream(q)
            with studio.connect() as db:
                if u.path=="/api/bootstrap":
                    return self.send({**bootstrap(studio,db),"token":self.server.token})
                if u.path=="/api/skill":
                    rows=db.execute("SELECT * FROM versions WHERE name=? ORDER BY rowid DESC",(q["name"],)).fetchall()
                    return self.send([{**dict(r),"files":list(json.loads(r["files"]))} for r in rows])
                if u.path=="/api/skill-file":
                    row=db.execute("SELECT files FROM versions WHERE name=? AND version=?",(q["name"],q["version"])).fetchone()
                    check(row,"Unknown skill version")
                    files=json.loads(row[0])
                    path=q["path"]
                    check(path in files,"Unknown package file")
                    if isinstance(files,dict):
                        file=studio.blobs/files[path]
                    else:
                        base=(ROOT/"skills/production"/q["name"]).resolve()
                        file=(base/path).resolve()
                        check(file.is_file() and file.is_relative_to(base),"Package file unavailable")
                    check(file.stat().st_size<=1024*1024,"Use the local package for large reference files")
                    return self.send({"text":file.read_bytes().decode("utf-8",errors="replace")})
                pid=q["project"]
                project(db,pid)
                if u.path=="/api/project":
                    return self.send(snapshot(db,pid))
                if u.path=="/api/export":
                    return self.send(studio.package(db,pid),"application/zip",download=pid+".zip")
                if u.path in {"/api/file","/api/preview"}:
                    row=db.execute("SELECT * FROM artifacts WHERE project=? AND id=?",(pid,q["id"])).fetchone()
                    check(row,"Artifact not found")
                    if u.path=="/api/preview":
                        return self.send({"text":row["preview"],"local_path":str(studio.blobs/row["hash"])})
                    mime=mimetypes.guess_type(row["name"])[0] or "application/octet-stream"
                    safe=mime.startswith(("audio/","video/")) or mime in {"image/png","image/jpeg","image/webp","image/gif","application/pdf"}
                    return self.send((studio.blobs/row["hash"]).read_bytes(),mime if safe else "application/octet-stream",
                                     download=row["name"] if not safe or "download" in q else None)
                self.send({"error":"Not found"},code=404)
        except (ConnectionError,OSError):
            return
        except (ValueError,KeyError,TypeError,sqlite3.Error) as exc:
            self.send({"error":str(exc)},code=400)

    def stream(self,q):
        pid=q.get("project","")
        last=int(self.headers.get("Last-Event-ID") or q.get("after",0))
        self.send_response(200)
        self.send_header("Content-Type","text/event-stream")
        self.send_header("Cache-Control","no-cache")
        self.send_header("Connection","close")
        self.end_headers()
        for tick in range(60):
            with self.server.studio.connect() as db:
                rows=events(db,pid,last)
            for row in rows:
                self.wfile.write(f"id: {row['id']}\ndata: {json.dumps(row)}\n\n".encode())
                last=row["id"]
            if tick%10==0:
                self.wfile.write(b": heartbeat\n\n")
            self.wfile.flush()
            time.sleep(1)
        self.close_connection=True

    def do_POST(self):
        try:
            self.guard(True)
            check(self.path=="/api/command" and self.headers.get_content_type()=="application/json","JSON command required")
            size=int(self.headers.get("Content-Length",0))
            check(0<size<=LIMIT*2,"Request exceeds size limit")
            d=json.loads(self.rfile.read(size))
            check(isinstance(d,dict),"Invalid command")
            # Scope retries by project and operation, including commands that return project data.
            key=json.dumps([d.get("project",""),d["op"],required(d,"request_id")])
            studio=self.server.studio
            with self.server.command_lock:
                with studio.connect() as db:
                    existing=db.execute("SELECT result FROM requests WHERE key=?",(key,)).fetchone()
                    if existing:
                        return self.send({"result":json.loads(existing[0])})
                    offline=adapters.settings(db)["offline"]
                if d["op"] in {"probe","call","models","dispatch"}:
                    cfg=adapters.configuration(studio)
                    pid=required(d,"project")
                    with studio.connect() as db:
                        project_mode = project(db,pid)["info"].get("mode")
                    name=required(d,"connection")
                    offline = offline or project_mode == "Offline"
                    if d["op"]=="dispatch":
                        result=adapters.job(studio,pid,d["task"],required(d,"actor"),name,d.get("confirmed"))
                    elif d["op"]=="models":
                        result=adapters.models(cfg["providers"][name],offline)
                    else:
                        conn=cfg["mcp"][name]
                        check(d["op"]=="probe" or d.get("confirmed") is True and required(d,"actor"),"Explicit operator authorization required")
                        if d["op"]=="call":
                            tid=required(d,"task")
                            with studio.connect() as db:
                                t=next((t for t in tasks(db,pid) if t["id"]==tid),None)
                                check(t and t["status"]=="Running" and name in t["resources"],"Tool requires a matching running assignment")
                                from .production import authorized, gates
                                check(authorized(t,gates(db,pid),{u["skill"]:u for u in tasks(db,pid)}),
                                      "Human approval changed since the task started")
                        with studio.connect(True) as db:
                            if d["op"]=="call":
                                db.execute("INSERT INTO requests VALUES(?,?)",(key,json.dumps({"state":"Outcome unconfirmed; inspect the tool before repeating."})))
                            event(db,pid,"ToolCallStarted",name, d.get("task"), operation=d.get("tool","tools/list"))
                        try:
                            result=adapters.mcp(conn,offline,d["op"],{"name":d.get("tool"),"arguments":d.get("arguments",{})})
                        except Exception as exc:
                            with studio.connect(True) as db:
                                event(db,pid,"ToolCallFailed",f"{name} · {type(exc).__name__}",d.get("task"))
                            raise ValueError("MCP request failed. Check endpoint, transport and permissions.") from exc
                        with studio.connect(True) as db:
                            evidence={}
                            if d["op"]=="call":
                                # Keep a verifiable receipt without persisting arbitrary tool output or credentials.
                                digest=hashlib.sha256(json.dumps(result,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
                                evidence={"result_sha256":digest,"result_types":[c.get("type") for c in result.get("content",[]) if isinstance(c,dict)],
                                          "actor":d["actor"]}
                            event(db,pid,"ToolCallCompleted",name,d.get("task"),operation=d.get("tool","tools/list"),
                                  tools=[item["name"] for item in result.get("tools",[])],**evidence)
                            if d["op"]=="call":
                                receipt={"completed":True,**evidence}
                                db.execute("UPDATE requests SET result=? WHERE key=?",(json.dumps(receipt),key))
                    if d["op"]!="call":
                        with studio.connect(True) as db:
                            db.execute("INSERT OR REPLACE INTO requests VALUES(?,?)",(key,json.dumps(result)))
                else:
                    with studio.connect(True) as db:
                        result=command(studio,db,d)
                        db.execute("INSERT INTO requests VALUES(?,?)",(key,json.dumps(result)))
            self.send({"result":result})
        except (ValueError,TypeError,KeyError,StopIteration,sqlite3.Error,UnicodeError,OSError) as exc:
            self.send({"error":str(exc)[:500]},code=400)

    def log_message(self,fmt,*args):
        pass


@contextmanager
def exclusive_home(home):
    """Only the owning process may recover interrupted workers."""
    root = Path(home)
    root.mkdir(parents=True, exist_ok=True)
    with (root / "studio.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise SystemExit("A studio already owns this data directory.") from exc
        yield


def serve(home,port=8765,open_browser=False,seed=True):
    try:
        with exclusive_home(home):
            run_server(home,port,open_browser,seed)
    except SystemExit:
        location = Path(home) / "listen-port"
        if open_browser and location.is_file():
            active_port=int(location.read_text(encoding="ascii"))
            if 0<active_port<65536:
                webbrowser.open(f"http://127.0.0.1:{active_port}")
                return
        raise


def run_server(home,port,open_browser,seed):
    http=ThreadingHTTPServer(("127.0.0.1",port),Handler)
    studio=Studio(home)
    http.studio, http.token, http.command_lock=studio,secrets.token_hex(32),threading.RLock()
    with studio.connect(True) as db:
        if seed:
            reference_project(studio,db)
        for row in db.execute("SELECT data FROM tasks").fetchall():
            t=json.loads(row[0])
            if t.pop("job",None):
                t.update(status="Failed",error="Worker interrupted by studio shutdown",completed=now())
                save_task(db,t)
                event(db,t["project"],"TaskFailed",t["error"],t["id"],t["skill"],"Failed")
    address=f"http://127.0.0.1:{http.server_port}"
    location=studio.home/"listen-port"
    location.write_text(str(http.server_port),encoding="ascii")
    print(f"IGRIS Neural Production Studio · {address}",flush=True)
    if open_browser:
        webbrowser.open(address)
    try:
        http.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        location.unlink(missing_ok=True)
        http.server_close()


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home",type=Path,default=ROOT/".igris")
    parser.add_argument("--port",type=int,default=8765)
    parser.add_argument("--open",action="store_true")
    parser.add_argument("--no-seed", action="store_true", help="Start without the bundled reference project")
    args=parser.parse_args()
    serve(args.home,args.port,args.open,not args.no_seed)
