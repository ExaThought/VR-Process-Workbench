# Unreal Integration Developer handoff · Stage 10

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Fully integrated application candidate | `fully_integrated_application_candidate` |
| Manager integration matrix | `manager_integration_matrix` |
| Runtime event-flow diagram | `runtime_event_flow_diagram` |
| Initialization sequence | `initialization_sequence` |
| Scene transition integration | `scene_transition_integration` |
| Session reset integration | `session_reset_integration` |
| Dependency validation report | `dependency_validation_report` |
| End-to-end execution evidence | `end_to_end_execution_evidence` |
| Integration defect register | `integration_defect_register` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | cross-system contract | subscription and ordering | integrated evidence | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
