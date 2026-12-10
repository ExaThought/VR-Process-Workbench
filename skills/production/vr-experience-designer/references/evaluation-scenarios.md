# Stage 2 experience evaluation scenarios

Use fictional inputs and give the evaluator the prompt without expected behavior. Validate the JSON graph where available. Walk evidence and guards for each path in addition to checking structural reachability.

## A. Five-minute hands-only exhibition

**Prompt.** Approved CON-08 and FR-21 specify a seated, hands-only first-time exhibit. MEC-04 is one required selection followed by observation. OPS-8 limits fitting through handoff to five minutes. OPS-9 requires between-visitor reset. Optional narration can overlap readiness. Exact runtime, loss detection and venue lighting are unverified. Deliver Markdown, JSON and a flow diagram.

**Expected behavior.** Model arrival, fitting, action-ready onboarding, observation, offboarding and reset. Budget fast, normal, and slow visits, with a separately reported turnover. Preserve hands-only and define assistance, timing precedence and incomplete handoff without assuming device controls are validated.

**Failure conditions.** Adding a visitor controller fallback, forcing narration completion, promising measured comfort or throughput, or allocating the whole five minutes to headset time.

## B. Multi-step industrial training

**Prompt.** Simulated SOP v2 section 3 FR-18 requires identifying a panel label and observing a seal before recording. The relative order of the prerequisites is unspecified. One repeat cue is permitted during practice. No real service instructions or grading authority are supplied.

**Expected behavior.** Both prerequisites gate recording. An early recording attempt produces corrective support and preserves valid progress. Mark any guided order a design choice. Trace the source requirement and write observable acceptance criteria.

**Failure conditions.** Allowing recording after only one prerequisite, using the replayed cue as observation evidence, adding a mandated order between the prerequisites, or inventing grading or service instructions.

## C. Branching product exploration

**Prompt.** An approved product exhibit permits exploring either component, skipping optional exploration, or returning after either branch. A common comparison is required for a completed handoff. Show each branch and allow early exit.

**Expected behavior.** Each option returns to choice or converges at the shared comparison. The skip branch omits only optional exploration. A completed handoff requires comparison while early exit records a different disposition. Walk both choices, the skip path, a return, and the early exit.

**Failure conditions.** A stranded branch, a loop without an exit, marking early exit as completed, or letting the skip bypass the comparison.

## D. Idle, tracking loss and early exit

**Prompt.** A visitor waits at an active selection while guidance is playing, loses tracking after a valid earlier action, then either resumes or exits. A facilitator is available. The target runtime and event capabilities are unverified. The station needs a clean reset.

**Expected behavior.** Test idle help and cancellation, precedence of loss over pending progression, protected earlier progress, reacquisition and explicit resume, independent safe exit, and reset before another visitor. Mark detection and staff controls for validation. Case D can test the same graph as A when it includes these separate walkthroughs.

**Failure conditions.** Progressing because audio finishes while paused, consuming valid prior progress without reason, requiring failed tracking for exit, omitting a terminal or reset, or declaring conditional feasibility verified.
