"""Studio work orders use the workbench dependency graph and immutable skill snapshots."""
import json
import re
from pathlib import Path, PurePosixPath
from types import SimpleNamespace

from orchestration.dependencies import dependencies, resolve_graph
from orchestration.common import BUILD, QA, RELEASE
from .storage import (ROOT, check, entries, event, now, project, record, registry, required,
                      save_task, skills, tasks, uid, unpack_file)

FINAL = {"Completed", "Skipped"}
DECISIONS = {"Approve", "Reject", "Request revision", "Approve with conditions", "Defer"}


def graph(catalog, targets):
    check(isinstance(targets, list) and all(n in catalog for n in targets), "Unknown workflow skill")
    plan = SimpleNamespace(skills=catalog, targets=list(dict.fromkeys(targets)), assignments={}, reuse={})
    plan.dependencies = lambda name: dependencies(plan, name)
    resolve_graph(plan)
    return [(n, plan.dependencies(n)) for n in plan.tasks]


def create(studio, db, data, demo=False):
    name = required(data, "name")
    pid = uid("DEMO" if demo else "PRJ")
    info = {k: data[k] for k in ("client", "description", "category", "objective", "concept", "engine", "engineVersion",
            "platform", "device", "fps", "input", "constraints", "deadline", "team", "paths", "brand", "workflow",
            "mode", "optional", "retries") if k in data}
    info["retries"] = max(0, min(10, int(2 if info.get("retries") in (None,"") else info["retries"])))
    db.execute("INSERT INTO projects VALUES(?,?,?,?,?)", (pid, name, json.dumps(info), now(), int(demo)))
    event(db, pid, "ProjectCreated", name)
    sources = [studio.add_file(db, pid, *unpack_file(f)) for f in data.get("files", [])]
    if info.get("concept"):
        sources.append(studio.add_file(db, pid, "concept-note.md", info["concept"].encode()))
    assign(db,pid,data,sources)
    return pid


def assign(db, pid, data, sources):
    info=project(db,pid)["info"]
    catalog=skills(db)
    existing={t["skill"]:t for t in tasks(db,pid)}
    targets=list(dict.fromkeys([*existing,*data.get("selected",[])]))
    ordered=graph(catalog,targets)
    if RELEASE in dict(ordered):
        for n in {*QA, BUILD, RELEASE}:
            prior=existing.get(n)
            check(not prior or prior["status"]!="Skipped","A skipped mandatory task prevents extending this workflow to release")
            check(not prior or prior["status"]!="Completed" or prior.get("candidate"),
                  "Release requires fresh candidate-specific build and QA assignments")
    added=[]
    for n, deps in ordered:
        if n in existing:
            old=existing[n]
            check(old["dependencies"]==deps or old["attempt"]==0,
                  "Workflow change would alter dependencies of previously started work")
            if old["dependencies"]!=deps:
                old["dependencies"]=deps
                save_task(db,old)
            continue
        s = catalog[n]
        check(s["enabled"] and s["registered"], f"Disabled or missing skill: {n}")
        t = {"id": uid("TSK"), "project": pid, "skill": n, "stage": s["stage"], "version": s["version"],
             "skill_id": s["skill_id"], "inputs": list(sources), "outputs": [], "dependencies": deps, "status": "Pending", "priority": "Normal",
             "parent": None, "attempt": 0, "created": now(), "started": None, "completed": None, "error": "",
             "review": "", "objective": info.get("objective") or s["responsibility"],
             "resources": s["required_tools"], "optional": n in info.get("optional", []),
             "required_outputs": s["outputs"], "authors": [], "history": []}
        save_task(db, t)
        added.append(n)
        event(db, pid, "TaskCreated", n, t["id"], n, "Pending")
    for s in sorted({catalog[n]["stage"] for n in added}):
        record(db, pid, "approvals", f"STAGE-{s}", {"title": f"Stage {s:02} authorization", "status": "Pending",
                "stage": s, "authority": "Project owner", "scope": [n for n, _ in ordered if catalog[n]["stage"] == s]})
        event(db, pid, "ApprovalRequested", f"Stage {s:02} authorization", stage=s)
    refresh(db, pid)
    return added


def gates(db, pid):
    rows = db.execute("SELECT id,data FROM records WHERE project=? AND kind='approvals' ORDER BY version", (pid,))
    return {r["id"]: json.loads(r["data"]) for r in rows}


