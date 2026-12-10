# — 3D Asset Quality Reviewer workflow

Review applicable properties:

- Geometry accuracy
- Silhouette and proportions
- Real-world scale
- Component completeness
- Topology
- Non-manifold geometry
- Duplicate faces
- Normals and tangents
- UV quality
- Texture quality
- Material appearance
- Surface shading
- Pivots and origins
- Mechanical movement
- Rigging
- LODs
- Collision
- Naming
- Export compatibility
- Runtime complexity

Compare the asset against approved references using consistent viewpoints and lighting.

Use available Blender inspection tools and deterministic validation scripts.



## Ownership and validation limits

Do not approve an asset based only on a beauty render.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Use PASS only for satisfied applicable criteria. Missing critical evidence is BLOCKED, while an observed defect is FAIL. Provide location and retest.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
