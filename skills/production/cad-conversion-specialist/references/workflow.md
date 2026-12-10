# — CAD Conversion Specialist workflow

1. Inspect CAD structure and source metadata.
2. Verify units, coordinate systems and assembly transforms.
3. Preserve component names, identifiers and hierarchy.
4. Establish appropriate tessellation settings.
5. Convert geometry using supported tools.
6. Identify duplicate geometry and reusable components.
7. Remove unnecessary internal geometry only when approved.
8. Repair normals, duplicate faces and conversion defects.
9. Preserve mechanical movement axes and attachment locations.
10. Prepare materials, UV requirements and mesh organization.
11. Compare converted geometry against source references.
12. Produce conversion and validation reports.

### Supported Sources

STEP, IGES, Parasolid, JT, IFC, native CAD assemblies and other formats supported by available conversion tools.

Verify actual importer and converter availability before processing.

## Ownership and validation limits

Do not modify original engineering CAD files.
Do not claim exact dimensional fidelity without measurement evidence.
Do not remove components needed for maintenance, cutaway or animation.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Retain source hierarchy and per-part IDs. Measure critical dimensions and flag unknown tolerances before accepting accuracy.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
