"""Validate linkage and evidence semantics in a role handoff. This reads JSON only."""
import argparse
import json
import sys
from pathlib import Path


ROLE_NAME = 'vr-lighting-optimization-specialist'
ROLE_STAGE = 11


def validate(data, expected_role, expected_stage):
    """Return evidence and traceability errors for a schema-shaped report."""
    errors = []

    def index(rows, label):
        by_id = {}
        for row in rows:
            identifier = row["id"]
            if identifier in by_id:
                errors.append(f"Duplicate {label} ID: {identifier}")
            by_id[identifier] = row
        return by_id

    def check_links(refs, catalog, label):
        for identifier in refs:
            if identifier not in catalog:
                errors.append(f"{label} references missing ID: {identifier}")

    if (data["skill"], data["stage"]) != (expected_role, expected_stage):
        errors.append("Report belongs to a different specialist or stage.")

    sources = index(data["inputs"], "input")
    evidence = index(data["evidence"], "evidence")
    records = index(data["records"], "record")
    index(data["issues"], "issue")
    for item in evidence.values():
        check_links([item["input_id"]], sources, item["id"])

    for row in records.values():
        identifier = row["id"]
        check_links([item["input_id"] for item in row["upstream_ids"]], sources, identifier)
        check_links(row["evidence_ids"], evidence, identifier)
        if row["outcome"] not in {"passed", "failed"}:
            continue
        observed = [evidence[key] for key in row["evidence_ids"] if key in evidence]
        matches = [item for item in observed if
                   item["kind"] == row["acceptance"]["evidence_kind"] and
                   item["candidate_id"] == row["candidate_id"] and
                   item["scope"] == row["acceptance"]["scope"] and
                   item["input_id"] in sources and
                   sources[item["input_id"]]["status"] != "unavailable"]
        if not matches:
            errors.append(f"{identifier} lacks accessible evidence of the required kind and scope for its exact candidate.")

    for key, item in data["deliverables"].items():
        check_links(item["record_ids"], records, key)
        if item["status"] == "included" and not (
            item["artifact_path"] or item["record_ids"]
        ):
            errors.append(f"{key} needs an artifact path or linked report record.")

    approval = data["approval"]
    if data["review_status"] == "human_approved" or approval is not None:
        item = evidence.get(approval["evidence_id"]) if approval else None
        candidate = data["target"]["candidate_id"]
        if (not item or item["kind"] != "approval" or item["scope"] != "human_review" or not candidate or
            item["candidate_id"] != candidate or
            approval["candidate_id"] != candidate or
            item["input_id"] not in sources or
            sources[item["input_id"]]["status"] == "unavailable"):
            errors.append("Approval requires an accessible approval source for the exact candidate.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.report.read_text(encoding="utf-8"))
        errors = validate(data, ROLE_NAME, ROLE_STAGE)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Unreadable report or invalid handoff shape: {error}", file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Traceability and declared evidence checks passed. Production results require independent review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
