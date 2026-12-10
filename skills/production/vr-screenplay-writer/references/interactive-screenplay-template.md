# Interactive production screenplay

## Input and deliverables

Accept available discovery, verified facts, approved creative and narrative intent, characters, experience states and timing, gameplay and interaction contracts, event registry, brand voice, and language scope. Register sources with name, exact version, locator, artifact or URL, and review coverage. Retain upstream IDs as issued. Qualify IDs with the source, for example SRC-001 / EVT-12, and use a source_id and upstream_id pair in JSON. If design evidence is missing, write unaffected beats and mark dependent copy or cue behavior provisional. Flag changes to approved behavior for the owning specialist.

Start with project ID, script version, date, review status, baseline status and client approval evidence where applicable. Carry revision notes with affected IDs. Output Markdown and JSON unless requested otherwise. Keep spoken text and cue identifiers identical across views. Write empty or explicitly inapplicable registers for dialogue, localization, or other elements outside the brief.

## Scene and beat registries

| Scene | Phase, narrative beats and requirements | Entry, completion and timing | Starting environment and environmental state | Visitor position, facing, cast and interactive objects | Required evidence |
| --- | --- | --- | --- | --- | --- |
| SCN-001 | [Source-qualified refs] | [Entry and exit guards, estimated range] | [Location and conditions on entry] | [Spatial landmarks, speaker and available targets] | [Source, precise locator, evidence vs inspiration] |

Use one row per production beat. Keep full cue and voice-over details in the linked registries. A silent or observation-only beat still has a row. Use explicit None where a channel is unused and Pending where it needs a decision.

| Beat / scene | Upstream state / narrative beat | Estimated range and entry | Playback trigger | Spoken text / speaker / delivery | Subtitle | Action or observation / environmental response | Animation / VFX / SFX / music and ambience / UI | INT and EVT refs | Interrupt and cancel | Completion and next beat or state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BEAT-001 / SCN-001 | [Source refs] | [Relative range and basis] | [Trigger or silence] | [Verbatim line and VO ID, or silence] | [SUB ID and reading text] | [Action or observation and reaction] | [CUE IDs or explicit omission] | [Existing IDs] | [Rule and priority] | [Guard and destination or terminal] |

## Handoff registers

Include VO and character dialogue, narration playback, subtitles, production cues, branching dialogue, idle and recovery, timing, languages, scene breakdown, continuity findings, and acceptance. Assign SCN, BEAT, VO, SUB, CUE, BRN, RCV, TIM, CLM, QST and AC IDs locally. Preserve existing INT and EVT IDs. For a missing event, describe its meaning and request confirmation. Avoid publishing a guessed event as a runtime contract.

| Upstream ID and locator | Screenplay IDs | Coverage and proof |
| --- | --- | --- |
| SRC-001 / FR-07, section 3 | BEAT-001, VO-001, AC-001 | [Covered, conditional, open or excluded, with rationale] |

Register each product, procedural, or scientific claim with exact statement, applicability, status, and source locator. References that inspire a look do not establish a factual claim. Keep unverified claims out of recording-ready copy. Log unresolved wording, event or timing dependencies, their owners, and release gates. Acceptance checks pair a setup and event sequence with expected lines, subtitle handling, cue behavior, and progression.
