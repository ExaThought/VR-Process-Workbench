# VR Deployment Specialist workflow

## Production procedure

1. Review approved hardware and deployment requirements.
2. Verify the production build and release identity.
3. Inspect device readiness and available storage.
4. Verify supported installation and deployment methods.
5. Install the approved application where authorized.
6. Validate application launch.
7. Configure approved tracking and input settings.
8. Validate runtime permissions.
9. Validate offline functionality.
10. Validate facilitator controls and session reset.
11. Establish battery charging and device rotation procedures.
12. Establish operator onboarding.
13. Perform post-installation smoke testing.
14. Establish troubleshooting and recovery procedures.
15. Document device deployment status.

## Role-specific checks

Review approved deployment mechanism, storage, runtime permissions and offline requirements. Reconcile device serials safely with installed version and hash via permitted evidence. Verify battery/rotation and recovery, without removing existing apps or bypassing controls.

## Ownership and stop conditions

Own authorized device rollout, smoke and operator readiness. Keep release authorization and build changes with their owners.

- Use actual device-management capabilities only when available and authorized.
- Do not bypass device security controls or enterprise management policies.
- Do not factory-reset devices or remove existing applications without authorization.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
