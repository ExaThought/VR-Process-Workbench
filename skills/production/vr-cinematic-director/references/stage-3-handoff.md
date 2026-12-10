# Stage 3 handoff, identifiers and evidence

## Inputs by owner

Accept relevant Markdown or JSON outputs, with source/version and available locators. Consume partial handoffs without rewriting them or invoking another skill.

| Stage and producer | Use in cinematic direction |
|---|---|
| 1 · `vr-business-analyst` | Requirement baselines, scope, constraints, acceptance, approved decisions |
| 1 · `industrial-domain-researcher` | Component IDs, verified geometry/motion, evidence and unknowns |
| 1 · `vr-technical-researcher` | Versioned findings, constraints, sources and validation gaps |
| 1 · `vr-market-experience-researcher` | Reference IDs and observed experience patterns with applicability |
| 1 · `vr-feasibility-analyst` | Go conditions, device constraints, risks and prototype decisions |
| 2 · `vr-creative-director` | Concept IDs, selected concept, pillars and creative decisions |
| 2 · `vr-game-designer` | Mechanics, modes, state outcomes and approved recovery |
| 2 · `vr-experience-designer` | Approved experience flow version, state transitions, timing, idle and recovery |
| 2 · `vr-interaction-designer` | Interaction, event and gesture contracts, commit and interruption semantics |
| 3 · Narrative, screenplay and storyboard | NAR/CHAR, SCN/BEAT/VO, PNL/LAYOUT, production cue IDs, source-specific links and visual status |

Preserve literal IDs, labels, evidence and authored decisions. Normalize foreign link fields such as `upstream_id` to `id` only in the cinematic output, keeping the literal value and linking to its artifact. Two artifact versions can retain the same literal ID. Qualify each reference by its registered source; allocate a distinct **local source ID** per artifact version when upstream source labels recur. Follow the owning artifact for an entity when it is repeated by downstream references. Record collisions or equivalences with their sources. Treat legacy identifiers as valid, including older beat and cue prefixes. Reuse an equivalent screenplay CUE or earlier production requirement and link to its original record. Add a new cinematic CUE when the track or intended action is a separate production event. A narration cue and its associated SFX cue remain separate. Retain IDs across document revisions and locales, with timing variants under the same cue identity.

| Newly authored artifact | ID convention |
|---|---|
| Narrative beat / character | NAR-001 / CHAR-001 |
| Scene / screenplay production beat / voice-over | SCN-001 / BEAT-001 / VO-001 |
| Storyboard panel / layout | PNL-001 / LAYOUT-001 |
| Cinematic sequence / cinematic production cue | CIN-001 / CUE-001 |
| Proposed production requirement / discipline direction | PPR-001 / DIR-001 |
| Transition / recovery / signature moment | TRN-001 / REC-001 / SIG-001 |
| Decision / acceptance / issue or assumption / risk | DEC-001 / ACC-001 / QST-001 or ASM-001 / RSK-001 |

Use the first four categories as handoff conventions. Author only artifacts within cinematic ownership. During revision, keep any previously issued production IDs, including PROD IDs, even when new proposals use PPR.

## Synchronization and decisions

Pin the approved Stage 2 flow source/version in `flow_alignment` with its approval evidence and status. Check narrative → screenplay → experience state and storyboard → screenplay for corresponding branches. Record each chain with its source-scoped fallbacks or missing links. For each cinematic cue, record its approved event or trace its transitive event anchor through linked cues. Observation or automatic content can use approved state entry, cue milestones or authored elapsed time when appropriate. Preserve observation completion as authored. Compare narration availability, idle, recovery, early input, transitions, cue starts/stops, timing budgets and scene progression. If timing or triggers disagree, keep both references and the affected IDs in an issue. Mark the row conflict or provisional and request a named decision. Do not promote another flow or add a new gate. Missing baseline evidence remains unresolved.

Use explicit decision rows with disposition, affected IDs, recommendation or confirmed choice, supporting references and owner. Keep any upstream decision ID if it exists. Include approver, scope and traceable evidence only for an evidenced approved decision. A proposed production requirement can coexist with an approved upstream scope decision. Separate timing estimates from approved thresholds, and editorial review from prototype, device or client approval.

## Visual evidence

Record visual status and permitted use per source. For generated imagery label AI approximations, document provenance and establish what the art may illustrate. Use genuine engineering sources for product geometry or motion assertions. Reference verified engineering evidence separately from inspiration, AI images and unverified materials. Compare product identity, environment, character/mascot and brand across cuts and interruptions. Evaluate storyboards as pre-production intent and reserve runtime quality, performance and fidelity claims for actual evidence on the target build.
