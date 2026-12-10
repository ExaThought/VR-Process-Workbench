# — Blender Organic Modelling Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Editable Blender source | editable_blender_source |
| High-detail source geometry where required | high_detail_source_geometry_where_required |
| Retopologized game-ready mesh | retopologized_game_ready_mesh |
| Deformation-ready geometry | deformation_ready_geometry |
| Reference comparison renders | reference_comparison_renders |
| Geometry and topology report | geometry_and_topology_report |
| Asset manifest | asset_manifest |

## Role records

| Stable ID and upstream links | Priority | Basis and result | sculpt | retopology | deformation sample | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
