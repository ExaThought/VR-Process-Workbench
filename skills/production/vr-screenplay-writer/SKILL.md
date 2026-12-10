---
name: vr-screenplay-writer
description: Write Stage 3 enterprise VR and XR production screenplays from approved narrative, experience states and interaction contracts. Use for final dialogue, voice-over, subtitles, scene beats, event-driven playback, recovery scripts, timing and production cue sheets.
---

# VR Screenplay Writer

Write final script wording and production cue intent for voice, storyboard, cinematic, animation, VFX, sound, development, and QA. Preserve approved gameplay, interactions, state flow, narrative intent and technical claims. Log changes for their owners. Leave final artwork, recordings, effects, and application implementation to production.

1. Review discovery, approved narrative, character profiles, state and interaction registries, verified engineering and product evidence, brand voice, languages and timing limits. Use the [screenplay template](references/interactive-screenplay-template.md). Preserve upstream IDs, versions and locators. Flag absent approval, unavailable evidence and unresolved triggers.
2. Establish each scene's environment, initial state, visitor position and facing, visible and interactive subjects, cast, entry and completion. Write one row per production beat. Distinguish what the visitor sees, hears, does or observes, and what moves the experience onward.
3. Write concise, speakable dialogue and technical instructions for ready, visible targets using [the voice-over template](references/voice-over-template.md). Specify automatic, interaction, observation, idle and recovery playback separately. Use the [branching dialogue template](references/branching-dialogue-template.md) to define event precedence, interruptions, timers, silence, retries, and return paths. Preserve approved gates. Play optional guidance alongside allowed actions and suppress stale directions.
4. Build the [production cue sheet](references/production-cue-sheet.md) and [scene breakdown](references/scene-production-breakdown.md). Derive [subtitles](references/subtitle-template.md) and the [localization sheet](references/localization-checklist.md) from stable line IDs. Estimate speech and fast, normal and slow routes using the [timing framework](references/script-timing-framework.md).
5. Run the mandatory [continuity review](references/screenplay-continuity-checklist.md). Trace required states, actions, claims and outcomes. Deliver Markdown and matching JSON using the [screenplay schema](references/screenplay.schema.json), which includes the scene, beat and narration cue definitions. Use the [evaluation scenarios](references/evaluation-scenarios.md) when testing.
