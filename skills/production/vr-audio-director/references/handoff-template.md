# — VR Audio Director handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Audio direction specification | audio_direction_specification |
| Audio asset and event registry | audio_asset_and_event_registry |
| Audio routing and mixing plan | audio_routing_and_mixing_plan |
| Spatial audio placement specification | spatial_audio_placement_specification |
| Narration priority and ducking rules | narration_priority_and_ducking_rules |
| Audio transition requirements | audio_transition_requirements |
| Audio acceptance criteria | audio_acceptance_criteria |
| Integrated audio review | integrated_audio_review |

## Role records

| Stable ID and upstream links | Priority | Basis and result | priority and bus | duck and restore | transition | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
