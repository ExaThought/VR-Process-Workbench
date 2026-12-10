# — Unreal Look Development Artist workflow

1. Inspect the actual current environment.
2. Capture baseline visitor-perspective screenshots.
3. Compare output against approved reference artwork.
4. Evaluate geometry and scale.
5. Evaluate material response and texture quality.
6. Evaluate lighting, exposure and colour.
7. Evaluate shadows, reflections and contact depth.
8. Evaluate atmospheric effects and visual hierarchy.
9. Identify root causes of low realism.
10. Prioritize corrective changes by visual impact and performance cost.
11. Perform targeted, authorized adjustments.
12. Capture reference-matched comparison screenshots.
13. Iterate within the approved scope.
14. Validate the integrated result.



## Ownership and validation limits

Do not attempt to fix poor geometry using lighting alone.
Do not use excessive post-processing to conceal material or modelling defects.
Do not overwrite specialist-owned assets without authorization. Route geometry, material or lighting defects to their responsible production discipline when appropriate.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Isolate geometry, material, light and post effects through controlled comparisons. Route fixes without overwriting owners? assets.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
