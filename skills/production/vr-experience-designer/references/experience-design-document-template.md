# Stage 2 experience design document

## Input and output contract

Accept discovery, requirements, domain and feasibility evidence, creative vision and approved concept, pillars, gameplay and mechanics, audience, target hardware, input, timing and operating requirements. Preserve relevant IDs exactly and distinguish approved, proposed, unavailable, and conflicting inputs. Identify whether the phase or state depends on missing evidence and who can close it. Incomplete briefs can support a provisional design.

Deliver a readable Markdown specification, a matching JSON package, and Mermaid end-to-end and branching views where useful. Keep diagrams consistent with the same state and transition table. Include project ID, report version and date, review and client approval status, and source versions and coverage. Cite version-specific authority for approval. Mark missing fields unknown or null where allowed.

## Scope, journey, and phase registry

State the goal, starting conditions, valid completion and safe early exit, operative constraints, and specialist handoff. Use the [journey map](user-journey-map.md). For each phase record the purpose, source-qualified requirements and creative pillars, environment context, emotional intent, user objective, entry conditions, available actions and mechanics, information and observations, completion, automatic progression, branch and recovery conditions, transition intent, estimated duration, and linked acceptance checks.

## States, transitions, and recovery

Use the [diagram and state template](state-transition-diagram-template.md) and [recovery matrix](recovery-flow-matrix.md). Record state entry and exit, mechanics, allowed and restricted actions, content presentation, completion, timeout, tracking loss, legal next and recovery states. Include transitions between environments, logical phase changes, branches, session interruptions, reset, and facilitator permissions as applicable. Keep final gestures and technical architecture with their owners.

## Timing and review

Use the [timing template](experience-timing-budget.md) and [accessibility checklist](accessibility-checklist.md). Specify onboarding and offboarding, operational limits, comfort and information load. Run representative path walkthroughs and the [review checklist](experience-quality-review-checklist.md).

| Upstream item and locator | Phase, state, or transition | Design response | Coverage and verification |
| --- | --- | --- | --- |
| SRC-001 / FR-07, section 3 | PHS-001, STATE-001, TRANS-001, AC-001 | [What happens and why] | [Addressed in design, conditional, conflicting, open or out of scope] |

Preserve document, requirement, pillar, and mechanic IDs in a source register and upstream item register. Use `SRC-001 / original ID` in Markdown and a `source_id` and `upstream_id` pair in JSON. Identical raw IDs from different source documents stay distinct. Use stable local `PHS`, `STATE`, `TRANS`, `JRN`, `TIM`, `PAT`, `AC`, and `VAL` IDs. Distinguish local phases from upstream phase records.
