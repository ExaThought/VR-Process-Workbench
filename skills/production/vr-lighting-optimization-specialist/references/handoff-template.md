# VR Lighting Optimization Specialist handoff · Stage 11

## Project, release candidate and reviewed inputs

Record project ID, stage, specialist, output revision and review status. Specify product candidate ID (commit/build, hash or exact artifact revision), engine or tool version, hardware, runtime/OS, and approved configuration. Record each input ID, title, version, access status and locator. Identify assumptions and scope gaps explicitly.

## Deliverable register

For each deliverable, show inclusion status, actual output path or linked report records, and the reason for a blocked or deferred item. Keep modified files and assets in the change manifest with their original revision and recovery method.

| Deliverable | Registry field |
| --- | --- |
| Lighting optimization report | `lighting_optimization_report` |
| Baseline and optimized lighting configuration | `baseline_and_optimized_lighting_configuration` |
| Before-and-after comparison | `before_and_after_comparison` |
| GPU cost measurements | `gpu_cost_measurements` |
| Lightmap and reflection assessment | `lightmap_and_reflection_assessment` |
| Visual quality impact report | `visual_quality_impact_report` |
| Remaining lighting risks | `remaining_lighting_risks` |

## Verification records

| ID / upstream links | Candidate | Priority | Expected and observed result | lighting change | matched visual evidence | device metrics | Evidence / scope | Outcome / owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per independently verifiable requirement, outcome or finding. Distinguish planned, blocked, failed, passed and inapplicable. For executed checks give the action, conditions and observable result with evidence from the same candidate. An approval record requires named human authority, scope and evidence for that same candidate. Separate review of documents from release authorization.

## Assumptions, defects, rollback and decision

Record the issue's impact, owner, next check and gate affected. List reversible changes, post-change checks and validated recovery steps. Keep Markdown paths, decisions and status in agreement with the [JSON schema](handoff.schema.json).
