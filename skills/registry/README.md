# VR production skill registry

The [skill registry](skills.json) indexes the 79 canonical skill folders in [../production](../production) across Stages 1–13. Each entry links to its skill instructions and output schemas. The [production orchestrator](../../orchestration/README.md) combines these contracts with the project's [shared knowledge system](../../projects/_knowledge/README.md) to select roles, resolve dependencies and issue work.

## Skill identity and selection

- Use `skill_id` as a durable key and `name` as the Codex skill name. Use `roadmap_position` for roadmap sorting. `SKL-028` belongs to `unreal-lighting-artist` as requested, even though the lighting role appears at position 41. The position 28 prototype skill uses `SKL-041`.
- `dependencies` records upstream specialist outputs for a typical handoff. When the project already has an approved equivalent, use that artifact. For instance, landscape or scene work may consume an approved rendering strategy without reopening technical pre-production. The dependency graph expresses handoffs.
- Treat `required_tools` as primary tools for the execution modes listed under `execution_requirements`. Check each `when` condition, compatible alternatives and project-specific permission. Verify an exact editor operation, an appropriate input export or an equivalent inspection route before substituting a tool. A tools list does not establish runtime or editing capability.
- Read `validation` for scope. `structural_status` records Skill Creator and output schema checks. `BEHAVIOR_TESTED` records a historical synthetic forward test with a stated scope. `NOT_TESTED` means no behavioral result is indexed. The separate `production_status` remains `NOT_TESTED` unless exact production evidence is recorded.

## Tool availability and execution requirements

The [tool-capability registry](tool-capabilities.json) contains this session’s capability snapshot and vendor or upstream references. Recheck it on the actual host before starting work.

| Status | Evidence |
| --- | --- |
| `DISCOVERY_VERIFIED` | A read-only server discovery call returned the tool catalog. An individual operation or project connection still needs its own check. |
| `EXPOSED` | The session advertises the namespace. Availability of a project, editor, device or specific operation remains unverified. |
| `DOCUMENTED` | Vendor or upstream documentation identified a publicly available integration. Installation and access here are unverified. |
| `LOCAL_DETECTED` | A local product executable or installation was inspected. Its project-specific workflow is untested. |
| `LOCAL_VERIFIED` | The listed command or tool was used successfully in the stated scope. |
| `PROJECT_CHECK` | Hardware, service or authorization must be verified for the specific project. |

Examples include Epic’s Unreal MCP, the community Blender and Unity bridges, Meta’s device tooling, and the Autodesk Fusion, Figma and GitHub MCP servers. Each record includes a source and the capability checks that still apply where available. Public documentation establishes a route to an integration. Session exposure, permission and operation evidence depend on the project and host.

## Maintenance

When a skill changes, keep its ID and update its version, affected handoffs, output schemas and validation status. The current `1.0.0` values are assigned registry baselines. Skill content fingerprints cover files in each skill folder and normalize UTF-8 line endings. Use the fingerprint calculated by `content_fingerprint()` in [validate.py](validate.py), and retain historical test evidence separately from new tests. Update tool snapshots when the endpoints, SDK or installed versions change.

From the repository root, run:

```powershell
python skills/registry/validate.py
python skills/registry/validate.py --schemas projects/_knowledge/templates/project-knowledge.json projects/Motul/knowledge/project-knowledge.json
```

The first command uses the Python standard library. The second also checks the JSON schemas and requires an environment with `jsonschema` installed. Both run read-only. They detect inventory drift, missing files, dependency cycles, stale source revisions and unresolved identifiers. Runtime evidence, product accuracy and human authorization remain project review decisions.
