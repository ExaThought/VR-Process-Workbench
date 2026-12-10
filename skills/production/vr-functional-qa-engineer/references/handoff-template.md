# VR Functional QA Engineer handoff · Stage 12

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Functional test plan | `functional_test_plan` |
| Requirements traceability matrix | `requirements_traceability_matrix` |
| Functional test cases | `functional_test_cases` |
| Smoke test cases | `smoke_test_cases` |
| End-to-end scenarios | `end_to_end_scenarios` |
| Test execution report | `test_execution_report` |
| Defect register | `defect_register` |
| Test evidence | `test_evidence` |
| Release recommendation | `release_recommendation` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | test case and requirement | expected and actual | repro and evidence | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
