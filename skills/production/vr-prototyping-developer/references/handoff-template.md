# — VR Prototyping Developer handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Proof-of-concept implementation | proof_of_concept_implementation |
| Prototype development map | prototype_development_map |
| Test hypothesis | test_hypothesis |
| Acceptance criteria | acceptance_criteria |
| Test build where supported | test_build_where_supported |
| Device benchmark results where available | device_benchmark_results_where_available |
| Screenshot or video evidence | screenshot_or_video_evidence |
| Technical findings | technical_findings |
| Implementation recommendation | implementation_recommendation |

## Role records

| Stable ID and upstream links | Priority | Basis and result | hypothesis | test build | pass observation | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
