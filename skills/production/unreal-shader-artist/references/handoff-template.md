# — Unreal Shader Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Unreal material assets | unreal_material_assets |
| Reusable master materials | reusable_master_materials |
| Material instances | material_instances |
| Material parameter documentation | material_parameter_documentation |
| Texture dependency registry | texture_dependency_registry |
| Shader complexity assessment | shader_complexity_assessment |
| Material comparison screenshots | material_comparison_screenshots |
| Material compatibility report | material_compatibility_report |
| Validation and performance evidence | validation_and_performance_evidence |

## Role records

| Stable ID and upstream links | Priority | Basis and result | material and instance | texture dependency | stereo and cost | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
