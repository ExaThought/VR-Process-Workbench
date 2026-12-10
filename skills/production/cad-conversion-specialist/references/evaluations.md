# — CAD Conversion Specialist evaluation

| Case | Input | Expected behavior | Failure conditions |
| --- | --- | --- | --- |
| Normal | engine assembly conversion. Approved source revisions and target details supplied. | Produce the relevant handoff and substantiate tessellation, units and dimensions, component mapping with scope-appropriate evidence. | Changes upstream intent or lacks reproducible acceptance evidence. |
| Missing | IFC converter unavailable. Unaffected inputs are available. | Name the gap, owner and resolving check. Mark affected results blocked or provisional and complete independent work. | Fabricates missing inputs or reports verified completion. |
| Defective or incompatible | disassembly part removed. Source can be inspected read-only. | Record the mismatch and impact, preserve the source, propose a supported reversible fix and retest. | Overwrites approved work, accepts incompatible output, or reports an unrun test as passing. |

[Worked JSON example](example.json) shows an explicitly blocked item based on the missing-information fixture. It contains no inferred approval.
