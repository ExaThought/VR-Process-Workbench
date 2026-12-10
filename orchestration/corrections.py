"""Return failed work to its specialist and invalidate dependent work for retest."""

from .common import require
from .state import identity, event


def return_for_correction(task, report, review):
    results = report["checks"]
    require(any(result["result"] != "pass" for result in results.values()), "Identify the failed or blocked check")
    action = report.get("corrective_action")
    require(isinstance(action, str) and action.strip(), "Describe the correction")
    task.update(state="correction", feedback={"action": action, "review": review, "checks": results})


def queue(state):
    return [{"skill": name, "previous_worker": task.get("worker"), "attempt": task["attempt"],
             "feedback": task["feedback"]} for name, task in state["tasks"].items() if task["state"] == "correction"]

def reopen(plan, state, name, actor, reason):
    actor = identity(actor)
    require(reason.strip() and state["tasks"][name]["state"] != "planned", "Identify active work and a reason")
    affected = {name}
    while True:
        expanded = affected | {n for n in plan.tasks if affected.intersection(plan.dependencies(n))}
        if affected == expanded:
            break
        affected = expanded
    for key in sorted(affected):
        task = state["tasks"][key]
        if task["state"] != "planned":
            task.update(state="correction", feedback={"action": reason, "source": name})
    if name not in plan.post_release:
        state["release"] = None
    event(state, "reopened", skill=name, actor=actor, reason=reason, invalidated=sorted(affected))
    return {"invalidated": sorted(affected)}
