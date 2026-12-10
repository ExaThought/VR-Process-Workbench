# Stage 3 narrative design document

## Input and output contract

Accept discovery, requirements, domain and component records, verified claims, feasibility, creative vision and pillars, gameplay and mechanics, experience states and timing, interaction contracts, audience context, and brand guidance. Preserve source title, version, locator, review status, and approved facts and decisions. If inputs are incomplete or contradict each other, keep dependent beats provisional and log who must resolve them.

Deliver a narrative design in Markdown and matching JSON unless explicitly asked for one format. Include project ID, report version and date, review status, baseline status, and client approval. Cite any actual approval with version, scope, authority, and source. Use the [schema](narrative-design.schema.json). Describe intent, required meaning, and input or state dependencies. Leave final copy and exact playback choreography to downstream owners.

## Premise, audience and phases

State the core message, business or learning aim, audience, visitor role and motivation if appropriate, perspective, tone, and narrative mode. Map phases to changes in attention, feeling and understanding. Identify opening, signature moment or climax where appropriate, close, and handoff. Use the [emotional journey framework](emotional-journey-framework.md) and [character profiles](character-profile-template.md). Use an empty character registry when none serves the design.

## Beats, information and environment

Use the [beat template](narrative-beat-template.md). Map what the visitor must know, when it is needed, how it is delivered, its claim IDs, and an accessible equivalent. Record which subject is visible or ready, where attention goes, and what the environment communicates. Separate environmental storytelling intent from final composition and effect design.

| Information | Required before or by | Beat and channel | Evidence and accessible equivalent |
| --- | --- | --- | --- |
| INF-001 | [Decision, state or closing condition] | [NAR ID, observation, character or cue] | [CLM IDs and equivalent delivery] |

## Guidance, continuity, branching and timing

Use the [branching framework](branching-narrative-framework.md) and [continuity checklist](narrative-continuity-checklist.md). Preserve optional route boundaries, knowledge at branch returns, and incomplete exit. Record waiting states, authorized guidance, response and recovery intent, and when silence is required. Budget narrative time, user actions, observation, overlapping guidance and handoff in the approved envelope. Separate headset time from venue operations where relevant.

## Evidence, decisions and acceptance

| Upstream item | Beat or design record | Narrative response | Coverage and verification |
| --- | --- | --- | --- |
| SRC-001 / FR-07, section 3 | NAR-001, INF-001, AC-001 | [Meaning, timing and guard] | [Addressed in design, conditional, conflicting, open or out of scope] |

Use source-qualified upstream refs such as `SRC-001 / FR-07` in Markdown and the `source_id` and exact `upstream_id` pair in JSON. Keep incoming IDs exact even when different inputs reuse an ID. Use local `PHS` phases, `NAR` beats, `CHAR` cast, `INF` information, `BRN` branches, `CLM` claims, `CNT` continuity, `TIM` timing, `AC` acceptance checks, and `DEC` decisions. Keep local IDs stable and distinct from upstream records. Use the [claim checklist](technical-claim-verification-checklist.md) and verify both outputs against the [quality checklist](narrative-quality-review-checklist.md).
