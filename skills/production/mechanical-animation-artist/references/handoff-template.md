# — Mechanical Animation Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Editable animation source | editable_animation_source |
| Engine-ready animation clips | engine_ready_animation_clips |
| Motion timing specification | motion_timing_specification |
| Mechanical synchronization report | mechanical_synchronization_report |
| Animation event requirements | animation_event_requirements |
| Export manifest | export_manifest |
| Preview videos where supported | preview_videos_where_supported |
| Mechanical accuracy assessment | mechanical_accuracy_assessment |

## Role records

| Stable ID and upstream links | Priority | Basis and result | axis | event and phase | round-trip clip | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
