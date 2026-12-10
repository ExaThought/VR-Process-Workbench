# — VR Production Designer handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Master production breakdown | master_production_breakdown |
| Scene-level asset inventory | scene_level_asset_inventory |
| Asset reuse matrix | asset_reuse_matrix |
| Production task backlog | production_task_backlog |
| Work breakdown structure | work_breakdown_structure |
| Dependency matrix | dependency_matrix |
| Responsibility assignment matrix | responsibility_assignment_matrix |
| Effort and capacity assessment | effort_and_capacity_assessment |
| Production milestone plan | production_milestone_plan |
| Critical path analysis | critical_path_analysis |
| Production risk register | production_risk_register |
| Definition of done for each production discipline | definition_of_done_for_each_production_discipline |

## Role records

| Stable ID and upstream links | Priority | Basis and result | owner capacity | predecessors | definition of done | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
