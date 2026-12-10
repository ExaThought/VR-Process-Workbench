# — Blender Material Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Blender material library | blender_material_library |
| Material parameter specifications | material_parameter_specifications |
| Required baked textures | required_baked_textures |
| Material preview renders | material_preview_renders |
| Source-to-engine material mapping | source_to_engine_material_mapping |
| Material compatibility report | material_compatibility_report |
| Material reuse recommendations | material_reuse_recommendations |

## Role records

| Stable ID and upstream links | Priority | Basis and result | reference lighting | parameter intent | engine transfer | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
