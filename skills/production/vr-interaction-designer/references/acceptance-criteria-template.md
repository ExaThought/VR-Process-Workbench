# Positive and negative acceptance criteria

Each interaction needs at least one positive and one negative check. Include recovery or reset where applicable. Define a testable setup, input sequence, expected state, object response, feedback, and event behavior. Trace the check to a contract and source constraint. Mark unapproved thresholds pending.

| ID / type | Setup and stimulus | Observable outcome | Evidence and validation |
| --- | --- | --- | --- |
| AC-001 positive | [Eligible object, supported input, valid gesture and guard] | [State transition, object behavior, expected event and confirmation] | [Target and artifact] |
| AC-002 negative | [Bad alignment, unavailable target, conflicting or repeated input, early release, or tracking loss] | [No unsupported commit, retained state, error cue and path to recover] | [Target, logs and physical observation] |

Verify one logical commit per accepted completion, or the approved repetition rule. Check interactions across the intended users, handedness, posture and target conditions. Verify proposed tolerances on device and avoid unsupported claims about measured success or learner competency. Record acceptance definition separately from test execution and results.
