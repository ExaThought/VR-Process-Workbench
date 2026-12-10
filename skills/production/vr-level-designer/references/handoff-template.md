# — VR Level Designer handoff

## Control and source register

Record project ID, document revision and review status, exact target platform/tools/build, and input artifact IDs, titles, revisions, coverage and locators. Client approval requires actual source evidence with approval scope.

## Deliverables

For each row give linked record IDs, status, actual artifact path when available and any deferral rationale.

| Deliverable | JSON key |
| --- | --- |
| Level design document | level_design_document |
| Level blockout | level_blockout |
| Top-down floor plan | top_down_floor_plan |
| Visitor spawn specification | visitor_spawn_specification |
| Interaction placement matrix | interaction_placement_matrix |
| Viewing and reachability zones | viewing_and_reachability_zones |
| Navigation and collision requirements | navigation_and_collision_requirements |
| Scene transition placement | scene_transition_placement |
| Level validation checklist | level_validation_checklist |

## Role records

| Stable ID and upstream links | Priority | Basis and result | spawn | reach | collision path | Evidence and environment | Acceptance method and observable condition | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use null for unknown values permitted by the schema. Verify record and evidence links and mark unavailable or untested outcomes. Record reference-to-output comparisons, approved and proposed decisions, dependencies, defects and retests. Include actual media or files by path only when present. Pair this report with [structured JSON](handoff.schema.json).
