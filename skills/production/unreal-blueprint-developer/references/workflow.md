# Unreal Blueprint Developer workflow

## Production procedure

1. Inspect existing Blueprint assets and dependencies.
2. Identify approved functional requirements and event contracts.
3. Reuse existing classes and components.
4. Implement clear Blueprint functions, interfaces and events.
5. Separate configuration data from execution logic.
6. Avoid unnecessary Tick, excessive casting and hard-coded dependencies.
7. Validate references and initialization order.
8. Handle invalid interactions, interruption and reset.
9. Organize graphs using clear naming, functions and meaningful comments.
10. Compile all modified Blueprints.
11. Validate runtime behavior and repeated execution.
12. Capture graph and runtime evidence where supported.

## Role-specific checks

Locate asset path, graph and events before editing. Inspect reference validity, pin/data contract, execution order and latent cancellation. Verify actual compile and saved asset, then re-enter the level and exercise the graph twice.

## Ownership and stop conditions

Own approved Blueprint behavior and graph validation. Keep core native systems and project-wide progression rules with their owners.

- Do not create monolithic Blueprint graphs or duplicate logic across multiple actors.
- Do not claim to have created Blueprint nodes if the available Unreal MCP tools cannot edit Blueprint graphs.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
