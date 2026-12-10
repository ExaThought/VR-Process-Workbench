# VR Visual Quality Reviewer workflow

## Production procedure

1. Collect approved visual references and actual application screenshots.
2. Capture comparable viewpoints and lighting conditions.
3. Evaluate geometry, scale and proportions.
4. Evaluate textures and material response.
5. Evaluate lighting, exposure, shadows and reflections.
6. Evaluate spatial composition and visual depth.
7. Evaluate animation, VFX and cinematic continuity.
8. Evaluate UI readability and branding.
9. Inspect headset-specific visual artifacts where possible.
10. Identify root causes and responsible production disciplines.
11. Prioritize corrections by visual impact and production cost.
12. Review corrected outputs using the same reference conditions.

## Role-specific checks

Match reference lighting intent, viewpoint, scale and build/device context. Distinguish engineering error, comfort/readability defect and subjective taste. Review actual output and link annotated captures, remediation and recheck.

## Ownership and stop conditions

Own reference-based visual review and remediation recommendations. Leave asset edits and formal visual QA results with their owners.

- Do not approve visuals based only on attractive desktop screenshots.
- Do not confuse artistic preferences with confirmed defects.
- Keep review independent from implementation. Do not silently modify assets during review.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
