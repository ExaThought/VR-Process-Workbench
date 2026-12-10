# — VR Technical Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Art-to-engine pipeline specification | art_to_engine_pipeline_specification |
| Asset production standards | asset_production_standards |
| Mesh and topology checklist | mesh_and_topology_checklist |
| UV and texture standards | uv_and_texture_standards |
| Material conventions | material_conventions |
| Rigging and animation conventions | rigging_and_animation_conventions |
| Export and import presets | export_and_import_presets |
| LOD and collision specification | lod_and_collision_specification |
| Asset manifest schema | asset_manifest_schema |
| Asset validation checklist | asset_validation_checklist |
| Blender-to-Unreal integration procedure | blender_to_unreal_integration_procedure |

## Role records

| Stable ID and upstream links | Priority | Basis and result | units and axes | export mapping | import check | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
