# Stage 2 game design document

## Input and output contract

Accept the available discovery package, requirements, approved concept and creative pillars, scope, domain facts or SOP, feasibility gates, benchmarks, audience, hardware, input mode and time envelope. Inventory partial or missing inputs. Ask for a targeted clarification when it would change requirements, scoring, safety, or feasibility. A draft concept or rule remains provisional. The design can proceed to review with explicit limits.

Deliver a player-facing game design document in Markdown and structured JSON unless the user specifies a format. Use the same IDs, rules, and approval statuses in both. State project ID, design revision and date, review and client approval status, and concept baseline status. Include approval only when evidence names the approver, scope and applicable version. Record source title, version, locator and review coverage. In Markdown use Unknown for missing data. In JSON use null where allowed and an empty register where no items apply.

## Scope, player experience, and pillars

Describe the business or learning objective, target audience and hardware, operating context, engagement mode, intended challenge, why this activity serves the concept, and the player's first useful success. Define a small set of gameplay pillars with observable criteria, each linked to an objective.

## Core and supporting loops

Use the [loop framework](core-gameplay-loop-framework.md). Include the primary loop or observation sequence and any justified support loops. Use the [mechanic template](gameplay-mechanic-specification.md) for the registry and any interaction challenges. For observation-only work, use an empty mechanic registry if no player input serves the outcome. Preserve the designed observation sequence and its verification.

## Progression, onboarding, rewards and recovery

| ID | Progression or onboarding rule | Entry and completion | Help, failure, retry or reset | Affected activity |
| --- | --- | --- | --- | --- |
| PRG-001 | [Purpose and change in challenge] | [Evidence or game event] | [When help appears and when it stops] | [MEC or LOOP IDs] |

Record a reward policy and rationale. Include informational feedback or no reward where appropriate. Distinguish ordinary assistance, incorrect actions, tracking loss, retries, and facilitator reset. Identify which detail belongs to Interaction or Experience Design. For assessed work, capture approved scoring dimensions, evidence requirements, invalid events, and attempt handling using the [training and assessment guide](training-versus-assessment-design-guide.md).

## Feedback, timing, outcomes and validation

Use the [game feel matrix](game-feel-matrix.md) and [timing budget](gameplay-timing-budget.md). Document reviewer-observable acceptance criteria and the outcome each mechanic or observation phase supports. Capture technical dependencies and POC closures.

| Upstream requirement or objective | Gameplay record | Design response | Coverage and verification |
| --- | --- | --- | --- |
| SRC-001 / FR-07, section 3 | MEC-001, AC-001 | [Player-facing rule and intended outcome] | [Addressed in design, conditional, conflicting, open; verification] |

Use source-qualified upstream IDs without renaming the original, for example `SRC-001 / FR-07` and `{"source_id":"SRC-001","upstream_id":"FR-07"}`. The source ID and exact upstream ID together identify the record, including when documents reuse an ID. Use stable local prefixes `PIL`, `LOOP`, `MEC`, `PRG`, `FDB`, `TIM`, `PAT`, `OUT`, `AC`, and `VAL`. Keep local IDs distinct across revisions. Link mechanics to at least one objective or requirement. Record unmet upstream items, assumptions, exclusions, and decisions requiring review.
