# — CAD Conversion Specialist handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Converted editable mesh assets | converted_editable_mesh_assets |
| Source-to-runtime component mapping | source_to_runtime_component_mapping |
| CAD assembly hierarchy | cad_assembly_hierarchy |
| Conversion settings | conversion_settings |
| Geometry accuracy assessment | geometry_accuracy_assessment |
| Tessellation and complexity report | tessellation_and_complexity_report |
| Duplicate geometry report | duplicate_geometry_report |
| Missing component register | missing_component_register |
| Conversion manifest | conversion_manifest |

## Role records

| Stable ID and upstream links | Priority | Basis and result | tessellation | units and dimensions | component mapping | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
