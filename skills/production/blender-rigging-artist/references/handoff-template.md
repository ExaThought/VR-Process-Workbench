# — Blender Rigging Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Rigged Blender asset | rigged_blender_asset |
| Mechanical hierarchy | mechanical_hierarchy |
| Bone and control definitions | bone_and_control_definitions |
| Pivot and movement-axis registry | pivot_and_movement_axis_registry |
| Constraint specification | constraint_specification |
| Motion validation clips | motion_validation_clips |
| Export-ready rig | export_ready_rig |
| Engine compatibility report | engine_compatibility_report |

## Role records

| Stable ID and upstream links | Priority | Basis and result | pivot and bone | constraints | bake and import | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
