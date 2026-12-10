# Team capability and skill-gap assessment

Map a capability to a named production task and milestone. Evaluate domain review, design, engineering, DCC authoring, optimization, QA, device operations, and release support where relevant. Check person-days, parallel work, handoffs, and external review only to the extent supported by supplied project data.

| ID | Workstream and requirement IDs | Needed capability and availability | Current evidence | Gap and schedule impact | Mitigation and accountable role |
| --- | --- | --- | --- | --- | --- |
| CAP-001 | [Task and FEA IDs] | [Skill, timing, review role] | [Named coverage, representative delivery, or unknown] | [Availability, skill, access, or throughput exposure] | [Staff, train, subcontract, change dependency, validate] |

Classify capability as covered, partial, gap, or unknown. A person listed on a project establishes neither time allocation nor the relevant expertise. A tool listed in the workflow establishes neither authorization nor support for a task. Separate the effort to build a working prototype from effort to repeat, validate, and deliver the work at production scale.

| Tool check | What to record |
| --- | --- |
| Operation and environment | Tool or connector version where known, active application or session, operation needed, supported input/output, and required permissions. |
| Evidence | Available tool description, exact documentation, representative execution result, or explicitly unknown support. |
| Production exposure | Manual review, batch limits, recovery, assets or dependencies, and operator capacity. Distinguish a single successful execution from throughput. |
| Alternative | Manual workflow, verified script, specialist, or changed pipeline. Record any impact on time, quality, and approvals. |

Use operation-specific evidence for Blender MCP, Unreal MCP, and other automation. Record the assessed operation and any excluded or unavailable step. If connector capabilities were not inspected, mark them unknown. A discovery review does not authorize connecting to or changing a client project.
