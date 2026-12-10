# VR Performance QA Engineer handoff · Stage 12

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Performance test plan | `performance_test_plan` |
| Benchmark scenario registry | `benchmark_scenario_registry` |
| Device performance measurements | `device_performance_measurements` |
| CPU and GPU frame-time report | `cpu_and_gpu_frame_time_report` |
| Memory and loading report | `memory_and_loading_report` |
| Thermal stability assessment | `thermal_stability_assessment` |
| Endurance test results | `endurance_test_results` |
| Performance defect register | `performance_defect_register` |
| Performance acceptance recommendation | `performance_acceptance_recommendation` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | test workload and candidate | frame distribution and resource evidence | threshold verdict | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
