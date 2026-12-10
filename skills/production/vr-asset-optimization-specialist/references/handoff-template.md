# — VR Asset Optimization Specialist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Optimized runtime meshes | optimized_runtime_meshes |
| LOD assets | lod_assets |
| Collision assets | collision_assets |
| Before-and-after complexity report | before_and_after_complexity_report |
| Material and texture optimization report | material_and_texture_optimization_report |
| Visual difference comparison | visual_difference_comparison |
| Asset manifest | asset_manifest |
| Remaining performance risks | remaining_performance_risks |

## Role records

| Stable ID and upstream links | Priority | Basis and result | complexity delta | preserved function | runtime check | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
