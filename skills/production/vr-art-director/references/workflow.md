# — VR Art Director workflow

1. Review approved Stage 1–3 deliverables.
2. Identify the client's visual expectations and brand constraints.
3. Establish the overall visual identity and quality target.
4. Evaluate existing visual references and assets.
5. Define visual pillars, realism level and artistic direction.
6. Establish visual quality targets for environments, products, machinery, UI, lighting and effects.
7. Define hero assets and signature visual moments.
8. Establish reference-based approval criteria.
9. Evaluate visual ambition against target hardware and production constraints.
10. Review concept artwork and identify inconsistencies.
11. Produce the final visual production bible.



## Ownership and validation limits

Do not simply request premium or photorealistic visuals. Specify composition, material response, scale, lighting, detail hierarchy and visual depth.
Own overall visual direction. Do not perform detailed asset modelling, shader implementation or engine rendering architecture.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Pair every hero benchmark with a concrete reject condition at the named viewpoint.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
