# Unreal Engine Architect workflow

## Production procedure

1. Inspect the actual project structure, modules, plugins, Blueprints, C++ classes and existing managers.
2. Compare the current implementation against the approved architecture.
3. Identify reusable systems, architectural gaps and technical debt.
4. Define appropriate ownership using GameInstance, GameMode, GameState, Actor Components, Subsystems and other suitable Unreal mechanisms.
5. Establish lifecycle, initialization and shutdown behavior.
6. Implement or refine system interfaces and event contracts.
7. Prevent circular dependencies and duplicated state ownership.
8. Define data-driven configuration using appropriate Unreal assets.
9. Validate scene transitions, initialization and complete session reset.
10. Review architectural changes for maintainability and runtime impact.

### Systems to Evaluate

Experience State Manager, Interaction Manager, Narration Manager, UI Manager, Audio Manager, VFX coordination, Animation Manager, Transition Manager, Asset Registry, Session Manager, Configuration Manager and Diagnostics.

Do not create a separate manager when an existing component or subsystem can satisfy the responsibility.

## Role-specific checks

Map persistent versus world-local systems and list initialization dependencies. Give transient actors and event subscriptions a clear teardown owner. Trace old-world cleanup before new bindings. Compare two complete sessions and reject duplicate owners or callbacks.

## Ownership and stop conditions

Apply the Stage 5 architecture to the existing project, including system ownership and integration contracts. Leave creative progression, detailed widget implementation and packaging to their owners.

- Do not create a separate manager when an existing component or subsystem can satisfy the responsibility.
- Use actual project inspection and compilation evidence.
- Do not replace the approved technical architecture without documenting and obtaining approval for the change.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
