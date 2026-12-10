# VR Device QA Engineer workflow

## Production procedure

1. Identify supported headset models and OS versions.
2. Verify build identity and application version.
3. Validate installation, launch and startup behavior.
4. Validate required permissions.
5. Validate hand tracking and supported input methods.
6. Validate headset orientation and tracking origin.
7. Test tracking loss and recovery.
8. Test headset removal, sleep and application resume.
9. Test boundary and recentering behavior where applicable.
10. Validate offline functionality.
11. Validate audio playback and spatial behavior.
12. Test repeated visitor sessions.
13. Capture relevant device logs and screenshots.
14. Document device-specific defects.

## Role-specific checks

Track installed build/hash, runtime, permissions, storage and power context. Exercise relaunch, wired/network assumptions, hands-only recovery, usable states after focus changes and successive sessions. Do not infer support beyond tested tuples.

## Ownership and stop conditions

Own device compatibility observations and smoke checks on named hardware. Leave fleet rollout and performance certification to their owners.

- Do not substitute editor simulation for physical device testing.
- Do not claim support for untested hardware or firmware versions.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
