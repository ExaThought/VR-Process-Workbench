# Cinematic direction package template

## Input contract

Use the [handoff and identifier guide](stage-3-handoff.md) for supported artifacts, exact ID preservation, baseline selection, decision provenance and visual evidence. Register source document, version and access. Link evidence to available page, section, URL or timestamp. Use exact product variant and target configuration for technical claims. Mark confirmed facts, assumptions, inferences, recommendations and unknowns. Flag timing estimates and dependent decisions. Keep provisional direction identifiable when required artifacts or approvals are missing.

## Output contract

Use these Markdown sections and matching JSON fields. In Markdown, show sequence and cue IDs visibly and render one row per actionable cue. Mark inapplicable disciplines with rationale in the sequence or review. Use empty JSON lists for absent collections and specify the reason in the relevant notes or review. Label early drafts, source gaps and withheld production scope.

| Markdown section | JSON field |
|---|---|
| Project ID, version, input versions, status and approval | `metadata`, `sources`, `upstream_ids` |
| Experience baseline and Stage 3 linkage | `flow_alignment` |
| Proposed, approved and contested decisions | `decisions` |
| Visual references and evidence limitations | `visual_references` |
| Cinematic sequence registry | `sequences` |
| Multitrack cue sheet and optional timing diagram | `cues` |
| Animation, character, mechanical, environment, VFX, lighting, material, audio, music, UI and haptic directions | `directions` |
| Signature moments | `signature_moments` |
| Transition, interactive recovery and spectator staging | `transitions`, `recoveries`, `sequences[].spectator` |
| Scene-level handoff | `production` |
| Feasibility, assumptions, risks and unresolved questions | `risks`, `issues` |
| Cinematic acceptance and coverage | `acceptance`, `traceability` |
| Comfort and continuity report | `review` |

### Sequence record

Record CIN ID, title and explicit links to scenes, screenplay beats, states, interaction/events, requirements and supporting storyboard/other references. Describe the purpose, emotional effect, starting environmental state, visitor position and facing, primary focal subject, entry trigger, ordered progression, interaction availability, dependencies, final environmental state, completion trigger and next sequence/state or terminal outcome. Reference cues, discipline directions, recovery, transitions and acceptance IDs. Capture estimated fast/normal/slow or event-bounded duration where appropriate, with source, units and uncertain assumptions. Identify the final visitor anchor, product state, relevant cue tails and UI. Record spectator direction only if applicable, with independent framing and continuity.

### Production and acceptance

Make one production row per actionable deliverable by scene, with sequence, cue and direction IDs, responsible discipline, visible/audible result, dependency and linked upstream requirements. Reuse an equivalent existing requirement ID. Reference a shared deliverable from each affected scene handoff without duplicating its canonical row. Assign PPR IDs to genuinely new production requirements, mark them proposed and cite any applicable decision. Cover environment/product/mechanical/character animation, VFX, materials, lighting, SFX, ambience, music, narration, UI and portal effects where relevant. Include asset/legal/device feasibility only to the level backed by evidence. Log risks with impact, owner, mitigation and validation method. Acceptance rows state observable conditions, event order or synchronization tolerances when evidenced, validation method and required environment. Trace each upstream beat or requirement to represented sequences/cues or an explicit omitted, blocked or inapplicable disposition.
