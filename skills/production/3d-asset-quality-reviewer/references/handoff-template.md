# — 3D Asset Quality Reviewer handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Asset quality scorecard | asset_quality_scorecard |
| Visual comparison report | visual_comparison_report |
| Geometry validation report | geometry_validation_report |
| Technical validation report | technical_validation_report |
| Defect register | defect_register |
| Severity classifications | severity_classifications |
| Corrective recommendations | corrective_recommendations |
| Regression validation requirements | regression_validation_requirements |
| PASS, FAIL or BLOCKED recommendation | pass_fail_or_blocked_recommendation |

## Role records

| Stable ID and upstream links | Priority | Basis and result | inspection | severity | regression | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
