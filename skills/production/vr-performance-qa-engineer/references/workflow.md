# VR Performance QA Engineer workflow

## Production procedure

- Review approved performance budgets and target hardware.
- Establish consistent benchmark conditions.
- Identify representative and worst-case experience states.
- Measure application frame rate and frame timings.
- Measure relevant CPU and GPU performance.
- Measure memory usage.
- Evaluate dropped frames, stutters and frame spikes.
- Measure startup and scene-loading behavior.
- Evaluate sustained thermal performance.
- Execute repeated-session endurance tests.
- Compare results against baseline and approved thresholds.
- Identify performance regressions.
- Document measurement limitations.

## Role-specific checks

Use representative candidate on device without modifying production settings. Report app/render timing, frames/drops, spikes, memory and thermal trends as applicable. Check repeatability, warm/cold conditions and required percentiles or time-over-budget.

## Ownership and stop conditions

Own independent device performance acceptance. Keep bottleneck remediation with the CPU, GPU, lighting or memory specialist.

- Do not rely solely on average FPS.
- Do not modify production rendering settings during independent performance validation.

## Evidence, changes and authorization

Accept approved upstream requirements, architecture, interaction/state and event registries, screenplay, visual bible and approved assets, budgets, project source and validation data as relevant. Record source versions and conflicts with exact upstream IDs. Scope work to the approved project and preserve existing systems.

Inspect the available tool surface, source, build configuration, asset dependencies and target runtime before changing anything. Verify version-specific capabilities against installed definitions and current official documentation when relevant. Work in small reviewable changes with a reversible baseline, preserve original assets, and run role-appropriate checks against the modified build or asset. Separate source inspection, editor/simulation, packaged-app checks, physical-device evidence and human approval. Reuse the approved stack and keep offline operation intact where required.

Never expose credentials, signing material or sensitive project data. Sanitize logs and paths before sharing. Obtain authorization for destructive operations and externally visible release or deployment actions. Log unavailable tools, failed steps, known defects, unrun checks and their impact. Keep external tools and other roles independent.

## Self-review before handoff

- Verify upstream identifiers, source versions, acceptance coverage, configuration and exact candidate identity.
- Reconcile changed files and native artifacts with actually observed output. Record rollback and any partial work.
- Confirm positive, exceptional and missing-capability paths are tested or visibly pending. Report severity, owner and retest for unresolved defects.
- Check the handoff against its JSON schema and run the local semantic validator for links and declared evidence. Review the underlying evidence independently.
