"""Evaluate stage, review and candidate release evidence."""

from .common import BUILD, RELEASE, RELEASE_ROLES, artifact, registry, require
from . import approvals
from .corrections import return_for_correction
from .state import identity, event

def current(ref):
    try:
        return artifact(ref["path"])["sha256"] == ref["sha256"]
    except (ValueError, OSError):
        return False


def checks(plan, name):
    outputs = plan.tasks[name]["outputs"]
    criteria = plan.assignments.get(name, {}).get("acceptance_criteria", [])
    return list(dict.fromkeys([*outputs, *criteria, *(plan.brief["acceptance_criteria"] if name in plan.targets else [])]))


def readiness(plan, state):
    """Evaluate upstream evidence once per task per read, including previously accepted work."""
    cache = {}
    files = {}
    def evaluate(name):
        if name in cache:
            return cache[name]
        reasons = []
        if plan.project["review_status"] == "archived":
            reasons.append("Project is archived")
        reasons.extend(gate["reason"] for gate in approvals.pending(plan, name))
        task = state["tasks"][name]
        if task["state"] in {"planned", "correction", "working", "dispatching"}:
            _, missing = plan.routes(name)
            reasons.extend(missing)
        if name in plan.post_release:
            if not state["release"] or release_gate(plan, state, evaluate)[0]:
                reasons.append("Awaiting a current, owner-authorized release of the reviewed build")
        for dependency in plan.dependencies(name):
            if dependency not in plan.reuse and (state["tasks"][dependency]["state"] != "accepted" or evaluate(dependency)):
                reasons.append("Awaiting valid independent acceptance of " + dependency)
        if task["state"] in {"submitted", "accepted"}:
            refs = [*task["outputs"].values(), task["manifest"]]
            if task.get("candidate"):
                refs.append(task["candidate"])
            if task["state"] == "accepted":
                refs.append(task["review"])
                refs.extend(task["review_evidence"])
            for ref in refs:
                key = (ref["path"], ref["sha256"])
                if key not in files:
                    files[key] = current(ref)
                if not files[key]:
                    reasons.append("Evidence changed or missing: " + ref["path"])
        cache[name] = reasons
        return reasons
    return evaluate


def clear_to_work(plan, state, name):
    issues = readiness(plan, state)(name)
    require(not issues, " | ".join(issues))


def project_artifact(plan, path):
    require(registry.local_path(path).is_relative_to(plan.folder), "Use an evidence file inside this project")
    return artifact(path)


def read_evidence(plan, path):
    ref = project_artifact(plan, path)
    data = registry.read_json(registry.local_path(path))
    require(current(ref), "Evidence changed while reading")
    return ref, data


def review(plan, state, name, actor, path):
    actor = identity(actor)
    task = state["tasks"][name]
    require(task["state"] == "submitted", "Independent review requires a submitted attempt")
    authors = {e["actor"] for e in state["history"] if e["action"] == "started" and e["skill"] == name}
    require(actor not in authors, "An author cannot independently review this work")
    ref, report = read_evidence(plan, path)
    require(report["submission_sha256"] == task["manifest"]["sha256"], "Review targets another submission")
    verdict = report["verdict"]
    require(verdict in {"accept", "reject"}, "Expected accept or reject")
    results = report["checks"]
    require(isinstance(results, dict) and set(results) == set(checks(plan, name)), "Review every required check")
    review_evidence = {}
    for result in results.values():
        require(result["result"] in {"pass", "fail", "blocked"} and isinstance(result["observation"], str)
                and result["observation"].strip(), "Supply a result and evidence observation per check")
        paths = result["evidence"]
        require(isinstance(paths, list) and all(isinstance(p, str) for p in paths)
                and (paths or result["result"] != "pass"),
                "Each passed check needs an inspectable evidence file")
        for location in paths:
            if location not in review_evidence:
                review_evidence[location] = project_artifact(plan, location)
    if verdict == "accept":
        clear_to_work(plan, state, name)
        require(all(result["result"] == "pass" for result in results.values()), "Acceptance requires all checks to pass")
        task.update(state="accepted", review=ref, reviewer=actor, feedback=None,
                    review_evidence=list(review_evidence.values()))
    else:
        return_for_correction(task, report, ref)
    event(state, verdict, skill=name, actor=actor, attempt=task["attempt"], review=ref, findings=results,
          evidence=list(review_evidence.values()))
    return {"state": task["state"], "skill": name}


def release_gate(plan, state, evaluate=None):
    require(RELEASE in plan.tasks, "Work order has no release deliverable")
    issues = []
    evaluate = evaluate or readiness(plan, state)
    for name in plan.tasks:
        if name in plan.post_release:
            continue
        if state["tasks"][name]["state"] != "accepted" or evaluate(name):
            issues.append("Outstanding work or invalid evidence: " + name)
    candidate = state["tasks"][BUILD].get("candidate")
    if not candidate:
        return issues + ["Missing packaged build"], None
    key = f"{plan.id}/release/{candidate['sha256']}"
    if not plan.approved(key):
        issues.append("Owner approval required for " + key)
    for name in RELEASE_ROLES:
        if state["tasks"][name].get("candidate") != candidate:
            issues.append("Candidate coverage missing for " + name)
    for key_id, defect in plan.records["defects"].items():
        if defect.get("severity") not in {"critical", "high", "medium", "low"} or not defect.get("status"):
            issues.append("Unclassified project defect: " + key_id)
        elif defect["severity"] in {"critical", "high"} and defect["status"] not in {"verified", "closed"}:
            issues.append("Unresolved project defect: " + key_id)
    return issues, key


def stage_gates(plan, snapshot):
    stages = {}
    for name, task in snapshot["tasks"].items():
        stage = plan.tasks[name]["stage"]
        gate = stages.setdefault(stage, {"stage": stage, "title": plan.stages[stage], "accepted": [], "outstanding": {}})
        if task["state"] == "accepted" and not task["blockers"]:
            gate["accepted"].append(name)
        else:
            gate["outstanding"][name] = {"state": task["state"], "blockers": task["blockers"]}
    for stage, gate in stages.items():
        complete = not gate["outstanding"]
        if RELEASE in plan.tasks and stage == plan.tasks[RELEASE]["stage"]:
            gate["release"] = snapshot["release"]
            complete = complete and gate["release"]["state"] == "released"
        gate["status"] = "passed" if complete else "open"
    return [stages[stage] for stage in sorted(stages)]
