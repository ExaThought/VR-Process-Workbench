"""Studio production work orders and independent quality gates."""

import argparse
import json
import sqlite3
import subprocess
from pathlib import Path

from . import workflow as flow
from . import state as journal
from .executor import dispatch
from .planning import Plan, registry, require


INSPECTIONS = {"plan", "status", "history", "review-packet", "coordinate", "context"}


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", required=True, type=Path, help="Canonical project knowledge JSON")
    p.add_argument("--brief", required=True, type=Path, help="Production work order JSON")
    subs = p.add_subparsers(dest="command", required=True)
    for cmd in ("plan", "coordinate", "context", "status", "history", "start", "dispatch", "submit", "review-packet", "review", "reopen", "release"):
        sub = subs.add_parser(cmd)
        if cmd in {"start", "dispatch", "submit", "review-packet", "review", "reopen", "context"}:
            sub.add_argument("skill", help="Registry skill name")
        if cmd not in INSPECTIONS:
            sub.add_argument("--actor", required=True, help="Stable individual operator or worker identity")
        if cmd in {"submit", "review"}:
            sub.add_argument("file", help="Repository-relative JSON evidence path")
        if cmd == "reopen":
            sub.add_argument("--reason", required=True)
        if cmd == "dispatch":
            sub.add_argument("--workspace-write", action="store_true", help="Permit authorized workspace authoring")
        if cmd == "history":
            sub.add_argument("--run", help="Inspect an earlier run ID in this project's journal")
    return p


def execute(args):
    cmd = args.command
    if cmd == "history" and args.run:
        return journal.history(args.project, args.run)
    plan = Plan(args.project, registry.read_json(args.brief))
    if cmd == "plan":
        return plan.describe()
    if hasattr(args, "skill"):
        require(args.skill in plan.tasks, "Skill is outside this work order")
    if cmd == "dispatch":
        return dispatch(plan, args)
    with flow.session(plan, cmd not in INSPECTIONS) as state:
        if cmd == "history":
            return state
        if cmd == "status":
            return flow.status(plan, state)
        if cmd == "coordinate":
            return flow.coordinate(plan, state)
        if cmd == "context":
            return flow.packet(plan, state, args.skill)
        if cmd == "start":
            return flow.start(plan, state, args.skill, args.actor)
        if cmd == "submit":
            return flow.submission(plan, state, args.skill, args.actor, args.file)
        if cmd == "review-packet":
            task = state["tasks"][args.skill]
            require(task["state"] == "submitted", "No submitted attempt to inspect")
            return {"assignment": flow.packet(plan, state, args.skill), "submission": task["manifest"],
                    "outputs": task["outputs"], "candidate": task["candidate"],
                    "evidence_blockers": flow.readiness(plan, state)(args.skill),
                    "instruction": "Independently inspect every check and the exact candidate. Record observations and evidence paths."}
        if cmd == "review":
            return flow.review(plan, state, args.skill, args.actor, args.file)
        if cmd == "reopen":
            return flow.reopen(plan, state, args.skill, args.actor, args.reason)
        issues, key = flow.release_gate(plan, state)
        require(not issues, " | ".join(issues))
        if state["release"] is None:
            state["release"] = key
            flow.event(state, "released", actor=flow.identity(args.actor), candidate=key, approvals=plan.authorizations(key))
        return {"state": "released", "authorization": key, "candidate": state["tasks"][flow.BUILD]["candidate"]}


def main():
    p = parser()
    try:
        print(json.dumps(execute(p.parse_args()), indent=2, ensure_ascii=True))
    except (KeyError, TypeError, IndexError, ValueError, OSError, sqlite3.Error, subprocess.SubprocessError) as exc:
        p.exit(1, f"Orchestration blocked: {exc}\n")


if __name__ == "__main__":
    main()
