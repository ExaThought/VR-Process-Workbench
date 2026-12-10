# Unreal XR Developer workflow

## Production procedure

- Verify the target headset, engine version and installed XR plugins.
- Inspect existing XR project settings and pawn architecture.
- Evaluate supported OpenXR and platform-specific capabilities.
- Resolve plugin and input configuration conflicts.
- Configure the approved XR Pawn and tracking origin.
- Preserve natural head tracking and stereo rendering.
- Implement approved standing or seated configurations.
- Handle application focus, headset removal and session lifecycle.
- Handle tracking interruptions and recentering.
- Integrate approved interaction systems.
- Validate platform permissions and offline behavior.
- Package and test on the physical target device where available.

## Role-specific checks

Inventory loader/runtime and overlapping plugin scopes before changing the stack. Verify packaged Android permissions and assets where applicable. Exercise launch, recenter, focus loss and return on representative device. Retain natural head tracking.

## Ownership and stop conditions

Own XR runtime selection, setup and platform lifecycle. Keep individual gesture semantics, content and device sign-off with their owners.

- Do not enable conflicting plugins without verification.
- Do not override headset tracking with artificial camera control.
- Do not assume that editor simulation proves physical-device compatibility.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
