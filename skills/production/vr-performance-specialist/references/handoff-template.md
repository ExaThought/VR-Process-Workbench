# — VR Performance Specialist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Performance budget document | performance_budget_document |
| Scene-specific performance budget matrix | scene_specific_performance_budget_matrix |
| CPU and GPU profiling plan | cpu_and_gpu_profiling_plan |
| Memory budget | memory_budget |
| Asset complexity budget | asset_complexity_budget |
| VFX and transparency budget | vfx_and_transparency_budget |
| Thermal stability test plan | thermal_stability_test_plan |
| Device benchmark procedure | device_benchmark_procedure |
| Performance risk register | performance_risk_register |
| Performance acceptance criteria | performance_acceptance_criteria |

## Role records

| Stable ID and upstream links | Priority | Basis and result | profile conditions | budget | measured counter | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
