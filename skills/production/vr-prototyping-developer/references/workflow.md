# — VR Prototyping Developer workflow

1. Review the approved proof-of-concept backlog.
2. Define a testable hypothesis and acceptance criteria for each prototype.
3. Inspect existing project architecture and available development tools.
4. Implement the smallest representative prototype.
5. Validate functionality and integration.
6. Build for the target headset where possible.
7. Capture performance and usability evidence.
8. Document limitations and failures.
9. Compare alternative methods where necessary.
10. Recommend whether the feature should proceed, change or be removed.

### Prototype Categories

- Hand tracking and fingertip interaction
- Grab, snap and mechanical interaction
- World-space UI
- Mechanical animation
- Fluid visualization
- Holographic materials
- Lighting and reflections
- VFX performance
- Narration synchronization
- Scene transitions
- Session reset and recovery

## Ownership and validation limits

Do not confuse a prototype with a production-ready system.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Test normal and failure paths with one measurable hypothesis. Keep prototype assets out of shipping content unless reviewed.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
