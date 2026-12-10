# VR Visual Quality Reviewer handoff · Stage 11

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Visual discrepancy report | `visual_discrepancy_report` |
| Reference-to-output comparison | `reference_to_output_comparison` |
| Annotated defect screenshots | `annotated_defect_screenshots` |
| Root-cause assessment | `root_cause_assessment` |
| Prioritized correction backlog | `prioritized_correction_backlog` |
| Visual quality scorecard | `visual_quality_scorecard` |
| Regression review requirements | `regression_review_requirements` |
| PASS, FAIL or BLOCKED recommendation | `pass_fail_or_blocked_recommendation` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | reference and view | discrepancy and severity | independent verdict | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
