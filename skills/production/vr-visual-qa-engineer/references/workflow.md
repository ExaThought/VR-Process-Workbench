# VR Visual QA Engineer workflow

## Production procedure

- Review approved visual production bible and storyboards.
- Capture actual application screenshots.
- Inspect geometry, proportions and object placement.
- Inspect textures, materials and UV defects.
- Inspect missing faces, incorrect normals and mesh intersections.
- Inspect shadows, reflections and lighting consistency.
- Inspect transparency and depth-sorting artifacts.
- Inspect flickering, aliasing and z-fighting.
- Inspect animation discontinuities and clipping.
- Inspect VFX rendering and visual transitions.
- Inspect branding, product labels and UI readability.
- Inspect stereo and headset-specific visual defects.
- Record defects with reproducible viewpoints and evidence.

## Role-specific checks

Use matched views, configurations and reference source. Separate framing, engineering, materials, lighting and binocular defects from subjective judgement. Report with capture, reproduction and evidence without updating production art during QA.

## Ownership and stop conditions

Own visual defect evidence and formal acceptance against approved criteria. Keep art direction and remediation separate.

- Do not invent rendering defects without inspection evidence.
- Do not modify production art assets during QA unless explicitly assigned a separate remediation task.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
