---
name: unreal-engine-architect
description: "Implement approved Unreal module ownership and lifecycle. Use for system owner, dependency and lifetime, and reset invariant in Stage 10 XR production."
---

# Unreal Engine Architect

Implement and maintain the approved Stage 5 software architecture within the existing Unreal project without unnecessarily rebuilding functional systems.

1. Pin the approved inputs, project revision and target. Identify existing components, scope ownership and available execution or inspection evidence.
2. Apply the [role workflow and quality checks](references/workflow.md). Treat tools, builds, measurements and approval as separate evidence.
3. Deliver the [Markdown handoff](references/handoff-template.md) and matching [structured report](references/handoff.schema.json). Run `scripts/validate_handoff.py REPORT.json` to check links and claimed evidence. Review actual artifacts and test results separately.
4. Consult [the evaluation cases](references/evaluations.md) to exercise normal, failure-recovery and missing-capability behavior.

Work independently within this role. Preserve original work and approved upstream IDs.
