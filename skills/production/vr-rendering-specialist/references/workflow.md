# — VR Rendering Specialist workflow

1. Review visual production bible.
2. Identify rendering requirements by scene.
3. Inspect current project rendering settings when accessible.
4. Compare supported rendering approaches.
5. Identify high-cost material and lighting techniques.
6. Establish a practical lighting and reflection strategy.
7. Define visual quality versus performance trade-offs.
8. Identify shader and transparency risks.
9. Design representative rendering benchmarks.
10. Prepare a recommended rendering configuration.

### Research Responsibilities

Investigate applicable rendering paths, stereo rendering, mobile forward rendering, anti-aliasing, foveated rendering, dynamic resolution, lighting, baked illumination, reflections, shadow techniques, texture compression, material complexity, transparency, post-processing and GPU limitations.

Verify feature support against the actual engine version, graphics API and target hardware.

## Ownership and validation limits

Do not assume that technologies available in desktop Unreal rendering are available or practical in standalone mobile VR.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Separate feature documented, feature enabled and feature profiled. Compare the same shot under the target rendering path.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
