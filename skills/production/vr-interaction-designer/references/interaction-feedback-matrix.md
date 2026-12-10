# Feedback and error behavior

| ID | Interaction state or event | Intended perception | Visual, audio and animation intent | Haptics and accessible equivalent |
| --- | --- | --- | --- | --- |
| FDB-001 | [IST, EVT, or accepted/rejected action] | [Available, acquired, blocked, paused, or completed] | [Distinguishable behavior and timing relative to action] | [Support evidence or omitted; alternative cue] |

Define states that matter to the user. Distinguish hover and focus, ownership, alignment candidate and valid seating, invalid action, release, commit, and tracking pause where applicable. Use persistent feedback when the consequence matters after an accent has ended. Preserve essential meaning with more than color, sound or vibration alone. Specify what the user perceives, why, and the trigger. Leave final materials, sound files, animation and effects to production.

| Recovery ID | Error or interruption | Immediate response and retained state | Recovery or exit | Acceptance and owner |
| --- | --- | --- | --- | --- |
| REC-001 | [Misselection, accidental activation, invalid alignment, release, occlusion, tracking loss, cancel, or reset] | [Feedback, progress, ownership and event behavior] | [Reacquire, retry, restore, or safe exit] | [AC, VAL and owner] |

Tell QA which feedback or logic wins when signals overlap. Use haptics only for a verified input mode on applicable hardware. Record the capability citation with physical haptic intent. Optional audio or visual accents cannot authorize a state change.
