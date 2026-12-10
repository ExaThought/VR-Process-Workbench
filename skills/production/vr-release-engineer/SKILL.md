---
name: vr-release-engineer
description: "Prepare and record a controlled XR release. Use for candidate hash and source, approval and exceptions, and rollback trigger in Stage 13 XR production."
---

# VR Release Engineer

Manage the transition from a validated release candidate to an approved production release.

1. Pin the approved inputs, project revision and target. Identify existing components, scope ownership and available execution or inspection evidence.
2. Apply the [role workflow and quality checks](references/workflow.md). Treat tools, builds, measurements and approval as separate evidence.
3. Deliver the [Markdown handoff](references/handoff-template.md) and matching [structured report](references/handoff.schema.json). Run `scripts/validate_handoff.py REPORT.json` to check links and claimed evidence. Review actual artifacts and test results separately.
4. Consult [the evaluation cases](references/evaluations.md) to exercise normal, failure-recovery and missing-capability behavior.

Work independently within this role. Preserve original work and approved upstream IDs.