def authorized(t, approvals, roster):
    lineage={}
    pending=[t]
    while pending:
        node=pending.pop()
        if node["skill"] in lineage:
            continue
        lineage[node["skill"]]=node
        pending.extend(roster[d] for d in node["dependencies"] if d in roster)
    subjects={node["id"] for node in lineage.values()}
    if any(a.get("related_task") in subjects and a.get("status")!="Approve" for a in approvals.values()):
        return False
    if any(approvals.get(f"STAGE-{node['stage']}", {}).get("status")!="Approve" for node in lineage.values()):
        return False
    if t["stage"]>1 and t["project"]=="MOTUL-VR-001" and approvals.get("APR-001",{}).get("status") not in {"Approve","approved"}:
        return False
    if RELEASE in lineage:
        candidate=roster.get(BUILD,{}).get("candidate")
        if not candidate or approvals.get("RELEASE-"+candidate,{}).get("status")!="Approve":
            return False
    return True


def refresh(db, pid):
    rows = {t["skill"]: t for t in tasks(db, pid)}
    approvals = gates(db, pid)
    enabled = {n for n, s in skills(db).items() if s["enabled"] and s["registered"]}
    for n, t in rows.items():
        if t["status"] not in {"Ready", "Pending", "Blocked", "Awaiting Approval"}:
            continue
        waiting = [d for d in t["dependencies"] if rows[d]["status"] not in FINAL]
        state = "Blocked" if waiting or n not in enabled else ("Ready" if authorized(t, approvals, rows) else "Awaiting Approval")
        if t["status"] != state:
            t["status"] = state
            save_task(db, t)
            event(db, pid, "TaskReady" if state == "Ready" else "TaskStateChanged", n, t["id"], n, state)


def decision(db, pid, data):
    rid = required(data, "id")
    prior = gates(db, pid).get(rid)
    check(prior, "Approval request not found")
    verdict = data["decision"]
    check(verdict in DECISIONS, "Invalid decision")
    actor, evidence = required(data, "actor"), required(data, "evidence")
    record(db, pid, "approvals", rid, {**prior, "status": verdict, "actor": actor, "evidence": evidence, "at": now()})
    kind = {"Approve": "ApprovalGranted", "Reject": "ApprovalRejected"}.get(verdict, "ApprovalUpdated")
    event(db, pid, kind, f"{actor} · {verdict} · {prior.get('title', rid)}", stage=prior.get("stage"), record=rid)
    refresh(db, pid)


