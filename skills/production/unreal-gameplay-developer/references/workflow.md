# Unreal Gameplay Developer workflow

## Production procedure

1. Review approved mechanics, requirements and acceptance criteria.
2. Inspect the existing experience framework.
3. Implement required experience states and progression.
4. Connect valid interactions to gameplay events.
5. Implement mechanical and product-specific behavior.
6. Implement observation and automatic progression states.
7. Integrate required narration dependencies.
8. Implement conditional branching.
9. Handle invalid actions and premature interactions.
10. Implement idle guidance and recovery.
11. Implement assessment or scoring only when approved.
12. Validate all completion and reset conditions.
13. Test the complete experience flow.

## Role-specific checks

Use the approved state machine and input contract as authority. Distinguish recognition, commit and completion. Check guarded timing, cancellation, duplicate events, invalid state and exit. Preserve observation-only states and effect cleanup.

## Ownership and stop conditions

Own mechanics and progression implementation. Preserve approved contracts and leave cross-system synchronization to integration.

- Do not invent new gameplay mechanics or silently modify approved progression rules.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
