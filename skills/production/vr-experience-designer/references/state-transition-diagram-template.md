# State and transition template

Use local `STATE` and `TRANS` IDs. Give each state a phase and mode. Define its entry and exit, active mechanics, enabled and restricted actions, presentation intent, completion, timeout, tracking-loss behavior, next states, and recovery state. List outgoing transition IDs to find the actual gates. When specified, a recovery state is a direct next state. Terminal states record a disposition such as completed, incomplete, early exit, or ready for next session.

| Transition | From and to | Trigger and press or event intent | Guard and resolution | Transition experience |
| --- | --- | --- | --- | --- |
| TRANS-001 | STATE-001 → STATE-002 | [User, time, event, narration, or facilitator; named trigger] | [Precondition, precedence, preserved progress and completion impact] | [Orientation, user agency, progress cue and continuity] |

Use observation as a state mode. Declare how it ends, such as a facilitator cue, an approved dwell interval, or another event. Time triggers name the start, cancellation and whether they are suspended during pause. Narration triggers name the relevant playback event and distinguish required content from optional audio. Define what happens if an accepted action arrives while audio is playing, or when a timer and recovery event compete. Name a precedence rule when guards overlap. Avoid implied edges from visual ordering.

## Mermaid examples

Use a flowchart for the journey and its decision branches. Use a state diagram for guards, pauses and recovery. These illustrative IDs correspond to entries in a specification. Keep the exact IDs in labels even if Mermaid uses short aliases.

```mermaid
flowchart LR
  orient["STATE-001 Orient"] -->|"TRANS-001 Ready"| choose["STATE-002 Choose"]
  choose -->|"TRANS-002 Choose A"| optionA["STATE-003 Inspect A"]
  choose -->|"TRANS-003 Skip optional"| exitStage["STATE-004 Handoff"]
  optionA -->|"TRANS-004 Complete"| exitStage
```

```mermaid
stateDiagram-v2
  state "STATE-001 Active" as active
  state "STATE-002 Paused" as paused
  state "STATE-003 Safe exit" as safeExit
  [*] --> active
  active --> paused: TRANS-001 Tracking lost
  paused --> active: TRANS-002 Context restored and resume confirmed
  paused --> safeExit: TRANS-003 Assisted exit
  active --> safeExit: TRANS-004 Early exit
  safeExit --> [*]
```

Name what a walkthrough starts with, list transition IDs in order, and state the expected terminal and disposition. Include a normal walkthrough from the entry state, and mark required branches and material recovery transitions `test_required` so each appears in a walkthrough. Explicitly state when a mirrored view omits details for readability. Validate the JSON shape with the schema, then run `python scripts/check_journey.py path/to/design.json`. A graph path does not establish that a guard is satisfiable in the real flow.
