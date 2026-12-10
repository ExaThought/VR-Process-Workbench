# — VR Material Art Director handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Material art direction document | material_art_direction_document |
| Material reference library | material_reference_library |
| Surface appearance specification | surface_appearance_specification |
| Material ID registry | material_id_registry |
| PBR appearance targets | pbr_appearance_targets |
| Surface detail hierarchy | surface_detail_hierarchy |
| Wear and imperfection guidelines | wear_and_imperfection_guidelines |
| Material comparison renders or reference boards | material_comparison_renders_or_reference_boards |
| Material quality checklist | material_quality_checklist |

## Role records

| Stable ID and upstream links | Priority | Basis and result | surface family | roughness response | wear | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
