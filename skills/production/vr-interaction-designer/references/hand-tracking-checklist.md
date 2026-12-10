# Hand-tracking design checklist

- Keep required actions within the approved hand-tracking-only scope. Preserve an independently accessible stop or staff-assisted path where authorized. Check that staff-assisted behavior is feasible on the target.
- Separate gesture intent from verified runtime recognition. Validate the targeted device, build, hand input mode, available feedback, and user- or staff-facing controls. Generic hand support is insufficient evidence for a particular gesture or simultaneous two-hand behavior.
- Prefer simple, short gestures and relaxed posture. Test reach, left- and right-hand use, real lighting, occlusion by props or the other hand, tracking boundaries, and likely seated or standing conditions.
- Prevent accidental activation when focus changes or hands enter or leave tracking while already posed. Name readiness, confirmation, and release separately. Do not assume reacquisition replays a command or restores ownership.
- Make visual state clear and include audio confirmation where appropriate. Preserve alternate non-audio and non-color cues. Hand tracking alone establishes no physical vibration.
- Define whether valid progress is retained, suspended or restored after brief loss. Test recovery with representative users on the physical headset before marking the behavior validated.
