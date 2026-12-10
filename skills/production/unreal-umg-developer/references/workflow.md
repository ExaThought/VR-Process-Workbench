# Unreal UMG Developer workflow

## Production procedure

- Inspect existing UI architecture and widget assets.
- Implement reusable Widget Blueprints and components.
- Configure appropriate world-space widget presentation.
- Integrate verified XR touch or selection mechanisms.
- Implement dynamic data binding using efficient event-driven approaches.
- Implement all required UI states.
- Integrate approved UI animations and feedback.
- Connect UI behavior to experience states and events.
- Prevent duplicate widgets and unintended event subscriptions.
- Handle disabled interactions and invalid data.
- Validate widget lifecycle and session reset.
- Evaluate UI readability, rendering cost and physical-device interaction.

## Role-specific checks

Verify actual UMG asset paths, delegate teardown, focus/hit testing and layout with real product data. Keep gameplay ownership out of widgets. Test enabled, disabled, repeated scene entry and reset, with device placement pending when unavailable.

## Ownership and stop conditions

Own widget implementation, bindings and lifecycle. Keep approved design and authoritative gameplay state with their owners.

- Do not hard-code every screen separately when reusable components or data-driven layouts are appropriate.
- Do not place gameplay state ownership inside presentation widgets.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
