# VR Device QA Engineer handoff · Stage 12

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Device compatibility matrix | `device_compatibility_matrix` |
| Installation and launch report | `installation_and_launch_report` |
| Hardware-specific test cases | `hardware_specific_test_cases` |
| Tracking validation report | `tracking_validation_report` |
| Offline functionality report | `offline_functionality_report` |
| Lifecycle and interruption test results | `lifecycle_and_interruption_test_results` |
| Device defect register | `device_defect_register` |
| Physical-device validation evidence | `physical_device_validation_evidence` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | hardware and OS tuple | install and lifecycle | offline evidence | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
