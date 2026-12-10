# Industrial VR requirements example

## Project overview and source register

**Cooling cartridge receiving inspection pilot** · Revision 0.1 · Draft baseline

Rehearse the approved label inspection procedure in XR. The operating environment is a client receiving training room with standalone headsets. The source excerpts below are fictional.

| ID | Source | Type | Version | Authority | Review | Coverage |
| --- | --- | --- | --- | --- | --- | --- |
| SRC-001 | Pilot brief | signed scope | Rev A | Training Lead | reviewed | Pending |
| SRC-002 | WI-07 Cartridge Receiving | SOP | Rev D | Quality Lead | reviewed | Pilot scope covers sections 2–4. |
| SRC-003 | Pilot site note | deployment documentation | Pending | Site IT lead | reviewed | Captures the approved offline constraint. Headset model is pending. |

- SRC-001 §1 requires rehearsal before live stock handling, adopts WI-07 §§2–4, and explicitly requires the simulation to prevent disposition until the comparison is complete. §2 requires both approved cases correct on the first assessed attempt and assigns the facilitator assessment sheet to the Training Lead. §3 excludes inventory integration.
- SRC-002 §2 requires comparing label and receipt lot codes before disposition. §3 specifies Accept for a match. §4 specifies Hold for a mismatch.
- SRC-003 §1 specifies client-supplied standalone headsets, Wi-Fi disabled throughout the pilot, and Site IT ownership of the device inventory. §2 assigns approved sample provision to Quality and leaves file format open.

## Business problem

New receiving associates need a way to rehearse cartridge label disposition before handling live stock. (SRC-001 §1, confirmed.)

## Business and experience objectives and success metrics

| ID | Type | Objective | Metric | Baseline | Target | Window | Data source | Owner | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OBJ-001 | business | Prepare receiving associates for label disposition before live stock handling. | Pending | Pending | Pending | Pending | Pending | Training Lead | SRC-001 §1 | confirmed |
| OBJ-002 | experience | Classify both approved cases correctly on the first assessed attempt. | Correct cases on the first assessed attempt (count out of 2) | Pending | 2 of 2 per associate | First assessment after rehearsal | Facilitator assessment sheet | Training Lead | SRC-001 §2 | confirmed |

## Stakeholder register

| ID | Role | Interest | Authority | Evidence |
| --- | --- | --- | --- | --- |
| STK-001 | Training Lead | Pilot scope and assessment results | Signs off pilot scope and owns the assessment sheet. | SRC-001 §1, SRC-001 §2 |
| STK-002 | Quality Lead | Accuracy of the receiving procedure and test labels | Owns WI-07 and approves training label samples. | SRC-002 §2, SRC-003 §2 |
| STK-003 | Site IT lead | Headset readiness and offline operation | Confirms device inventory and site readiness. | SRC-003 §1 |

## Target audience profiles

| ID | Group | Tasks and setting | Needs and accessibility | Evidence |
| --- | --- | --- | --- | --- |
| AUD-001 | New receiving associates | Rehearse checking lot codes against receipts before handling live stock. | Pending | SRC-001 §1, SRC-002 §2 |

## Requirements

### Business

| ID | Statement | Evidence | Confirmation | Priority | Verification | Objectives | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-001 | The pilot assessment shall require each associate to classify both approved cases correctly on the first assessed attempt. | SRC-001 §2 | confirmed. Signed pilot brief specifies the performance target. | Must (confirmed). Required in the approved pilot materials. | analysis | OBJ-001, OBJ-002 | AC-001 |

### Functional

| ID | Statement | Evidence | Confirmation | Priority | Verification | Objectives | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FR-001 | The simulation shall require the associate to compare the label lot code with the receipt lot code before recording a disposition. | SRC-001 §1, SRC-002 §2 | confirmed. The signed pilot brief explicitly requires the simulation to enforce the sequence in WI-07. | Must (confirmed). Required in the approved pilot materials. | test | OBJ-002 | AC-002 |
| FR-002 | The simulation shall support recording Accept for a matching lot code after comparison. | SRC-002 §3 | confirmed. WI-07 defines the matching case included in signed pilot scope. | Must (confirmed). Required in the approved pilot materials. | test | OBJ-002 | AC-003 |
| FR-003 | The simulation shall support recording Hold for a mismatched lot code after comparison. | SRC-002 §4 | confirmed. WI-07 defines the mismatch case included in signed pilot scope. | Must (confirmed). Required in the approved pilot materials. | test | OBJ-002 | AC-004 |

### Non-functional

No separate obligations were specified in the pilot sources.

### Content

No separate obligations were specified in the pilot sources.

### Hardware and deployment

| ID | Statement | Evidence | Confirmation | Priority | Verification | Objectives | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HWD-001 | The pilot build shall run through the disposition task on the client-supplied standalone headsets with Wi-Fi disabled. | SRC-003 §1 | confirmed. The site note records the approved deployment condition. | Must (confirmed). Required in the approved pilot materials. | demonstration | None | AC-005 |

### Operational

No separate obligations were specified in the pilot sources.

### Compliance

No separate obligations were specified in the pilot sources.

## Scope and exclusions

