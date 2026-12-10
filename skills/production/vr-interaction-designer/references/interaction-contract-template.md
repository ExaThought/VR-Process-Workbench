# XR interaction specification

## Input and output contract

Accept relevant client requirements, domain and technical research, geometry, hardware and feasibility checks, approved concept, gameplay and experience state outputs, input mode, and accessibility conditions. Review the source versions, applicable device and runtime, scope and approved baseline. If input is partial, document unknown dependencies and propose enough detail for review. Do not rewrite existing gameplay or treat a proposal as approval.

Deliver Markdown, structured JSON, interaction state diagrams, and the registries below. Include project ID, design revision and date, review status, client approval and scope. Use the applicable approval record and its precise source locator. Cite source title, version and review coverage, plus URL, artifact and location where available. The contract is implementation-independent.

## Interaction registry

| Field | Content |
| --- | --- |
| ID, name and trace | [INT ID; source-qualified requirement, gameplay, and experience state IDs] |
| Category, target and supported input | [Action type, OBJ ID or upstream component, applicable input and verification status] |
| Objective and prerequisites | [Intended physical goal, active experience state, setup and required prior conditions] |
| Discovery and activation | [Affordance, candidate focus, guard, intentional input action and arbitration] |
| Object response | [Ownership, response, movement and alignment constraints; asset references] |
| Completion and invalid action | [Observable success, rejected actions and progress consequences] |
| Interruption and recovery | [Cancellation, physical release, reset, lost input, accidental activation and re-entry] |
| Timing, feedback and events | [Estimated duration and basis, FDB IDs, logical EVT IDs, precedence] |
| Accessibility and validation | [Reach and posture, alternatives, POC and test owners, positive and negative AC IDs] |

Use the [state machine template](interaction-state-machine-template.md) for each contract. Include the gesture/input map, event registry, asset requirements, feedback and error/recovery matrices, accessibility checks, and requirement traceability. Describe sensory intent and observable behaviors in terms usable by artists, animation, audio, developers and QA. Preserve confirmed procedures and hand detailed implementation to production.

| Source qualified item | Interaction and design records | Coverage and verification |
| --- | --- | --- |
| SRC-001 / FR-08, section 5 | INT-001, IST-001, EVT-001, AC-001 | [Addressed, conditional, conflicting, open, or out of scope] |

Preserve original IDs and distinguish identical IDs in different sources. Use `SRC-001 / original ID` in Markdown and `source_id` and `upstream_id` in JSON. Local prefixes are `SRC` for sources, `OBJ` for interactive targets and interfaces, `INP` for mappings, `INT` for contracts, `IST` for interaction states, `ITR` for transitions, `EVT` for events, `FDB` for feedback, `REC` for recovery, `AC` for acceptance and `VAL` for open checks. Preserve local IDs across revisions. Distinguish local interaction states from upstream experience states.
