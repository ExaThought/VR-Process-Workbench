# — Unreal Cinematic Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Unreal Level Sequence assets | unreal_level_sequence_assets |
| Sequence binding registry | sequence_binding_registry |
| Timeline track specification | timeline_track_specification |
| Animation and effect synchronization | animation_and_effect_synchronization |
| Event integration requirements | event_integration_requirements |
| Sequence reset behavior | sequence_reset_behavior |
| Cinematic preview evidence | cinematic_preview_evidence |
| Sequence validation report | sequence_validation_report |

## Role records

| Stable ID and upstream links | Priority | Basis and result | actor binding | cue anchor | repeat and reset | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
