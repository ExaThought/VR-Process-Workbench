# Gesture and input mapping

Choose the least demanding supported action that communicates intent. Review target size, posture, reach, visual clutter, line of sight, attention, competing affordances and accidental activation. Use similar mappings for similar actions. Define how focus is acquired, lost and changed, and how an action confirms or cancels focus.

| Input ID | Device, runtime and modality | Action and target | Confirmation and cancellation | Support evidence and alternative |
| --- | --- | --- | --- | --- |
| INP-001 | [Hands, controller, gaze, or other; exact context] | [Touch, hover, pinch, ray or near-field selection, grab, drag or manipulation] | [Distinct confirmation; stale, repeated or accidental input] | [Verified, proposed or unavailable, with source/POC] |

For spatial UI, separate hover or pointing feedback from selection. For gaze, distinguish looking from confirmation. For grabbing and manipulation, define ownership, start pose, continued eligibility, release and interruption. For two hands, identify each hand's role, acquisition order if required, role switching, simultaneous input ambiguity and stop behavior if either hand is lost. Preserve approved fallback boundaries. Use no specific SDK name or recognition capability unless sourced.