| ID | Direction | Boundary | Status | Evidence | Requirements |
| --- | --- | --- | --- | --- | --- |
| SCP-001 | in | Receiving rehearsal and first assessment for WI-07 §§2–4. | confirmed | SRC-001 §1, SRC-001 §2 | BR-001, FR-001, FR-002, FR-003 |
| SCP-002 | out | Inventory system integration for the pilot. | confirmed | SRC-001 §3 | None |

## Assumptions and constraints

| ID | Statement | Evidence | Status | Owner | Validation or impact |
| --- | --- | --- | --- | --- | --- |
| ASM-001 | The approved label samples may be available in a reusable digital format. | SRC-003 §2 | pending | Quality Lead | Obtain the samples and confirm format. Plan label asset creation if reusable digital files are unavailable. |
| CON-001 | Wi-Fi is disabled for training deployment. | SRC-003 §1 | validated | Site IT lead | Deployment verification requires a full run with Wi-Fi disabled. (HWD-001, AC-005) |

## Requirement dependency matrix

| ID | Dependent requirements | Predecessors | External prerequisite | Relationship | Owner | Status | Impact |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DEP-001 | FR-002, FR-003 | FR-001 | Pending | Disposition follows lot-code comparison. | Pending | open | Disposition tests require a working comparison flow. |
| DEP-002 | BR-001, FR-002, FR-003 | None | Quality-approved matching and mismatched label and receipt samples. | Approved cases are required for assessment and acceptance. | Quality Lead | open | QA cannot sign off the sample-based tests until approved fixtures are available. |
| DEP-003 | HWD-001 | None | Client-supplied headset model and access to a pilot device. | Offline demonstration requires a device from the pilot fleet. | Site IT lead | open | Device-specific deployment and acceptance await fleet confirmation. |

## Requirements traceability matrix

| Requirement | Evidence | Objectives | Acceptance | Decisions | Coverage |
| --- | --- | --- | --- | --- | --- |
| BR-001 | SRC-001 §2 | OBJ-001, OBJ-002 | AC-001 | None | Source obligation mapped to acceptance. Sample approval remains open under DEP-002 where applicable. |
| FR-001 | SRC-001 §1, SRC-002 §2 | OBJ-002 | AC-002 | None | Covers the prerequisite that comparison must occur before disposition. |
| FR-002 | SRC-002 §3 | OBJ-002 | AC-003 | None | Source obligation mapped to acceptance. Sample approval remains open under DEP-002 where applicable. |
| FR-003 | SRC-002 §4 | OBJ-002 | AC-004 | None | Source obligation mapped to acceptance. Sample approval remains open under DEP-002 where applicable. |
| HWD-001 | SRC-003 §1 | None | AC-005 | DEC-001 | Site deployment constraint. Pilot model is pending under QST-001. |

## Acceptance criteria

| ID | Requirements | Setup | Action | Pass condition | Method | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC-001 | BR-001 | An associate sits their first assessment with both Quality-approved cases. | Review both recorded classifications on the facilitator assessment sheet. | The sheet records the correct disposition in both cases on the first attempt. | analysis | Completed facilitator assessment sheet. | defined |
| AC-002 | FR-001 | A training case is open and the comparison is incomplete. | Attempt to record a disposition before comparing the codes. | No disposition is recorded while the comparison is incomplete. | test | Test record with comparison and disposition state. | defined |
| AC-003 | FR-002 | An approved case has matching label and receipt lot codes. | Compare both codes and record Accept. | The case records Accept. | test | Recorded disposition for the matching fixture. | defined |
| AC-004 | FR-003 | An approved case has mismatched label and receipt lot codes. | Compare both codes and record Hold. | The case records Hold. | test | Recorded disposition for the mismatch fixture. | defined |
| AC-005 | HWD-001 | The pilot build is available on a client-supplied pilot headset with Wi-Fi disabled. | Launch the build and complete the disposition task. | The build launches and the disposition task completes with Wi-Fi disabled throughout. | demonstration | Device model, build version, Wi-Fi state, and observed completion. | defined |

## Open questions and decision register

| ID | Question | Evidence | Affected IDs | Owner | Status | Impact | Decisions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| QST-001 | Which headset model will Site IT allocate for the pilot, and when can QA access one? | SRC-003 §1 | HWD-001, AC-005, DEP-003 | Site IT lead | open | Needed for device-specific design and deployment acceptance. | DEC-001 |
| QST-002 | Which approved label and receipt samples will Quality supply, and in what format? | SRC-003 §2 | BR-001, AC-001, AC-003, AC-004, ASM-001, DEP-002 | Quality Lead | open | Required to freeze test fixtures and validate visual references. | None |
| QST-003 | How will the Training Lead measure readiness before live stock handling, and what baseline will be used? | SRC-001 §1 | OBJ-001 | Training Lead | open | Needed to assess the business outcome beyond the in-simulation assessment. | None |

| ID | Issue | Options | Affected IDs | Owner | Status | Due | Impact | Resolution | Approval evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DEC-001 | Confirm the device configuration for the offline pilot. | None | HWD-001, AC-005, DEP-003 | Site IT lead | open | Pending | The final deployment setup and headset-specific acceptance cannot be completed. | Pending | None |

## Handoff readiness

- **Can proceed.** Research the WI-07 comparison and disposition flow. Creative development may explore interaction approaches using the approved terminology.
- **Needs validation.** Confirm label fixtures, pilot headset configuration, and business readiness measures.
- **Blocked.** Headset-specific acceptance and formal QA sign-off for sample-based tests.
