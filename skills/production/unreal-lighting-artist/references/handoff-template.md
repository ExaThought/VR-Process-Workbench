# — Unreal Lighting Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Updated Unreal lighting setup | updated_unreal_lighting_setup |
| Scene lighting configuration report | scene_lighting_configuration_report |
| Exposure settings | exposure_settings |
| Shadow and reflection configuration | shadow_and_reflection_configuration |
| Lighting bake results where applicable | lighting_bake_results_where_applicable |
| Reference comparison screenshots | reference_comparison_screenshots |
| Before-and-after visual assessment | before_and_after_visual_assessment |
| Performance measurement report | performance_measurement_report |
| Lighting defect register | lighting_defect_register |

## Role records

| Stable ID and upstream links | Priority | Basis and result | exposure and bake | shadow and reflection | device comparison | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
