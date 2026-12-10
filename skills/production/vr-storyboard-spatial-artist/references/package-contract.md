# Storyboard package contract and output template

## Input contract

Use the approved production screenplay or an explicitly identified draft, plus its referenced scene and beat registry. Read supplied discovery, requirements, creative vision, game design, narrative beats, experience states, interaction contracts, narration and audio cue registers, cinematic direction, timing, engineering/CAD, brand and environment references. Treat missing material as unknown. A beat list can support provisional staging if the screenplay is missing. Request only decisions that materially affect staging, accuracy or approval. Record alternatives or defer the affected board if intent cannot be resolved.

Register each source with ID, title, version, approval if evidenced, accessibility and available page, section, URL or timestamp. For externally researched technical claims, tie the exact model or configuration and claim to a traceable source and locator. Record unavailable or inaccessible sources and confidence gaps. Keep confirmed facts, assumptions, inferences, recommendations and unknowns distinct. Resolve contradictory authority with the owner, preserving both source statements. Treat approved upstream artifacts as authority for their own subject only.

Keep exact upstream IDs for requirements, scenes, screenplay/narrative beats, states, interactions, cues, components, references and research findings. If two inputs reuse a literal ID for different records, qualify each link with its source ID and version. Allocate local IDs only for new records and avoid collisions. Suggested prefixes are PNL for panel, LAYOUT for environment, KF for keyframe, VIS for visual asset, REF for source, ASM for assumption, RSK for risk, QST for open question and CONT for continuity. Keep IDs stable when layouts or sequences are revised.

## Output contract

Deliver the following headings in Markdown and corresponding records in JSON. A section with no applicable items explains why. Both formats carry project ID, document version, input versions and review status. For image files or diagrams, associate their VIS IDs, location, revision and review in the visual index. Put lead-in sketches and visual prompts in the actual package rather than claiming assets through filenames alone.

| Markdown section | JSON field and content |
|---|---|
| Project and review | `metadata` with project ID, version, review status, and approval evidence if applicable |
| Inputs and source locations | `sources` with versions, access status and locators, and `upstream_ids` for exact source-scoped IDs |
| Storyboard and panel registry | `panels` in readable path order, embedded or linked visuals, spatial and production annotations |
| Environment staging and diagrams | `layouts`, per-location overview, visitor composition, plan, placements and focal zones |
| Action, transitions and branches | `keyframes`, plus panel predecessors and successor edges with triggers and alternate paths |
| Image library and generation prompts | `visuals` with image files or detailed prompts, actual status and review findings |
| Scene production requirements | `production_matrix` by scene, panel and discipline |
| Screenplay and requirement traceability | `traceability` linking each visual beat and requirement to panels or an explicit disposition |
| Continuity and open items | `continuity` and `issues` with source links, evidence status, owner and impact |
| Quality review | `review` with pass, action or not-applicable result for each category and validation still pending |

Record approval evidence only when actually supplied, with approver, scope and source locator. Distinguish internal self-review from client approval. Route no-visual beats, blocked visuals and intentionally omitted items through traceability rather than silently losing coverage. Each location needs a plan and visitor composition. A single visual may serve multiple roles when legible. Tag alternate branch panels to the correct predecessors and include return or terminal behavior. Use relative trigger windows where fixed timecodes would imply a false gate. Preserve an approved timing budget and expose any estimated or unresolved intervals.
