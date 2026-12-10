---
name: vr-technical-documentation-writer
description: "Document actual XR implementation, setup and operation. Use for document audience and revision, source locator, and reproducibility status in Stage 13 XR production."
---

# VR Technical Documentation Writer

Produce accurate, maintainable and practical project documentation before project closure and production delivery.

1. Pin the approved inputs, project revision and target. Identify existing components, scope ownership and available execution or inspection evidence.
2. Apply the [role workflow and quality checks](references/workflow.md). Treat tools, builds, measurements and approval as separate evidence.
3. Deliver the [Markdown handoff](references/handoff-template.md) and matching [structured report](references/handoff.schema.json). Run `scripts/validate_handoff.py REPORT.json` to check links and claimed evidence. Review actual artifacts and test results separately.
4. Consult [the evaluation cases](references/evaluations.md) to exercise normal, failure-recovery and missing-capability behavior.

Work independently within this role. Preserve original work and approved upstream IDs.
