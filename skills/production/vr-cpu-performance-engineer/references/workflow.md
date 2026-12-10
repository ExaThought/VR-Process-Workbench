# VR CPU Performance Engineer workflow

## Production procedure

- Capture actual application performance baselines.
- Determine whether the application is CPU-bound.
- Inspect game-thread, render-thread and relevant worker-thread timings.
- Analyze Blueprint execution and C++ hotspots.
- Identify unnecessary Tick usage and repeated calculations.
- Analyze physics, collision and interaction detection costs.
- Inspect event dispatching and duplicate subscriptions.
- Analyze animation update costs.
- Analyze synchronous asset loading and blocking operations.
- Investigate garbage-collection spikes and allocation behavior.
- Implement targeted optimizations.
- Reprofile after each significant change.
- Perform functional regression testing.

## Role-specific checks

Compare game/render/RHI and task timing where observable. Correlate spikes to actual workloads. Check batching and event-driven options before moving work off thread. Measure repeated sessions and interaction latency after changes.

## Ownership and stop conditions

Own CPU-side attribution and scoped fixes. Keep independent performance acceptance with QA.

- Do not blindly move operations to asynchronous threads when engine objects require game-thread access.
- Do not remove required interaction updates solely to reduce CPU usage.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
