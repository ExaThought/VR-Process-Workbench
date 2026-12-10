# — VR Technical Architect handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Software architecture document | software_architecture_document |
| System responsibility matrix | system_responsibility_matrix |
| Architecture diagrams | architecture_diagrams |
| Manager integration specification | manager_integration_specification |
| Initialization and shutdown sequences | initialization_and_shutdown_sequences |
| Event contract registry | event_contract_registry |
| Data schemas | data_schemas |
| State-transition architecture | state_transition_architecture |
| Module dependency graph | module_dependency_graph |
| Project folder structure | project_folder_structure |
| Naming conventions | naming_conventions |
| Architecture acceptance criteria | architecture_acceptance_criteria |

## Role records

| Stable ID and upstream links | Priority | Basis and result | state owner | event precedence | cleanup | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
