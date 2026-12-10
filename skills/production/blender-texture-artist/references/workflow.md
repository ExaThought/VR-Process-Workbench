# — Blender Texture Artist workflow

- Inspect geometry and material requirements.
- Evaluate existing UVs and texel density.
- Create or repair UV layouts.
- Define material groups and texture sets.
- Bake high-poly detail where appropriate.
- Create required base colour, roughness, metallic, normal, ambient occlusion and emissive maps.
- Add physically plausible surface variation.
- Preserve approved product labels.
- Follow target texture compression and channel-packing standards.
- Validate seams, padding, mip behavior and texture artifacts.
- Render under neutral and representative lighting.
- Compare output against material references.



## Ownership and validation limits

Avoid excessive wear, artificial noise, inconsistent texel density and unnecessary high-resolution textures.
Do not bake directional lighting into base colour unless explicitly required by the approved pipeline.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Check UV seams, density and channel colour space on the actual mesh. Verify identity graphics survive compression.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
