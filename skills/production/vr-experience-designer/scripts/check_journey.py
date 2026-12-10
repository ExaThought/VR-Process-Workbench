"""Check structural paths in a schema-valid experience design JSON file."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys


def index(records, label, errors):
    by_id = {}
    for record in records:
        record_id = record["id"]
        if record_id in by_id:
            errors.append(f"Duplicate {label} ID: {record_id}")
        by_id[record_id] = record
    return by_id


def reachable(start, neighbors):
    visited = set(start)
    pending = list(visited)
    while pending:
        for destination in neighbors.get(pending.pop(), ()):
            if destination not in visited:
                visited.add(destination)
                pending.append(destination)
    return visited


def check_journey(design):
    errors = []
    phases = index(design["phases"], "phase", errors)
    states = index(design["states"], "state", errors)
    transitions = index(design["transitions"], "transition", errors)
    journeys = index(design["journey_paths"], "journey", errors)
    entry = design["entry_state_id"]
    if entry not in states:
        errors.append(f"Unknown entry state: {entry}")
    outgoing = defaultdict(set)
    next_states = defaultdict(set)
    previous_states = defaultdict(set)
    for transition_id, transition in transitions.items():
        origin = transition["from_state_id"]
        destination = transition["to_state_id"]
        if origin not in states or destination not in states:
            errors.append(f"{transition_id} has an unknown endpoint: {origin} -> {destination}")
            continue
        outgoing[origin].add(transition_id)
        next_states[origin].add(destination)
        previous_states[destination].add(origin)

    terminals = {state_id for state_id, state in states.items() if state["mode"] == "terminal"}
    from_entry = reachable([entry], next_states)
    to_terminal = reachable(terminals, previous_states)
    for state_id, state in states.items():
        if state["phase_id"] not in phases:
            errors.append(f"{state_id} references an unknown phase: {state['phase_id']}")
        if state_id not in from_entry:
            errors.append(f"{state_id} is unreachable from {entry}")
        if state_id not in to_terminal:
            errors.append(f"{state_id} cannot reach a terminal")
        if outgoing[state_id] != set(state["outgoing_transition_ids"]):
            errors.append(f"{state_id} outgoing transition list does not match the registry")
        if next_states[state_id] != set(state["valid_next_state_ids"]):
            errors.append(f"{state_id} next-state list does not match the registry")
        if state_id in terminals and outgoing[state_id]:
            errors.append(f"{state_id} is terminal and has outgoing transitions")
        recovery = state["recovery_state_id"]
        if recovery is not None and recovery not in next_states[state_id]:
            errors.append(f"{state_id} has no direct transition to recovery state {recovery}")

    normal_from_entry = False
    covered = set()
    for journey_id, journey in journeys.items():
        current = journey["start_state_id"]
        if current not in states or current not in from_entry:
            errors.append(f"{journey_id} starts at an unknown or unreachable state: {current}")
            continue
        for transition_id in journey["transition_ids"]:
            transition = transitions.get(transition_id)
            if transition is None or transition["from_state_id"] != current:
                errors.append(f"{journey_id} cannot take {transition_id} from {current}")
                break
            current = transition["to_state_id"]
        else:
            if current != journey["expected_terminal_state_id"] or current not in terminals:
                errors.append(f"{journey_id} ends at {current}, outside its expected terminal")
                continue
            if states[current]["terminal_disposition"] != journey["expected_disposition"]:
                errors.append(f"{journey_id} expects a different disposition from {current}")
                continue
            covered.update(journey["transition_ids"])
            if (
                journey["kind"] == "normal"
                and journey["start_state_id"] == entry
                and journey["expected_disposition"] in {"completed", "ready_for_next_session"}
            ):
                normal_from_entry = True

    if not normal_from_entry:
        errors.append("A valid normal journey must begin at entry and reach completion or station readiness")
    for transition_id, transition in transitions.items():
        if transition["test_required"] and transition_id not in covered:
            errors.append(f"{transition_id} is missing from a valid walkthrough")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("design", type=Path, help="Schema-valid experience design JSON")
    args = parser.parse_args()
    try:
        design = json.loads(args.design.read_text(encoding="utf-8-sig"))
        errors = check_journey(design)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"Cannot check journey: {exc}\n")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Journey graph passed. Check guard behavior and timing in a walkthrough.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
