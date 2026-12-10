# Multitrack cue timeline template

| Cue ID | Sequence ID | Track / target | Entry anchor | Offset and extent | End condition | Relationship | Ownership and interruption | Result and evidence |
|---|---|---|---|---|---|---|---|---|
| CUE-010 | CIN-003 | Product / release cover | Approved EVT-8 | +0 s; duration TBD | Product settles | Parallel with lighting accent; next cue after settle | This sequence owns change; reset per REC-004 | Cover finishes in verified raised pose |
| CUE-011 | CIN-003 | Lighting / focal contrast | Approved EVT-8 | +0 s; fade duration TBD | Accent held until REC-004 or completion | Parallel with release cover; no effect on completion | Canceled on state exit unless explicitly transferred | Attention cue frames the verified component |

Use relevant tracks from experience event, interaction, narration, character, product, mechanical, environment, VFX, lighting, material, UI, SFX, ambience, music, transition, completion and recovery. Keep separable cues on separate rows even when they start together.

## Cue scheduling

- Choose an anchor for each start: sequence entry, exact upstream event, upstream narration milestone, local cue start/end, elapsed sequence time for bounded automatic content, or an explicit unresolved trigger. Link external anchors by source and ID. A narration anchor identifies the relevant semantic or recorded milestone and labels its timing basis. Retain supplied approved dialogue without rewriting it.
- Record offset and extent in seconds or use null when unknown or event-terminated. Cue completion and sequence completion may be different. Give the stop event, continuation/fade rule and end state. Document whether the cue runs automatically, waits for an approved interaction, or responds dynamically without gating progress.
- Use a negative offset only when the anchor can be determined before execution, such as a fixed authored clip milestone. An unpredictable user event cannot trigger a cue retroactively. Anchor anticipation to an earlier observable condition, such as entering the state or an approved approach event.
- Express overlap by shared anchors and parallel cue IDs. Express sequencing through cue start/end dependencies. Show hold, event-wait and alternate paths in diagrams. A duration estimate or narration line length cannot stand in for an approved event. Striped or open timing bars can represent uncertain user waits.
- Flag cycles, multiple authoritative commit anchors, and cues that could outlive their ownership. A finite repeat or loop with a stop condition is distinct from a dependency cycle. Mark a single authoritative completion condition; define how repeated or stale events are ignored, applied once or reevaluated according to upstream rules.
- For concurrent loss/exit/commit, use approved precedence. Where absent, preserve the last confirmed product state, present a proposed recovery policy and flag it for review. Avoid replaying already committed movement or stale hints during recovery. Any cross-sequence tail needs an explicit receiving owner and end rule.

## Event-relative timeline view

For an interactive signature moment, align tracks by milestones. A variable-length wait occupies a labeled column without implying its duration. Keep these milestones synchronized with the cue sheet.

| Track | Entry | Variable wait | EVT-8 commit | Settle | Exit or recovery |
|---|---|---|---|---|---|
| Experience | Prompt available | Input stays enabled | Commit once | Confirm stable pose | Transfer or reset |
| Product | Closed | Hold | CUE-010 moves cover | Hold verified pose | Preserve confirmed state |
| Lighting | Base state | Focal cue remains readable | CUE-011 begins with CUE-010 | Contrast holds | Fade through owning transition |
