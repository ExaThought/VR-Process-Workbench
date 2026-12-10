# Storyboard panels, keyframes and production annotations

## Panel template

| Fields | Record |
|---|---|
| Identity and traceability | Panel ID, title, scene ID, screenplay beat ID, narrative beat ID, state ID, requirement IDs, relevant interaction IDs and supporting source locators. Mark absent upstream records explicitly. |
| Time and place | Estimated start and end, event anchor or branch window, environment and LAYOUT ID, visitor position, facing and eye-height assumption |
| View and hierarchy | Intended gaze target, entry cue from expected facing, foreground/midground/background, primary product, interactables, characters or mascot, world UI, optional spectator view |
| User | Action or observation, hand/controller visibility and pose only as needed, visual affordance, progress and recovery feedback |
| Production intent | Object motion, animation, light direction and change, material appearance, VFX, UI behavior, narration cue and audio cue |
| Flow | Scene entry and completion conditions, predecessor panel IDs, what changes from each valid predecessor, successor IDs and progression triggers, return or terminal behavior |
| Handoff | Visual artifact IDs, references, spatial comfort considerations, production notes and validation needs |

Mark intentional stillness or unchanged behavior explicitly. Format distances and angles in the declared layout convention. Facing describes a starting orientation and target staging. Gaze describes the intended attention and stays advisory unless an approved interaction contract defines a gaze event. Cover off-axis visibility and reacquisition for critical cues. Include idle or recovery visuals when upstream behavior needs them.

Set the edge's `trigger_event` to the exact source-scoped event when one exists. If several panels depict a single transition, use the same event reference and describe each panel as a visual phase of that transition. Leave the event link absent for transitions with no identified upstream event and record any unresolved dependency.

## Action keyframe template

Record KF ID, panel ID, sequence order, event or relative time, observed object/component, start or end transform relative to the layout, contact or alignment, visitor anchor and hand/controller visibility, visible state changes and source for motion. Add intermediate frames at changes in direction, occlusion, contact, release, or visibility. Maintain left/right registration and a recognizable reference point. Stage a path or visualization effect only where its engineering basis is verified or its abstraction is labeled. Preserve interaction rules for acquisition, commitment and failure. Use disabled states and placeholders where geometry or the intended action is unverified.

## Production annotation template

For each predecessor-to-panel change record what appears, moves, disappears, becomes interactive, changes material or colour, starts or stops VFX, or changes lighting or UI. Include narration or audio cue IDs, the event responsible and resulting state. Scene production matrix rows identify scene ID, panel IDs, discipline (environment, product/prop, character, animation, VFX, sound or UI), requested visible or audible result, dependency and verification owner. Give specific visual direction such as “show the installed latch flush with the housing after the approved lock event.” Defer final asset sizes, rendering settings, shaders, animation implementation and engine code.
