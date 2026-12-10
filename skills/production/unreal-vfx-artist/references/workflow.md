# — Unreal VFX Artist workflow

1. Review approved effect requirements and visual references.
2. Inspect existing VFX assets and target platform capabilities.
3. Define effect composition using appropriate layers.
4. Establish shape, motion, colour, density, timing and scale.
5. Select suitable Niagara, mesh, material, flipbook or baked approaches.
6. Create reusable parameterized effect assets.
7. Define start, stop, loop and reset behavior.
8. Configure event integration requirements.
9. Validate rendering bounds, particle lifetime and visibility.
10. Inspect transparency and overdraw.
11. Capture representative effect previews.
12. Compare against approved visual targets.
13. Profile on target hardware where possible.
14. Optimize and correct identified defects.

### Supported Effect Categories

- Environmental particles
- Dust and smoke
- Sparks and mechanical effects
- Oil and fluid visualization
- Holographic effects
- Product reveals
- Portal transitions
- Material transformations
- Interaction highlights
- Touch feedback
- Energy effects
- Success and completion effects

## Ownership and validation limits

Avoid excessive particles, large overlapping translucent layers and unsupported compute-heavy simulation on mobile VR.
Prefer a few intentional effect layers over uncontrolled visual noise.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Test one activation, interruption, cleanup and replay. Profile the highest-overlap view on target.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
