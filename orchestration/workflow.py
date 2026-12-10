"""Coordinate claims, submissions and production progress."""
from .common import BUILD, QA, RELEASE, RELEASE_ROLES, ROOT, require
from . import approvals, corrections, quality
from .corrections import reopen
from .quality import checks, clear_to_work, project_artifact, read_evidence, readiness, release_gate, review
from .state import event, identity, session

def packet(plan, state, name):
    row, task = plan.tasks[name], state["tasks"][name]
    deps = {}
    evaluate = readiness(plan, state)
    for key in plan.dependencies(name):
        if key in plan.reuse:
            ref = plan.reuse[key]
            if approvals.owner_approved(plan.records["approvals"].get(ref["approval_id"]), "sha256:" + ref["sha256"]):
                deps[key] = ref
        elif state["tasks"][key]["state"] == "accepted" and not evaluate(key):
            deps[key] = state["tasks"][key]["outputs"]
    candidate = None
    if (name in {*QA, RELEASE, *plan.post_release} and BUILD in state["tasks"]
            and state["tasks"][BUILD]["state"] == "accepted" and not evaluate(BUILD)):
        candidate = state["tasks"][BUILD].get("candidate")
    return {"run_id": plan.id, "project_id": plan.project["project_id"], "skill": name,
            "skill_id": row["skill_id"], "version": row["version"], "instructions": row["skill_path"],
            "responsibility": row["responsibility"], "objective": plan.assignments.get(name, {}).get("objective", plan.brief["objective"]),
            "project_knowledge": plan.knowledge.relative_to(ROOT).as_posix(),
            "knowledge_revision": plan.project["revision"], **plan.task_context[name],
            "required_inputs": row["inputs"], "upstream": deps,
            "outputs": row["outputs"], "output_schemas": row["output_schemas"],
            "acceptance_checks": checks(plan, name), "execution_routes": plan.routes(name)[0],
            "worker": task.get("worker"), "attempt": task["attempt"], "correction": task.get("feedback"),
            "build_candidate": candidate}


def start(plan, state, name, actor):
    actor = identity(actor)
    task = state["tasks"][name]
    require(task["state"] in {"planned", "correction"}, f"Cannot start task in {task['state']}")
    clear_to_work(plan, state, name)
    if name in QA:
        makers = {e["actor"] for e in state["history"] if e["action"] == "started"
                  and (e["skill"] == BUILD or plan.tasks[e["skill"]]["stage"] == 10)}
        require(actor not in makers, "Assign candidate QA to an independent worker")
    elif name == BUILD or plan.tasks[name]["stage"] == 10:
        testers = {e["actor"] for e in state["history"] if e["action"] == "started" and e["skill"] in QA}
        require(actor not in testers, "Assign production to a worker independent of candidate QA")
    task.update(state="working", worker=actor, attempt=task["attempt"] + 1)
    event(state, "started", skill=name, actor=actor, attempt=task["attempt"], routes=plan.routes(name)[0],
          knowledge_revision=plan.project["revision"], approvals=approvals.claim_evidence(plan, name))
    return packet(plan, state, name)


def submission(plan, state, name, actor, path):
    task = state["tasks"][name]
    require(task["state"] == "working" and identity(actor) == task["worker"], "Only the assigned worker may submit")
    clear_to_work(plan, state, name)
    ref, data = read_evidence(plan, path)
    require(data["run_id"] == plan.id and data["skill"] == name and data["attempt"] == task["attempt"],
            "Submission belongs to a different assignment or attempt")
    require(set(data["outputs"]) == set(plan.tasks[name]["outputs"]), "Supply each assigned output by its exact label")
    outputs = {label: project_artifact(plan, location) for label, location in data["outputs"].items()}
    candidate = project_artifact(plan, data["candidate"]) if data.get("candidate") else None
    if RELEASE in plan.tasks and name in RELEASE_ROLES:
        require(candidate, "Identify the tested package in candidate")
        if name == BUILD:
            require(outputs["Packaged build candidate"] == candidate, "Build output and candidate differ")
        else:
            require(candidate == state["tasks"][BUILD].get("candidate"), "Wrong build candidate for QA or release")
    task.update(state="submitted", outputs=outputs, manifest=ref, candidate=candidate)
    event(state, "submitted", skill=name, actor=task["worker"], attempt=task["attempt"],
          manifest=ref, outputs=outputs, candidate=candidate)
    return {"state": "submitted", "submission_sha256": ref["sha256"], "required_checks": checks(plan, name)}


def status(plan, state):
    evaluate = readiness(plan, state)
    rows = {}
    for name, task in state["tasks"].items():
        issues = evaluate(name)
        rows[name] = {"state": task["state"], "attempt": task["attempt"], "worker": task.get("worker"),
                      "ready_to_start": task["state"] in {"planned", "correction"} and not issues, "blockers": issues}
    result = {"run_id": plan.id, "project_id": plan.project["project_id"],
              "ready_to_start": [n for n, r in rows.items() if r["ready_to_start"]],
              "awaiting_review": [n for n, r in rows.items() if r["state"] == "submitted"], "tasks": rows}
    if RELEASE in plan.tasks:
        issues, key = release_gate(plan, state, evaluate)
        result["release"] = {"state": "blocked" if issues else ("released" if state["release"] else "ready_for_release"),
                             "owner_candidate_id": key, "blockers": issues}
    if all(r["state"] == "accepted" and not r["blockers"] for r in rows.values()):
        result["work_order_state"] = ("complete" if RELEASE not in plan.tasks or result["release"]["state"] == "released"
                                      else result["release"]["state"])
    elif result["awaiting_review"]:
        result["work_order_state"] = "awaiting_review"
    elif any(r["state"] in {"working", "dispatching"} for r in rows.values()):
        result["work_order_state"] = "in_progress"
    elif result.get("release", {}).get("state") == "ready_for_release":
        result["work_order_state"] = "ready_for_release"
    else:
        result["work_order_state"] = "ready" if result["ready_to_start"] else "blocked"
    return result


def coordinate(plan, state):
    snapshot = status(plan, state)
    requests = {}
    for name in plan.tasks:
        for gate in approvals.pending(plan, name):
            key = (gate["kind"], gate.get("record"), gate["candidate"])
            affected = requests.setdefault(key, {**gate, "tasks": []})["tasks"]
            if name not in affected:
                affected.append(name)
    release = snapshot.get("release")
    if release and release["owner_candidate_id"] and not plan.approved(release["owner_candidate_id"]):
        requests["release"] = {"kind": "release", "candidate": release["owner_candidate_id"],
                               "authority": "Project Owner", "tasks": [RELEASE]}
    return {"run_id": plan.id, "project_id": plan.project["project_id"], "state": snapshot["work_order_state"],
            "ready_to_start": snapshot["ready_to_start"], "awaiting_review": snapshot["awaiting_review"],
            "approval_requests": list(requests.values()), "corrections": corrections.queue(state),
            "stage_gates": quality.stage_gates(plan, snapshot)}
