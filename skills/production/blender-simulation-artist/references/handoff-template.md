# — Blender Simulation Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Editable simulation source | editable_simulation_source |
| Simulation configuration | simulation_configuration |
| Preview simulation | preview_simulation |
| Approved simulation bake | approved_simulation_bake |
| Runtime representation | runtime_representation |
| Export settings and dependency manifest | export_settings_and_dependency_manifest |
| Simulation preview evidence | simulation_preview_evidence |
| Runtime complexity assessment | runtime_complexity_assessment |
| Known simulation limitations | known_simulation_limitations |

## Role records

| Stable ID and upstream links | Priority | Basis and result | domain contacts | cache revision | import playback | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
