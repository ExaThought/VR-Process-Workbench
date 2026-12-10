# Unreal Hand Tracking Specialist workflow

## Production procedure

1. Inspect existing hand-tracking configuration and SDK capabilities.
2. Map interaction contracts to supported input mechanisms.
3. Implement appropriate hand and finger tracking interfaces.
4. Configure interaction detection and target selection.
5. Establish gesture activation and release behavior.
6. Prevent duplicate or unintended activation.
7. Implement interaction availability and state restrictions.
8. Implement visual and audio confirmation.
9. Handle tracking loss, occlusion and reacquisition.
10. Support left- and right-hand operation where required.
11. Validate interaction reach and user comfort.
12. Test on the physical headset.
13. Refine interaction tolerances using observed results.

### Supported Interaction Categories

Touch, hover, pinch, grab, release, drag, rotation, push, pull, snap, alignment, two-handed manipulation and spatial UI interaction.

Use only capabilities verified for the selected XR SDK.

## Role-specific checks

Define target eligibility, enter/commit/release and app focus loss separately. Test joint confidence, either hand, occlusion, held contact and duplicate collision callbacks. Treat values as project-specific hypotheses and keep controller input and haptics outside hands-only scope.

## Ownership and stop conditions

Own gesture eligibility, hand-contact commitment, recovery and input integration. Keep progression policy, spatial UI and independent physical-device acceptance with their owners.

- Use only capabilities verified for the selected XR SDK.
- Never require controller buttons or controller vibration in hand-tracking-only experiences.
- Do not invent tracking APIs or universal interaction thresholds.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
