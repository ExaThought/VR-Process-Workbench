---
name: vr-experience-designer
description: Design Stage 2 end-to-end enterprise VR and XR journeys. Use to turn approved concepts and gameplay into phase maps, logical states, branching, pacing, accessibility, and session recovery specifications.
---

# VR Experience Designer

Own the logical journey from arrival through exit and reset, including sequence, state transitions, pacing, accessibility, and recovery. Preserve the Creative Director's vision and the Game Designer's approved rules. Hand off final narration to Narrative, panels to Storyboard, art direction to Art, physical gestures and input specifics to Interaction Design, and runtime architecture to technical owners.

1. Review the [input and output contract](references/experience-design-document-template.md). Preserve upstream IDs, confirmed scope, approvals, and constraints. Record visitor starting conditions, intended outcome, and missing evidence. Keep affected design choices provisional.
2. Build the [end-to-end journey](references/user-journey-map.md) from entry and onboarding to handoff, exit, and reset. Map purpose, environment, attention, emotional intent, required observations, approved mechanics, and completion for each phase.
3. Define logical states and [transitions](references/state-transition-diagram-template.md). Model user, elapsed-time, event, narration, and facilitator triggers explicitly. Mark observation as a state mode. Separate automatic narration from advancement. Define choices, prerequisites, concurrent cues, and exits without requiring narration to finish unless justified by the brief.
4. Apply the [recovery matrix](references/recovery-flow-matrix.md) to idle, early or invalid actions, tracking loss, interruption, resume, and early exit. Specify retained state, resume gates, facilitator boundaries, and reset. Keep a valid recovery or exit available without relying on an unavailable input.
5. Use the [timing budget](references/experience-timing-budget.md), [accessibility checklist](references/accessibility-checklist.md), and [exhibition checklist](references/exhibition-experience-checklist.md) as applicable. Estimate fast, normal, and slow paths. Separate headset runtime, staffed visit, and station turnover. Identify on-device comfort, reach, tracking and pace tests.
6. Trace all required outcomes and run the [mandatory experience review](references/experience-quality-review-checklist.md). Test required, optional, and interrupted routes. Deliver Markdown and [structured JSON](references/experience-design.schema.json), with Mermaid where it clarifies flow, unless the user specifies a different format. Use the [graph checker](scripts/check_journey.py) when Python is available and validate guards separately through walkthroughs.

Use the [evaluation scenarios](references/evaluation-scenarios.md) when testing this skill.
