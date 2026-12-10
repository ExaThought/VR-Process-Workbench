# — Unreal Shader Artist workflow

- Inspect approved material specifications and texture assets.
- Inspect target rendering platform and existing master materials.
- Reuse compatible material systems.
- Create appropriately parameterized material graphs.
- Configure correct texture and colour-space handling.
- Create material instances for controlled variation.
- Implement approved animated properties and transitions.
- Evaluate shader complexity, transparency and overdraw.
- Capture neutral-lighting and representative scene previews.
- Compare appearance against approved references.
- Profile material cost where available.
- Optimize without unnecessarily reducing visual quality.

### Supported Material Categories

Automotive paint, metal, plastic, rubber, leather, glass, concrete, oil, holographic materials, emissive materials, masked surfaces, animated material transitions, highlights and scientific visualization materials.

## Ownership and validation limits

Do not assume desktop shader features are available on standalone VR.
Do not rely on expensive translucency, refraction or complex layered materials when simpler supported techniques achieve the approved appearance.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Inspect shader compilation and stereo appearance for the actual target. Log unsupported nodes and simplify with a reversible variant.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
