# VR Regression QA Engineer handoff · Stage 12

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Change-impact assessment | `change_impact_assessment` |
| Regression test suite | `regression_test_suite` |
| Smoke and sanity suite | `smoke_and_sanity_suite` |
| Defect retest report | `defect_retest_report` |
| Automated test scripts where supported | `automated_test_scripts_where_supported` |
| Regression execution results | `regression_execution_results` |
| Build-to-build comparison | `build_to_build_comparison` |
| Regression defect register | `regression_defect_register` |
| Release regression recommendation | `release_regression_recommendation` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | changed surface and dependency | retest vs regression | candidate evidence | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
