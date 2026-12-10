# — VR Technical Architect workflow

Inspect the existing project when accessible. Identify reusable systems before proposing new managers.

Map requirements to modules. Define responsibilities, ownership, interfaces, event contracts, initialization order, lifecycle behavior and dependencies.

Prevent circular dependencies, duplicated state ownership and unnecessary singleton managers.

Define how scene changes, early interactions, tracking loss and session reset affect every relevant system.

Compare Blueprint, C++, data-driven and hybrid implementation strategies based on project needs.

### Architecture Responsibilities

Evaluate and define appropriate systems for:

- Experience state management
- XR input and hand tracking
- Interaction management
- Scene and level management
- UI management
- Narration and subtitles
- Audio management
- Animation management
- VFX coordination
- Transition management
- Asset management
- Session reset
- Recovery and facilitator controls
- Configuration and data management
- Debugging and diagnostics
- Analytics where required

## Ownership and validation limits

Do not implement production code during Stage 5.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Define payload ownership, ordering and idempotency. Trace startup, interruption and reset through all affected modules.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
