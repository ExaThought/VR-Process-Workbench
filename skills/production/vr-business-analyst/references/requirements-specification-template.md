# Requirements specification template

Use the sections below in order. Keep a section when evidence is missing and record the gap, question, or reason it does not apply. Use ISO dates when known. Indicate revision and baseline status in both formats.

## Project overview and source register

Record project name, revision, baseline status (`draft` or `approved`), purpose, input coverage, operating environment, and handoff readiness. Describe what can proceed, what needs validation, and what is blocked. An approved baseline requires explicit approval evidence and applies only to the confirmed scope.

| Source ID | Source title | Type | Version or date | Author or issuing authority | Review status |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | [Title] | [SOP, email, video, etc.] | [Version/date or unknown] | [Role or unknown] | [reviewed, partial, or unreviewed] |

Use precise locators such as section and step, page, message date and sender, timestamp range, or image identifier and region. Mark inaccessible attachments and coverage limitations. A locator for a gap may identify the reviewed area or source list where the information was absent.

## Business problem

Describe who experiences the problem, the current operation, the gap, and the impact. Cite evidence and indicate whether the statement is confirmed or an analyst interpretation. Record unknown impacts as such.

## Business and experience objectives and success metrics

| Objective ID | Type | Objective | Metric and unit | Baseline | Target | Measurement window and data source | Owner | Evidence and status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OBJ-001 | [business or experience] | [Outcome] | [Measure] | [Value or pending] | [Value or pending] | [When and how] | [Role or pending] | [Source and status] |

Distinguish project outcomes from product acceptance tests. Record discovery actions in the question register. If the business objective itself is unknown, record that gap. Proposed targets require validation and cannot become pass/fail criteria before approval.

## Stakeholder register

| ID | Stakeholder or role | Interest | Decision or approval authority | Evidence |
| --- | --- | --- | --- | --- |
| STK-001 | [Role] | [Interest] | [Authority or pending] | [Source and locator] |

## Target audience profiles

| ID | User group | Tasks and setting | Needs, prior experience, and accessibility considerations | Evidence |
| --- | --- | --- | --- | --- |
| AUD-001 | [Group] | [Tasks and context] | [Evidence-backed needs or pending] | [Source and locator] |

## Requirements

Group the register under business, functional, non-functional, content, hardware and deployment, operational, and compliance headings. Use the same columns in each group. A cross-cutting requirement gets one primary ID and may be referenced from other sections. A statement that bundles independently verifiable obligations needs separate IDs.

| ID | Statement | Evidence and locator | Confirmation status and basis | MoSCoW priority, status, rationale | Verification method | Objective IDs | Acceptance IDs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FR-001 | [Actor or system, behavior, and conditions] | [Source and locator] | [Status plus authority or rationale] | [Value, status, rationale] | [Method] | [IDs] | [IDs] |

| Category | ID prefix |
| --- | --- |
| Business | BR |
| Functional | FR |
| Non-functional | NFR |
| Content | CNT |
| Hardware and deployment | HWD |
| Operational | OPS |
| Compliance | CMP |

Additional IDs use `SCP` for scope items, `ASM` for assumptions, `CON` for constraints, `DEP` for dependencies, `AC` for acceptance criteria, `QST` for questions, `DEC` for decisions, and `CHG` for changes. Use three or more digits. Preserve IDs through revisions and keep superseded IDs in revision history.

- Confirmation status is `confirmed` for an explicitly accepted requirement or an obligation in an applicable governing source, `pending_confirmation` for an explicit request without sufficient authority or a disputed claim, `inferred` for an analyst deduction, and `recommendation` for an optional analyst proposal. Record the rationale or authority.
- MoSCoW values are `Must` (release or contractual necessity), `Should` (important with a tolerable deferral or workaround), `Could` (optional benefit), and `Won't` (explicit exclusion or deferral for the stated release). Priority status is `confirmed`, `proposed`, or `pending`. When release priority is undecidable, use `pending` with a null value in JSON. Preserve each stakeholder's stated priority and evidence in the rationale and link the decision.
- Verification methods are test, demonstration, inspection, analysis, stakeholder validation, or pending. Identify the environment and evidence needed in the linked criteria. A planned method and a confirmed method may both be useful even while a threshold is pending.

## Scope and exclusions

| ID | Direction | Item and release boundary | Confirmation status | Evidence | Affected requirement IDs |
| --- | --- | --- | --- | --- | --- |
| SCP-001 | [in or out] | [Boundary] | [Status] | [Source and locator] | [IDs] |

Keep proposed boundaries visible with their status. Use a question for a material unknown with no basis to put it on either side.

## Assumptions and constraints

| ID | Statement | Evidence | Status | Owner | Validation or impact |
| --- | --- | --- | --- | --- | --- |
| ASM-001 | [Working hypothesis] | [Source and locator] | [pending, validated, or rejected] | [Role or pending] | [How it will be verified and impact if false] |
| CON-001 | [Limitation and boundary] | [Source and locator] | [pending, validated, or rejected] | [Role or pending] | [Affected IDs and consequence] |

## Dependency and traceability matrices

Use the [matrix template](traceability-matrix-template.md).

## Acceptance criteria

| ID | Requirement IDs | Preconditions or test setup | Action or input | Observable pass condition | Verification method and evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| AC-001 | [IDs] | [Device, role, state or data] | [Action or stimulus] | [Approved observable result, or open threshold] | [Method and record] | [defined, proposed, or pending] |

Use `defined` for evidence-backed criteria, `proposed` for testable criteria awaiting approval, and `pending` for material gaps. A pending criterion has no pass condition until the blocking question is answered.

## Open questions and decision register

| Question ID | Question | Evidence | Affected IDs | Owner | Status | Blocking impact | Decision IDs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| QST-001 | [Specific question] | [Source and locator] | [IDs] | [Role or pending] | [open or answered] | [What the answer unlocks] | [IDs] |

| Decision ID | Issue and options with source locators | Affected IDs | Owner | Status and due date | Impact | Resolution and approval evidence |
| --- | --- | --- | --- | --- | --- | --- |
| DEC-001 | [Options or trade-offs] | [IDs] | [Role or pending] | [open, decided, or deferred] | [Consequence] | [Pending or approved outcome and source] |

For a revision, add a change log with change IDs, source and locator, prior and proposed states, affected IDs, downstream impact, and approval status. In JSON use `null` for unknown scalar values where the schema permits it and empty arrays for entries or links absent from the evidence. Preserve unknowns and their impact in the relevant section, questions, or handoff readiness.
