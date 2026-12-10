# Shared production knowledge

Create `projects/<project>/knowledge/project-knowledge.json` from the [project template](templates/project-knowledge.json), or refer to the [Motul example](../Motul/knowledge/project-knowledge.json). Use the [JSON schema](project-knowledge.schema.json) with the [repository validator](../../skills/registry/validate.py).

## Authoritative project records

Set the project ID, working revision, review status and approved configuration. Record the target hardware and runtime tuple, observed versus requested engine versions, interaction and offline constraints, and delivery window. Keep conflicts with their evidence and a named decision owner.

| Register | Owner and purpose |
| --- | --- |
| Requirements | Business analyst and Product Owner. Record requirements, priority, source and acceptance conditions. |
| Decisions | Decision owners and Product Owner. Record rationale, consequences and approval links. |
| Assets | Asset owners. Record asset IDs, revisions, locations, rights and validation evidence. |
| Scenes | Experience design and integration. Record order, state IDs, and entry and exit conditions. |
| Events | Interaction and integration. Record publishers, subscribers, trigger, payload and reset/deduplication behavior. |
| Visual references | Art direction and brand owners. Record intended use, reference revision, source and status. |
| Performance budgets | Performance and QA. Record target or observation, units, applicable scene, workload and evidence. |
| Defects | QA and remediation owners. Record reproduction, expected and actual behavior, candidate and retest. |
| Approvals | Designated human authority. Record scoped candidate or document revision, actual approver/date and approval evidence. |
| Tool capabilities | Technical lead. Link the [tool registry](../../skills/registry/tool-capabilities.json) and document project-specific eligibility and observations. |

## Updating without duplicate sources

Store a resource once. Use `mode: inline` when this knowledge file owns the records. If a project artifact already owns them, use `mode: linked` with a repository-relative source, JSON Pointer to the record array, ID field and exact revision pointer/value. A linked array retains its original record schema. The validator checks pointer resolution, project identity, pinned revisions and unique IDs. After a source revision changes, review the affected IDs before updating the pin. An empty collection means the current package has no records of that type.

Use exact upstream IDs, with a collection-qualified link such as `{"collection":"requirements","id":"NFR-001"}`. Revisions change independently of stable IDs. Record conflicting facts as candidates or decisions awaiting authority. A proposed workaround remains proposed until approved. Use verified evidence to authorize production changes. Keep “approved,” “implemented” and “verified” distinct. Reserve approvals for an explicit recorded human decision.

Read the configuration and relevant registers before role execution. When producing an artifact, cite exact input IDs and versions, then add its location and evidence under the owning register. Update a linked source in its own file rather than copying its records. Validate the result and leave blocked or untested work visible.

The Motul manifest links requirements, decisions, scenes and events directly to the existing Stage 1 registry. It seeds asset candidates, one draft visual reference and performance targets, with pending approvals and project capability checks. Its scene/event arrays and defect register remain empty. The 72 fps value is a target. The 13.89 ms nominal interval is derived, and the requested 5.8.4 versus observed 5.3.2 project version conflict remains open.
