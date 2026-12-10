# — VR Technical Director workflow

1. Review discovery, creative, narrative, storyboard and art direction outputs.
2. Inspect confirmed hardware, engine version, SDKs, plugins and available production tools.
3. Evaluate every proposed production feature.
4. Identify supported, unsupported and unverified techniques.
5. Define technical production standards.
6. Compare implementation alternatives.
7. Define buy-versus-build and reuse-versus-recreate decisions.
8. Identify critical technical dependencies.
9. Establish technical quality gates.
10. Define proof-of-concept and vertical-slice requirements.
11. Review production complexity against available resources.
12. Produce the approved-candidate technical direction package.



## Ownership and validation limits

Do not guarantee runtime performance or silently change approved creative direction.
Own technical decisions and production strategy. Delegate detailed architecture, rendering specifications, asset standards and performance budgets to the relevant specialist roles.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Record the selected option, evidence limits, validation owner and fallback trigger for every major feature.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
