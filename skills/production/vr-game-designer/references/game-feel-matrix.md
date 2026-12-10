# Game feel and feedback intent

Describe what the visitor must notice and how quickly it should be understandable in context. Feedback communicates actionable state, reveals meaning, or marks progression. Use observable cues instead of prescribing the final effect.

| Event | Intended meaning | Visual or animation intent | Audio intent | Haptics and access |
| --- | --- | --- | --- | --- |
| Discovery or approach | Available, relevant, and reachable | Point attention with contrast, relationship, or motion | Optional directional or spoken cue if suitable | Preserve a legible non-audio cue. |
| Select, grab or manipulate | Target acquired and state changed | Clear state difference or object response | Optional distinctive acknowledgement | Haptics only on verified input hardware. |
| Alignment | Position or relation is approaching a usable state | Readable alignment feedback | Optional cue if it aids the task | Ensure the cue supports the objective and does not assist an assessment improperly. |
| Completion or progression | Outcome is registered and what comes next | Persistent confirmation of the resulting state | Optional distinct resolution cue | Never rely on sound, color or vibration alone for essential meaning. |
| Invalid action or loss | Why progress pauses, which state is retained and what is available | Clear distinction between input error and system trouble | Optional contextual support where allowed | Assessment may log now and reveal later. |
| Reward | Meaningfully acknowledge an outcome | Reveal insight, consequence or status | Optional supporting accent | Skip when it distracts or undermines assessment. |

Register only events that matter using `FDB` IDs. Record the trigger, intended meaning, visual, animation and audio intent, haptic disposition, timing intent, and accessibility equivalent. Keep latency hypotheses separate from measured requirements. Confirm the device, input mode and applicable support evidence before specifying physical haptics. Use no haptic specification when capability is unavailable or unverified.
