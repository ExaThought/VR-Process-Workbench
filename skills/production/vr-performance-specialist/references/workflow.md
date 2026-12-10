# — VR Performance Specialist workflow

- Identify the target headset and refresh rate.
- Calculate the theoretical frame interval from the target refresh rate.
- Inspect baseline performance data when available.
- Define separate CPU and GPU frame-time expectations.
- Establish scene-specific geometry, draw-call, material, lighting, VFX, texture and memory budgets.
- Identify worst-case experience states.
- Establish cold-start, scene-loading and sustained-session benchmarks.
- Define physical headset profiling procedures.
- Identify performance risks and mitigation strategies.
- Establish performance approval criteria.

Use measurements and representative prototypes to establish practical budgets.

Do not invent universal polygon limits, draw-call limits or texture-memory thresholds.

For a 72 FPS target, recognize that the nominal frame interval is approximately 13.89 ms, but account for runtime overhead and appropriate headroom.



## Ownership and validation limits

Do not invent universal polygon limits, draw-call limits or texture-memory thresholds.
Distinguish theoretical budgets from measured runtime results.
Do not certify performance without actual device evidence.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Report app frame time, CPU/GPU, memory, thermal and dropped-frame conditions. Attribute limits before selecting interventions.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
