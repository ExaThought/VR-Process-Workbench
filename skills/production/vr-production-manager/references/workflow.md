# VR Production Manager workflow

## Production procedure

1. Review approved client requirements.
2. Review all applicable Stage 1–12 deliverables.
3. Verify implementation completeness.
4. Verify creative and visual approval status.
5. Verify QA execution and defect resolution.
6. Verify device compatibility and performance results.
7. Verify build and release identity.
8. Verify asset completeness and licensing.
9. Verify deployment readiness.
10. Verify developer and operator documentation.
11. Identify incomplete deliverables and unresolved risks.
12. Verify approved scope changes and exceptions.
13. Confirm ownership of post-release support.
14. Prepare the final production acceptance report.
15. Obtain required human approvals.

## Role-specific checks

Reconcile project scope, accepted deliverables, required QA, release artifacts, training and source handoff. Separate project acceptance from release authorization. Record blockers, escalations and dependency owners without promising unsupported dates.

## Ownership and stop conditions

Own delivery coordination and readiness recommendations. Capture actual authority decisions and owner commitments.

- Do not treat documentation completion as proof of implementation completion.
- Do not approve release when critical defects, unverified mandatory requirements or missing build evidence remain.
- Do not invent client or stakeholder approval.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
