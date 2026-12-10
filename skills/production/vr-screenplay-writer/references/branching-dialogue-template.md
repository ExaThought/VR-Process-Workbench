# Branching, idle and recovery scripting

| BRN ID | From and destination | Trigger and guard | VO and cue policy | Outcome |
| --- | --- | --- | --- | --- |
| BRN-001 | [Beat, approved state, or terminal] | [Existing event or approved condition] | [Cancel stale cues, retain required facts, replay if eligible] | [Take, skip, resume, handoff or incomplete] |

| RCV ID | Trigger and guard | Timer start, pause, reset and cancel | Line or silence | Resume and priority |
| --- | --- | --- | --- | --- |
| RCV-001 | [Idle stage, invalid action, tracking loss, retry, facilitator help, or success] | [Approved elapsed time and time origin; open if unavailable] | [VO reference or explicit no line] | [Eligible continuation and competing cue disposition] |

Specify initial instruction, first hint, secondary context, incorrect action, lost tracking, retry, completion and facilitator wording as applicable. Cite the approved idle policy. Do not set an arbitrary timeout. Define whether later cues use time since readiness or time since prior cues. During interruption suspend or clear timers per policy and recheck eligibility before scheduling any replay. When an action and optional cue compete, accepted action takes priority over stale help unless approved policy says otherwise. Keep essential information present on allowed skips. Never reveal an assessment answer through hints, subtitles, environmental feedback or replay.
