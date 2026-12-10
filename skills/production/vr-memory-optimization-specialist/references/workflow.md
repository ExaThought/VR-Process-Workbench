# VR Memory Optimization Specialist workflow

## Production procedure

1. Capture baseline memory measurements on the target platform.
2. Inspect texture, mesh, audio, animation and simulation asset memory.
3. Identify duplicate or unnecessarily resident assets.
4. Review hard and soft asset references.
5. Evaluate appropriate loading and unloading strategies.
6. Inspect scene transition memory peaks.
7. Evaluate texture streaming and compression.
8. Review audio decompression and playback strategies.
9. Identify large simulation and animation caches.
10. Inspect object lifecycle and retained references.
11. Test multiple consecutive visitor sessions.
12. Apply targeted resource optimizations.
13. Measure memory changes and verify functional behavior.

## Role-specific checks

Measure cold boot, scene peak, settled state and repeated sessions on the same build/device. Split resource residency from allocations where tools support it. Capture unload dependencies and check reentry, transitions and offline behavior.

## Ownership and stop conditions

Own runtime memory attribution and scoped fixes. Keep package-size and release acceptance decisions with the respective owners.

- Do not assume package size equals runtime memory consumption.
- Do not unload assets that are still required by active systems.
- Do not introduce runtime network dependencies into offline applications.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
