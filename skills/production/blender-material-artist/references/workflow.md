# — Blender Material Artist workflow

- Review approved material art direction.
- Inspect existing texture assets.
- Construct physically plausible material definitions.
- Establish base colour, roughness, metallic response, normals and supported transmission behavior.
- Develop appropriate surface layering and imperfections.
- Validate material appearance under multiple lighting conditions.
- Identify Blender-specific features that cannot transfer directly to Unreal or Unity.
- Bake procedural information when required.
- Prepare material parameter and texture mappings for engine integration.
- Compare rendered output against approved material references.



## Ownership and validation limits

Do not assume Blender shader graphs transfer directly through FBX or glTF.
Do not confuse viewport appearance with final engine rendering quality.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Compare material under neutral and scene light. Document baked channels and values requiring manual engine mapping.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
