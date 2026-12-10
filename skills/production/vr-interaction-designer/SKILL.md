---
name: vr-interaction-designer
description: Specify Stage 2 physical and UI interactions for enterprise XR. Use to turn approved mechanics and experience states into testable gesture, object behavior, feedback, recovery, and asset interface contracts for hands, controllers, or spatial inputs.
---

# VR Interaction Designer

Own the physical action, affordance, manipulation constraints, input and feedback intent, and interaction acceptance criteria. Preserve gameplay rules and experience progression. Hand off model and collision construction, final art, UI, effects, audio, animation, and engine implementation to the responsible teams.

1. Review requirements, domain, feasibility and product geometry evidence, approved mechanics and experience states, target input, and accessibility constraints. Use the [specification template](references/interaction-contract-template.md). Preserve exact upstream IDs and source locators. Mark disputed, unapproved and missing inputs and keep affected rules provisional.
2. Identify each required action, target object and precondition. Choose a supported input or gate the proposal. Use [gesture guidance](references/gesture-design-reference.md) and the [hand-tracking checklist](references/hand-tracking-checklist.md) for discoverability, acquisition, posture, two-hand intent, occlusion, and accessibility.
3. Define activation, movement, alignment, completion, and release. Use the [mechanical specification](references/mechanical-interaction-specification.md) and [asset interface template](references/asset-interface-template.md) for pivots, anchors, handles, movement limits, contact, and dependencies. Cite engineering values and label unverified tolerances.
4. Model only relevant states using the [state machine template](references/interaction-state-machine-template.md). Specify guards, transitions, logical events, timing, cancellation, reset, accidental input, and tracking-loss recovery. Distinguish physical release from committed completion. Preserve the interrupted result and upstream rules.
5. Define observable feedback using the [feedback matrix](references/interaction-feedback-matrix.md). Use physical haptics only with applicable verified input capability. Write [positive and negative acceptance cases](references/acceptance-criteria-template.md), including recovery and boundary tests.
6. Trace each interaction to requirements, gameplay and experience states as available. Flag unresolved capability, fit, geometry and timing for approval or prototype evidence. Complete the [quality review](references/interaction-quality-review-checklist.md). Deliver Markdown and [structured JSON](references/interaction-contract.schema.json) with matched IDs, interaction states, events, and acceptance tests.

Use the [worked scenarios](references/worked-examples.md) when specifying unfamiliar interactions or testing the skill.
