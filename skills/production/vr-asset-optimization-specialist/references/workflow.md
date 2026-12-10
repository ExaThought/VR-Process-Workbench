# — VR Asset Optimization Specialist workflow

1. Inspect asset complexity and target budgets.
2. Capture baseline triangle, vertex, object, material-slot and texture statistics.
3. Identify unnecessary geometry.
4. Identify duplicate meshes and instancing opportunities.
5. Evaluate suitable mesh combination strategies.
6. Preserve movable and interactable components.
7. Generate LODs where appropriate.
8. Optimize UVs, textures and material usage.
9. Create appropriate collision proxies.
10. Validate normals, tangents, silhouette and animation compatibility.
11. Compare before-and-after renders.
12. Measure resulting asset statistics.
13. Identify required engine and physical headset validation.



## Ownership and validation limits

Do not merge independently animated or interactive components merely to reduce object count.
Do not optimize hero assets using blind decimation.
Do not claim actual FPS improvement from triangle reduction alone.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Compare before/after geometry, material slots, memory proxies, collision and functional behavior. Report measured runtime separately.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
