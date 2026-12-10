"""Resolve human approval evidence against the exact requested candidate."""

from .common import registry

def signed_for(row, candidate):
    if not (row and row.get("status") == "approved"
                and row.get("authority", "").strip()
                and row.get("candidate_id") == candidate and row.get("scope")
                and all(row.get(k) for k in ("approver", "approved_at", "evidence"))):
        return False
    evidence = row["evidence"]
    if not isinstance(evidence, list):
        return False
    for ref in evidence:
        if not isinstance(ref, dict) or not ref.get("locator") or not ref.get("path"):
            return False
        if not ref["path"].startswith("https://"):
            registry.local_path(ref["path"])
    return True


def owner_approved(row, candidate):
    return bool(row and row.get("authority", "").strip().casefold() in {"project owner", "product owner"}
                and signed_for(row, candidate))


def pending(plan, name):
    missing = []
    if not (plan.approved(plan.stage_key(name)) or plan.approved(plan.id)):
        key = plan.stage_key(name)
        missing.append({"kind": "stage", "candidate": key, "authority": "Project Owner",
                        "reason": "Owner approval required for " + key})
    rows = plan.records["approvals"]
    for rid, candidate in plan.assignments.get(name, {}).get("approval_gates", {}).items():
        row = rows.get(rid)
        if not signed_for(row, candidate):
            missing.append({"kind": "assignment", "record": rid, "candidate": candidate,
                            "authority": row.get("authority") if row else None, "reason": f"Awaiting {rid} for {candidate}"})
    for upstream in plan.dependencies(name):
        if upstream in plan.reuse:
            ref = plan.reuse[upstream]
            candidate = "sha256:" + ref["sha256"]
            rid = ref["approval_id"]
            if not owner_approved(rows.get(rid), candidate):
                missing.append({"kind": "equivalent", "candidate": candidate, "record": rid, "authority": "Project Owner",
                                "reason": f"Owner approval required for equivalent {upstream} ({rid})"})
    return missing


def claim_evidence(plan, name):
    approved = plan.authorizations(plan.stage_key(name), plan.id)
    ids = set(plan.assignments.get(name, {}).get("approval_gates", {}))
    ids.update(plan.reuse[dep]["approval_id"] for dep in plan.dependencies(name) if dep in plan.reuse)
    for rid in ids:
        row = plan.records["approvals"][rid]
        approved[rid] = {k: row[k] for k in ("candidate_id", "authority", "scope", "approver", "approved_at", "evidence")}
    return approved
