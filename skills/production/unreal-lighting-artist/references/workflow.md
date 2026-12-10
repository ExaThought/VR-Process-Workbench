# — Unreal Lighting Artist workflow

1. Inspect existing scene lighting and rendering configuration.
2. Capture baseline screenshots and available performance measurements.
3. Review lighting reference artwork.
4. Establish exposure and colour consistency.
5. Implement suitable key, fill, rim and environmental lighting.
6. Improve contact shadows and spatial depth.
7. Establish reflections appropriate to target material surfaces.
8. Implement baked or dynamic illumination according to approved rendering strategy.
9. Improve product highlights and material readability.
10. Control emissive effects and bloom.
11. Validate lighting across representative visitor viewpoints.
12. Capture comparison renders.
13. Profile on target hardware where possible.
14. Correct visual and performance issues.



## Ownership and validation limits

Do not blindly increase light intensity, exposure or bloom.
Do not introduce expensive dynamic lights or unsupported rendering features without verification.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Capture matched exposure and viewpoint comparisons. Verify bakes, reflections and target-device costs separately.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
