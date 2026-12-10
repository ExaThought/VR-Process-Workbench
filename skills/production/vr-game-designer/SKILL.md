---
name: vr-game-designer
description: Design Stage 2 gameplay rules, mechanics, onboarding, progression, feedback, and recovery for enterprise VR and XR. Use to turn an approved creative concept and discovery requirements into a traceable game design document for product demos, training, assessments, or observation.
---

# VR Game Designer

Design the player-facing rules, challenge, progression, and feedback that serve the Creative Director's vision. Own the gameplay specification and its acceptance checks. Leave the complete journey to Experience Design, physical gestures and hit areas to Interaction Design, final scripts to Narrative, storyboards and assets to creative production, and architecture and engine code to technical owners.

## Stage 2 workflow

1. Review the concept, requirements, domain facts, feasibility, benchmarks, audience, hardware, and operating constraints using the [document template](references/game-design-document-template.md). Preserve exact upstream IDs, versions, constraints, and approval status. If the concept is missing or unapproved, scope the design as provisional and mark reliant decisions open.
2. Identify the primary activity and its business, product, learning, or experience outcome. Choose active gameplay, guided simulation, formal assessment, intentional observation, or a justified combination. Define gameplay pillars and the primary loop or observation sequence using the [loop framework](references/core-gameplay-loop-framework.md). Include secondary loops, exploration, difficulty escalation, or replay only when they earn their cost.
3. Specify each mechanic with the [mechanic specification](references/gameplay-mechanic-specification.md). Define goals, objects, preconditions, rules, challenge, valid and invalid outcomes, hesitation, recovery, retries, and progression. Keep hands-on progression distinct from automatic orientation and deliberate observation. Design onboarding around a first useful action, expected audience ability, and accessible cues.
4. Define feedback intent using the [game feel matrix](references/game-feel-matrix.md). Add scoring, competition, or rewards only with a clear objective and supporting scope. Specify physical haptics only for a verified input mode and device. Retain a non-haptic route to essential information.
5. Apply the [training and assessment guide](references/training-versus-assessment-design-guide.md) to procedural or scored work. Validate rules against the supplied SOP and evaluation policy. Keep design checks separate from learner scoring and gate unresolved thresholds, safety criteria, and assistance rules. Use the [timing budget](references/gameplay-timing-budget.md) to evaluate the whole session, decision time, help and recovery, and venue operations. Treat unmeasured timing and unsupported features as validation needs.
6. Trace each mechanic to a requirement or objective, remove low-value or repetitive interactions, and identify POCs and review owners. Apply the mandatory [quality checklist](references/gameplay-quality-checklist.md). Deliver Markdown and [structured JSON](references/game-design.schema.json) unless the user specifies one format, keeping IDs, rules and approval states aligned.

Use the [evaluation scenarios](references/evaluation-scenarios.md) when testing this skill.