def transition(db, pid, data):
    p = project(db, pid)
    rows = {t["id"]: t for t in tasks(db, pid)}
    t = rows.get(data.get("task"))
    check(t, "Task not found")
    action, actor = required(data, "action"), required(data, "actor")
    status = t["status"]
    n, tid = t["skill"], t["id"]
    msg = data.get("evidence", "")
    if action in {"start","submit","accept"}:
        roster={x["skill"]:x for x in rows.values()}
        check(authorized(t,gates(db,pid),roster), "Current human approval required")
        check(all(roster[dep]["status"] in FINAL for dep in t["dependencies"]), "Pending prerequisite")
    check(not t.get("job"),"Wait for the provider checkpoint")
    if action == "start":
        check(status == "Ready", "Task requires resolved dependencies and stage approval")
        check(skills(db)[n]["enabled"], "Skill is disabled")
        if n in QA:
            producers={a for u in rows.values() if u["stage"]==10 or u["skill"]==BUILD for a in u["authors"]}
            check(actor.casefold() not in producers,"Candidate QA requires an independent worker")
        refs = set(t["resources"]) - {"Workspace files", "Web research"}
        for row in db.execute("SELECT data FROM tasks"):
            other = json.loads(row[0])
            check(other["status"] not in {"Running", "Queued"} or not refs.intersection(other["resources"]),
                  "An active task holds a shared production tool")
        t.update(status="Running", started=now(), attempt=t["attempt"] + (0 if t.pop("resume_attempt",False) else 1), error="", review="")
        if actor.casefold() not in t["authors"]:
            t["authors"].append(actor.casefold())
        for dep in t["dependencies"]:
            upstream = next(r for r in rows.values() if r["skill"] == dep)
            for aid in upstream["outputs"]:
                if aid not in t["inputs"]:
                    t["inputs"].append(aid)
                event(db, pid, "ArtifactTransferred", f"{dep} → {n}", tid, n, artifact=aid, source=dep)
        for aid in t["inputs"]:
            event(db, pid, "InputLoaded", aid, tid, n, artifact=aid)
        kind = "TaskStarted"
    elif action == "submit":
        check(status == "Running" and t["outputs"], "Register an output before submitting a running task")
        check(gates(db, pid).get(f"STAGE-{t['stage']}", {}).get("status") == "Approve", "Stage approval required")
        build=next((u for u in rows.values() if u["skill"]==BUILD),None)
        release=any(u["skill"]==RELEASE for u in rows.values())
        if release and n==BUILD:
            candidate=data.get("candidate")
            check(candidate in t["outputs"],"Select the packaged build from this task's outputs")
            t["candidate"]=candidate
        elif release and n in {*QA, RELEASE}:
            check(build and build.get("candidate") in t["inputs"] and data.get("candidate")==build["candidate"],
                  "Confirm the exact build artifact tested")
            t["candidate"]=build["candidate"]
        t.update(status="In review", review="Pending independent validation")
        kind = "ValidationStarted"
    elif action in {"accept", "reject"}:
        check(status == "In review" and actor.casefold() not in t["authors"], "An independent reviewer is required")
        msg = required(data, "evidence")
        check(action != "accept" or gates(db, pid).get(f"STAGE-{t['stage']}", {}).get("status") == "Approve",
              "Stage approval required")
        review_skill=data.get("review_skill")
        if review_skill:
            check(review_skill in skills(db) and review_skill!=n, "Select a distinct registered reviewer skill")
        score=data.get("score")
        check(score is None or type(score) in (float,int) and 0<=score<=100, "Quality score must be between 0 and 100")
        severity=data.get("severity") or "Unrated"
        check(severity in {"Unrated","Low","Medium","High","Critical"},"Unknown defect severity")
        t.update(status="Completed" if action == "accept" else "Failed", review=msg, completed=now(),
                 error=msg if action == "reject" else "")
        if action=="accept" and n==BUILD and t.get("candidate"):
            candidate=t["candidate"]
            record(db,pid,"approvals","RELEASE-"+candidate,{"title":"Release candidate authorization",
                   "status":"Pending","candidate":candidate,"authority":"Project owner","scope":candidate})
            event(db,pid,"ApprovalRequested","Release candidate authorization",tid,n,artifact=candidate)
        event(db, pid, "ValidationCompleted", msg, tid, n, reviewer=actor, review_skill=review_skill, score=score, verdict=action, artifacts=t["outputs"])
        if action == "reject":
            record(db, pid, "defects", tid, {"title": n, "status": "Open", "severity":severity, "task": tid, "evidence": msg, "attempt": t["attempt"]})
        elif db.execute("SELECT 1 FROM records WHERE project=? AND kind='defects' AND id=?",(pid,tid)).fetchone():
            record(db, pid, "defects", tid, {"title": n, "status": "Retested", "evidence": msg, "task": tid})
        kind = "TaskCompleted" if action == "accept" else "TaskFailed"
    elif action in {"retry", "resume"}:
        check(status in ({"Failed", "Cancelled"} if action == "retry" else {"Paused"}), "Invalid retry or resume state")
        check(action == "resume" or t["attempt"] <= p["info"].get("retries", 2), "Retry limit reached. Owner review required.")
        t["resume_attempt"] = action=="resume" and t.pop("paused_from",None)=="Running"
        t.update(status="Pending", completed=None)
        if action == "retry":
            t["outputs"] = []
        kind = "TaskRetried" if action == "retry" else "TaskResumed"
    elif action == "skip":
        mandatory={*QA,BUILD,RELEASE} if any(x["skill"]==RELEASE for x in rows.values()) else set()
        check(t["optional"] and n not in mandatory and status in {"Pending","Ready","Blocked","Awaiting Approval"},
              "Only optional work outside mandatory release gates can be skipped")
        msg = required(data, "evidence")
        t.update(status="Skipped", completed=now())
        kind = "TaskSkipped"
    else:
        check(action in {"fail","cancel","pause"} and status not in FINAL | {"Failed", "Cancelled"}, "Invalid transition")
        check(action != "fail" or status == "Running", "Task must be running")
        check(not t.get("job"), "Worker is active. Wait for its handoff checkpoint.")
        msg = required(data, "evidence")
        if action=="pause":
            check(status not in {"Paused","In review"}, "Pause at a work checkpoint before submission")
            t["paused_from"]=status
        t["status"], kind = {"cancel": ("Cancelled","TaskCancelled"), "pause": ("Paused","TaskPaused"),
                              "fail": ("Failed","TaskFailed")}[action]
        t["error"] = msg if action == "fail" else ""
    if t["started"] and status == "Running" and t["status"] != "Running":
        t["history"].append({"start": t["started"], "end": now(), "attempt": t["attempt"]})
    save_task(db, t)
    event(db, pid, kind, msg or n, tid, n, t["status"], actor=actor, attempt=t["attempt"])
    if t["status"] in FINAL and all(x["status"] in FINAL for x in rows.values() if x["stage"] == t["stage"]):
        event(db, pid, "StageCompleted", f"Stage {t['stage']:02} completed", stage=t["stage"])
    refresh(db, pid)
    return tid


