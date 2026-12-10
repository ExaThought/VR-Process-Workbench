# Unreal XR Developer handoff · Stage 10

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Configured XR project | `configured_xr_project` |
| XR Pawn implementation | `xr_pawn_implementation` |
| XR plugin compatibility report | `xr_plugin_compatibility_report` |
| Input and tracking configuration | `input_and_tracking_configuration` |
| Session lifecycle handling | `session_lifecycle_handling` |
| Tracking recovery behavior | `tracking_recovery_behavior` |
| Device integration documentation | `device_integration_documentation` |
| Build and physical-device validation evidence | `build_and_physical_device_validation_evidence` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | runtime and plugin tuple | tracking origin | device lifecycle | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
