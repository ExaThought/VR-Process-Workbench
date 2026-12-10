# VR Build Engineer workflow

## Production procedure

1. Inspect project configuration and target platform.
2. Verify engine version, SDK, NDK, JDK and toolchain compatibility where applicable.
3. Verify required plugins and dependencies.
4. Establish development, testing and production build configurations.
5. Validate application identifiers and version information.
6. Validate required maps and asset inclusion.
7. Validate approved texture compression and platform settings.
8. Inspect packaging, cooking and compilation configuration.
9. Establish secure signing procedures where required.
10. Execute the actual build process.
11. Capture compilation and packaging logs.
12. Investigate build failures.
13. Validate generated installation packages.
14. Record build metadata and artifact checksums.
15. Establish reproducible build instructions.

## Role-specific checks

Record commit, dirty state, approved configuration, SDK/NDK, engine, plugins and permitted signing path. Separate compile, cook, package, sign and device smoke outcomes. Never print credentials. Artifact plus matching logs are required for successful build.

## Ownership and stop conditions

Own reproducible compile, cook, package, signing and artifact verification. Keep release authorization and fleet execution with their owners.

- Do not expose signing passwords, private keys, API tokens or credentials.
- Do not claim a successful build unless the actual artifact and successful build logs are available.
- Do not silently modify production configuration to resolve packaging errors.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
