---
name: vr-performance-qa-engineer
description: "Independently qualify XR performance against device budgets. Use for test workload and candidate, frame distribution and resource evidence, and threshold verdict in Stage 12 XR production."
---

# VR Performance QA Engineer

Verify that the application meets approved performance acceptance criteria using repeatable physical-device measurements.

1. Pin the approved inputs, project revision and target. Identify existing components, scope ownership and available execution or inspection evidence.
2. Apply the [role workflow and quality checks](references/workflow.md). Treat tools, builds, measurements and approval as separate evidence.
3. Deliver the [Markdown handoff](references/handoff-template.md) and matching [structured report](references/handoff.schema.json). Run `scripts/validate_handoff.py REPORT.json` to check links and claimed evidence. Review actual artifacts and test results separately.
4. Consult [the evaluation cases](references/evaluations.md) to exercise normal, failure-recovery and missing-capability behavior.

Work independently within this role. Preserve original work and approved upstream IDs.