def import_skills(studio, db, data):
    if "members" in data:
        members = {}
        for item in data["members"]:
            path = PurePosixPath(required(item,"relative"))
            check(not path.is_absolute() and ".." not in path.parts and not re.search(r'[\\:\x00-\x1f]',str(path)), "Unsafe skill directory path")
            members[str(path)] = unpack_file(item)[1]
        check(len(members)<=2000 and sum(map(len,members.values()))<=32*1024*1024,"Skill directory exceeds import limits")
    else:
        name, payload = unpack_file(data)
        members = entries(payload) if name.lower().endswith((".zip", ".skill")) else {"SKILL.md": payload}
    roots = [path for path in members if PurePosixPath(path).name == "SKILL.md"]
    check(roots, "Package must contain SKILL.md")
    imported = []
    for path in roots:
        text = members[path].decode("utf-8-sig")
        header = re.match(r"\A---\s*\n(.*?)\n---", text, re.S)
        check(header, "SKILL.md requires YAML front matter")
        def field(key):
            match = re.search(rf"^{key}:\s*(.+)$", header[1], re.M)
            return match[1].strip().strip("'\"") if match else ""
        n, desc = field("name"), field("description")
        check(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", n) and desc, "Skill needs a valid name and description")
        old = skills(db).get(n, {})
        version = str(data.get("version") or field("version") or "1.0.0")
        check(not db.execute("SELECT 1 FROM versions WHERE name=? AND version=?", (n,version)).fetchone(), f"{n} {version} already exists")
        stage = int(data.get("stage", old.get("stage", 1)))
        check(stage in [s["stage"] for s in studio.catalog["stages"]], "Unknown stage")
        prefix = path[:-len("SKILL.md")]
        files = {key[len(prefix):]: studio.store(value) for key, value in members.items() if key.startswith(prefix)}
        metadata={}
        if "skill-metadata.json" in files:
            metadata=json.loads(members[prefix+"skill-metadata.json"])
            check(isinstance(metadata,dict),"Invalid skill metadata")
            for key in ("dependencies","inputs","outputs","required_tools"):
                if key in metadata:
                    check(isinstance(metadata[key],list) and all(isinstance(v,str) and v.strip() for v in metadata[key]),
                          f"Skill metadata needs a list of names for {key}")
        spec={**old,**metadata}
        s = {**old, "name": n, "stage": stage, "skill_id": old.get("skill_id") or uid("SKL"),
             "version": version, "responsibility": desc, "dependencies": spec.get("dependencies", []),
             "inputs": spec.get("inputs", []), "outputs": spec.get("outputs", ["Specialist handoff"]),
             "required_tools": spec.get("required_tools", ["Workspace files"]), "registered": True,
             "enabled": False, "origin": "import", "validation_status": "STRUCTURE_CHECKED"}
        db.execute("INSERT OR REPLACE INTO skills VALUES(?,?)", (n,json.dumps(s)))
        db.execute("INSERT INTO versions VALUES(?,?,?,?)", (n,version,text,json.dumps(files)))
        event(db, "", "SkillRegistered", f"{n} · {version}", skill=n)
        imported.append(n)
    graph(skills(db),imported)
    return imported


def reference_project(studio, db):
    """Index the existing local discovery package, preserving its original review state."""
    path = ROOT / "projects/Motul/knowledge/project-knowledge.json"
    if not path.is_file():
        return
    source = registry.read_json(path)
    pid = source["project_id"]
    if db.execute("SELECT 1 FROM projects WHERE id=?", (pid,)).fetchone():
        return
    cfg = source["configuration"]
    info = {"client": cfg["client"], "category": "Automotive product experience", "objective": "Review the Stage 1 discovery package.",
            "source": "Repository snapshot", "source_revision": source["revision"], "stage": 1, "mode": "Offline",
            "device": cfg["targets"][0]["platform"], "constraints": cfg["constraints"]}
    db.execute("INSERT INTO projects VALUES(?,?,?,?,0)", (pid, cfg["title"], json.dumps(info), now()))
    event(db, pid, "ProjectImported", "Indexed the existing local discovery package")
    for kind, rows in registry.project_records(source).items():
        for rid, row in rows.items():
            if kind in registry.COLLECTIONS:
                db.execute("INSERT INTO records VALUES(?,?,?,?,?,?)", (pid,kind,rid,1,json.dumps(row),now()))
    for folder in ("pre-production", "storyboard", "narration", "requirements"):
        for f in sorted((path.parents[1]/folder).glob("*")):
            if f.is_file() and not f.is_symlink() and f.stat().st_size <= 32*1024*1024:
                studio.add_file(db, pid, f.name, f.read_bytes(), meta={"source": f.relative_to(ROOT).as_posix()})
