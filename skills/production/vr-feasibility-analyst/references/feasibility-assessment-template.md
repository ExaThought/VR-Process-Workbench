# Feasibility assessment template

## Document control and executive summary

| Project ID | Report version | Assessment date | Review status | Client approval of this report |
| --- | --- | --- | --- | --- |
| [Supplied ID or Unknown] | [Version] | [Date] | [Draft, self-reviewed, or reviewed] | [Not provided, pending, approved, or rejected. If approved or rejected, cite actor, exact version, scope, and source.] |

Record project title, decision requested, and what the proposed project must achieve. Summarize the strongest evidence, largest constraints, and decision outlook. Identify known budget and schedule limits, qualifying assumptions, and uncertainty. Avoid precise delivery or cost estimates unless reliable project inputs support them.

## Input and target register

| ID | Document title and original ID | Version and date | Issuer and URL or artifact | Review status, access date, and coverage |
| --- | --- | --- | --- | --- |
| SRC-001 | [Title and original ID if supplied] | [Exact version and date or Unknown] | [Issuer and location] | [Reviewed, partial, unavailable; access limitation and impact] |

| ID | Target, OS and runtime | Engine, render path, build and deployment | Operating and acceptance constraints |
| --- | --- | --- | --- |
| TGT-001 | [Device and known versions] | [Settings or unknowns] | [Venue, input, quality, timing and budget] |

Record specific locators when citing source material. Use the evidence register and requirement matrix in [requirement feasibility](requirement-feasibility-matrix.md).

## Upstream items and traceability

| Source ID | Exact upstream ID | Kind and label | Locator |
| --- | --- | --- | --- |
| SRC-001 | [Original ID] | [Requirement, component, reference, research finding, assumption, risk, or unresolved question] | [Page, section, timestamp, or other location] |

| Local record | Upstream links |
| --- | --- |
| FEA-001 | [Source ID and exact original ID for each link] |

When the assessment introduces a local component or reference, register its `CMP` or `REF` ID, label, citation, relevant evidence IDs, and limitations. See the [identifier contract](input-output-contract.md).

## Assumptions and unresolved questions

| ID | Assumption | Status and evidence | Decision impact | Validation needed and role |
| --- | --- | --- | --- | --- |
| ASN-001 | [Explicit premise] | [Unverified, verified, or invalidated; EVD IDs] | [What depends on it] | [Evidence and role] |

| ID | Unresolved question | Status and related records | Decision impact | Next evidence, role, and resolution if any |
| --- | --- | --- | --- | --- |
| QST-001 | [Decision-critical question or unavailable information] | [Open, blocked, or resolved; linked IDs] | [What depends on resolution] | [Evidence required, responsible role, and cited outcome when resolved] |

## Assessment by area

| ID | Area | Finding and constraints | Requirement and evidence IDs | Validation or next decision |
| --- | --- | --- | --- | --- |
| ASM-001 | [Hardware, engine/software, visual quality, interaction, assets, performance, team capability, production complexity, or commercial and schedule] | [Assessment or material gap] | [FEA and EVD IDs] | [How to confirm or close] |

Cover all listed areas. Record an unknown finding and its next step when evidence is absent. Use the [hardware checklist](hardware-assessment-checklist.md) and [skill-gap assessment](skill-gap-assessment.md) where relevant. For assets, check access, fit, representative quality, rights, version, cleanup, and acceptance owner. For production complexity, show which dependencies or specialized tasks drive it. For commercial and schedule review, identify what the budget, allocation, supplier, or schedule can or cannot support given the evidence.

## Dependencies and blockers

| ID | Dependency | State | Affected requirements or gates | Owner and closure |
| --- | --- | --- | --- | --- |
| DEP-001 | [Asset, decision, external work, environment, or access] | [Open, satisfied, blocked] | [FEA IDs and gated work] | [Role and evidence] |

## Risks, alternatives, and validation

Use the [risk matrix](risk-assessment-matrix.md) and [POC template](proof-of-concept-backlog-template.md).

| ID | Production option | Requirements preserved or changed | Quality, performance, effort and operational trade-offs | Approval, evidence and validation |
| --- | --- | --- | --- | --- |
| ALT-001 | [Option] | [FEA IDs, retained actions, and any changed outcomes] | [Bounded benefits and costs] | [Proposed, approved, or rejected, owner, evidence and next decision] |

## Preliminary scope recommendation and discovery decision

| ID | Scope recommendation | Affected requirements | Basis and approving role | Status |
| --- | --- | --- | --- | --- |
| SCP-001 | [Retain, stage, substitute, defer, or investigate] | [FEA IDs] | [Evidence, rationale, owner] | [Proposed, approved, rejected] |

Record a go, conditional go, or no-go, the exact creative development scope covered, the decision authority, and approval state. List work that can proceed now and work that stays gated. Register conditions using `GAT` IDs, with linked requirements or dependencies, a closure criterion and accountable role. Cite the actual closure evidence before marking a gate satisfied. Carry unresolved production decisions forward using the [discovery exit checklist](discovery-exit-checklist.md).

Use the stated IDs consistently. For structured data, use empty arrays for absent items and null for allowed unknown scalar fields. Record material gaps, including unavailable team or threshold data, in the findings and associated dependency or gate rather than implying validation.
