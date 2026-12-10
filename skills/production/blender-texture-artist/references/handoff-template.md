# — Blender Texture Artist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| UV-mapped assets | uv_mapped_assets |
| PBR texture sets | pbr_texture_sets |
| Baked texture maps | baked_texture_maps |
| Texture atlas where appropriate | texture_atlas_where_appropriate |
| Texture metadata | texture_metadata |
| Channel-packing specification | channel_packing_specification |
| Texel-density report | texel_density_report |
| Material preview renders | material_preview_renders |
| Texture quality report | texture_quality_report |

## Role records

| Stable ID and upstream links | Priority | Basis and result | UV density | bake settings | channel packing | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
