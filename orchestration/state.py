"""Persist work orders and their transition history in one project-local journal."""

import json
import sqlite3
from contextlib import closing, contextmanager
from datetime import datetime, timezone

from .common import knowledge_path, require


def history(knowledge, run_id):
    path = knowledge_path(knowledge).parent / "production-state.sqlite3"
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        row = db.execute("SELECT state FROM runs WHERE id=?", (run_id,)).fetchone()
    require(row, "Unknown historical run")
    return json.loads(row[0])


@contextmanager
def session(plan, write=False):
    path = plan.knowledge.parent / "production-state.sqlite3"
    decisions = {key: row for context in plan.task_context.values()
                 for key, row in context["project_context"].get("decisions", {}).items()}
    initial = {"tasks": {name: {"state": "planned", "attempt": 0} for name in plan.tasks}, "decisions": decisions,
               "plan": plan.describe(), "history": [], "release": None}
    if not write and not path.exists():
        yield initial
        return
    with closing(sqlite3.connect(path.as_uri() + ("?mode=rwc" if write else "?mode=ro"), uri=True,
                                 timeout=10, isolation_level=None)) as db:
        db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
        if write:
            db.execute("CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, state TEXT NOT NULL)")
        elif not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='runs'").fetchone():
            yield initial
            return
        row = db.execute("SELECT state FROM runs WHERE id=?", (plan.id,)).fetchone()
        state = json.loads(row[0]) if row else initial
        yield state
        if write:
            db.execute("INSERT OR REPLACE INTO runs VALUES (?, ?)", (plan.id, json.dumps(state)))
        db.commit()


def event(state, action, **fields):
    state["history"].append({"action": action, "at": datetime.now(timezone.utc).isoformat(), **fields})


def identity(value):
    require(isinstance(value, str) and value.strip(), "A worker or reviewer identity is required")
    return value.strip().casefold()
