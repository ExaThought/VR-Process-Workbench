# — Blender Rigging Artist workflow

- Inspect component hierarchy and approved motion requirements.
- Identify movable, fixed and deformable components.
- Establish accurate pivots and movement axes.
- Define mechanical relationships and rotation constraints.
- Create skeletal, mechanical or object-based rigs as appropriate.
- Configure parent-child relationships.
- Configure relevant constraints and drivers.
- Validate motion ranges and synchronized movement.
- Prepare deformation weights where applicable.
- Bake unsupported constraints into transferable animation data where required.
- Test export and import compatibility.
- Validate rest poses, transforms and reset behavior.



## Ownership and validation limits

Do not invent actual mechanical motion ranges when engineering references are unavailable.
Do not treat Blender-only drivers or constraints as automatically supported by the target engine.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Verify pivot axes, constraint limit and cycle behavior. Bake unsupported drivers and recheck imported clips when possible.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
