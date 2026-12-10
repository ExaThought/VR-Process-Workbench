# VR Release Engineer handoff · Stage 13

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Release manifest | `release_manifest` |
| Release version record | `release_version_record` |
| Source-control reference | `source_control_reference` |
| Release notes | `release_notes` |
| Approved defect exception register | `approved_defect_exception_register` |
| Production artifact inventory | `production_artifact_inventory` |
| Dependency and licensing manifest | `dependency_and_licensing_manifest` |
| Rollback procedure | `rollback_procedure` |
| Release readiness checklist | `release_readiness_checklist` |
| Release approval record | `release_approval_record` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | candidate hash and source | approval and exceptions | rollback trigger | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
