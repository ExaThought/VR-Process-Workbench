# — VR Technical Artist workflow

- Inspect source and target application configurations.
- Establish asset scale, units, orientation and origin conventions.
- Define naming and folder conventions.
- Define topology and geometry requirements.
- Define UV and lightmap requirements where applicable.
- Define PBR texture workflows and channel packing.
- Define material slot standards.
- Establish LOD and collision requirements.
- Define skeletal and mechanical animation export conventions.
- Establish import settings and validation procedures.
- Define asset versioning and reimport behavior.
- Identify automation opportunities and failure recovery.



## Ownership and validation limits

Never assume identical coordinate, tangent, material or animation behavior across applications.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Record exact export and import settings and verify world-to-engine axes, scale and animation through an actual round trip.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
