---
name: vr-regression-qa-engineer
description: "Select and run XR regression tests after changes. Use for changed surface and dependency, retest vs regression, and candidate evidence in Stage 12 XR production."
---

# VR Regression QA Engineer

Ensure that bug fixes, asset changes, new features and performance optimizations do not break previously working functionality.

1. Pin the approved inputs, project revision and target. Identify existing components, scope ownership and available execution or inspection evidence.
2. Apply the [role workflow and quality checks](references/workflow.md). Treat tools, builds, measurements and approval as separate evidence.
3. Deliver the [Markdown handoff](references/handoff-template.md) and matching [structured report](references/handoff.schema.json). Run `scripts/validate_handoff.py REPORT.json` to check links and claimed evidence. Review actual artifacts and test results separately.
4. Consult [the evaluation cases](references/evaluations.md) to exercise normal, failure-recovery and missing-capability behavior.

Work independently within this role. Preserve original work and approved upstream IDs.
