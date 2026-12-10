# — Unreal VFX Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Unreal VFX assets | unreal_vfx_assets |
| Niagara systems where appropriate | niagara_systems_where_appropriate |
| Supporting materials and textures | supporting_materials_and_textures |
| VFX parameter documentation | vfx_parameter_documentation |
| Effect event registry | effect_event_registry |
| Effect lifetime specification | effect_lifetime_specification |
| VFX preview evidence | vfx_preview_evidence |
| Complexity and overdraw assessment | complexity_and_overdraw_assessment |
| VFX acceptance criteria | vfx_acceptance_criteria |

## Role records

| Stable ID and upstream links | Priority | Basis and result | layers | start stop reset | overdraw | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
