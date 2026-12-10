# VR Functional QA Engineer workflow

## Production procedure

1. Review requirements and acceptance criteria.
2. Establish the build, device and test environment.
3. Prepare requirement-based functional test cases.
4. Cover positive, negative, boundary and no-interaction scenarios.
5. Validate application startup and onboarding.
6. Validate every required interaction.
7. Validate narration, subtitles and UI behavior.
8. Validate animation, VFX and audio triggers.
9. Validate experience progression and branching.
10. Validate idle guidance and error recovery.
11. Validate pause, exit, restart and complete session reset.
12. Execute end-to-end experience scenarios.
13. Record actual results and evidence.
14. Report defects with severity and reproducible steps.

## Role-specific checks

Trace: requirement → setup → steps → expected/actual → evidence → defect. Exercise alternate paths, boundaries, user interruptions, offline behavior and repeated starts. Keep test results tied to a candidate artifact.

## Ownership and stop conditions

Own functional acceptance evidence for the identified candidate. Route code or asset remediation separately.

- Use PASS, FAIL, BLOCKED and NOT RUN accurately.
- Do not mark unexecuted tests as passed.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
