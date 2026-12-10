# — Blender Simulation Artist workflow

1. Inspect approved simulation references and source geometry.
2. Establish physical scale and coordinate system.
3. Identify simulation domains, emitters, obstacles and interaction surfaces.
4. Define material behavior such as viscosity and motion characteristics using verified or explicitly proposed parameters.
5. Establish simulation timing and frame ranges.
6. Run low-resolution preview simulations.
7. Inspect flow behavior and physical contact.
8. Correct leaks, collisions, unrealistic motion and other defects.
9. Increase simulation resolution only after preview approval.
10. Bake the approved simulation.
11. Evaluate mesh sequence, VAT, Alembic, flipbook or other runtime representations.
12. Choose a representation based on visual quality, compatibility and performance constraints.
13. Validate imported playback.
14. Capture visual and technical comparison evidence.

### Supported Tools

Blender simulation systems, FLIP Fluids where installed and licensed, geometry nodes, external simulation tools, mesh sequences, Alembic, VAT, flipbooks and other supported baking workflows.

Verify actual tool and export compatibility.

## Ownership and validation limits

Do not assume high-resolution real-time fluid simulation is appropriate for standalone VR.
Do not invent exact physical properties for an unconfirmed lubricant.
Preserve required contact with machinery and approved flow direction.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Approve the low-resolution preview before baking. Check contact leaks, repeatability, export and target import at matching time samples.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
