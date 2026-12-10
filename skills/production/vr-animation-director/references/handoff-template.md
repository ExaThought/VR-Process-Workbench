# — VR Animation Director handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Animation production direction | animation_production_direction |
| Animation sequence inventory | animation_sequence_inventory |
| Motion quality standards | motion_quality_standards |
| Animation timing matrix | animation_timing_matrix |
| Key pose references | key_pose_references |
| Animation dependency matrix | animation_dependency_matrix |
| Animation acceptance criteria | animation_acceptance_criteria |
| Animation quality review | animation_quality_review |

## Role records

| Stable ID and upstream links | Priority | Basis and result | key pose | cue timing | motion constraints | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
