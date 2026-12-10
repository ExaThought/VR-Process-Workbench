# Requirement feasibility matrix

Preserve the requirement statement, priority or criticality, and baseline approval status. Assign a local assessment ID and link each requirement using its source ID and exact upstream ID, with the source locator and specific target. Split assessment rows where different requirements or deployment configurations need different decisions. If a concept lacks requirement IDs, use a local assessment ID with the source citation and distinguish explicit expectations from inferred proposals.

Use approved for an evidenced baseline, requested for an explicit stakeholder ask awaiting disposition, proposed for an unapproved draft option, inferred for an analyst-derived requirement, and unknown when its status cannot be established.

| ID | Upstream requirement, source and approval | Target | Classification | Basis and evidence | Condition, gap, or expected validation | Links |
| --- | --- | --- | --- | --- | --- | --- |
| FEA-001 | SRC-001 / FR-001 and exact locator | TGT-001 | [Classification] | [Evidence and limits] | [Condition, owner or decision] | [RSK, DEP, POC, ALT IDs] |

| Classification | How to apply |
| --- | --- |
| Feasible | Sufficient applicable evidence supports the stated requirement on the specified target. Match scope and evidence quality to the claim. Project-level performance usually needs an applicable device result. |
| Feasible with conditions | Evidence supports the approach given explicit, achievable bounds or prerequisites. Name the conditions, their owner, and how to verify them. |
| Requires proof of concept | A plausible route exists, and a bounded practical test can close a material uncertainty. State the question that the test must answer. |
| High risk | A known exposure threatens delivery, fidelity, operability, or a committed outcome. A single near-term test or straightforward prerequisite cannot yet remove the significant exposure. |
| Not feasible under current constraints | Applicable evidence establishes a conflict between a required outcome and a hard constraint. State what change would reopen it. |
| Unknown | Missing or conflicting information prevents a defensible conclusion. Identify the smallest information request, confirmation, or investigation needed to make an assessment. |

Use one primary classification per row. Use risk records to retain residual exposure for any classification, including a feasible one. Prefer requires proof of concept over high risk when a bounded test is the decisive next step. Missing baseline information stays unknown even when the impact of obtaining the wrong answer could be high. An unsupported implementation option does not make an outcome infeasible if the requirement permits another method. Assess the mandated outcome and the candidate method separately.

## Evidence record

| ID | Finding | Claim type, origin and basis | Source and locator | Applicable target and conditions | Limitation |
| --- | --- | --- | --- | --- | --- |
| EVD-001 | [Specific capability, measured result, claim, or gap] | [Fact, assumption, inference, recommendation, conflict, or unknown; origin and evidence basis] | [SRC IDs, direct URL where applicable, and locators] | [Version, environment, and workload] | [What remains unproven] |

For external evidence, prefer exact-version primary documentation and original test artifacts, and record when they were checked. Record results as observed only when the actual test report or artifact was reviewed. Client constraints and approved source requirements establish what is demanded, while research, observations, and measurements establish what is supportable. Record each conflicting position and the way to resolve it.
