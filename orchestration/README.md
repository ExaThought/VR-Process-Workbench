# VR production orchestrator

Use this layer to turn a project owner's request into a work order, give specialists the right inputs, and track their work through independent acceptance. It reads the [79-role registry](../skills/registry/skills.json) and the [shared project knowledge](../projects/_knowledge/README.md). It stores assignments, attempt history, artifact hashes and release decisions in a project-local SQLite journal. Python 3.11 or later supplies all runtime dependencies.

The [technology decision](technology-selection.md) records the selected stack, verified integration capabilities and conditions for adopting additional services.

For the browser-based production desk, see [IGRIS Neural Production Studio](../igris/README.md).

## Preview a project

From the repository root in PowerShell, run the supplied Motul example. These commands are read-only.

```powershell
$job = @('--project','projects/Motul/knowledge/project-knowledge.json','--brief','orchestration/examples/motul-concept.json')
py -3.13 -m orchestration @job plan
py -3.13 -m orchestration @job status
py -3.13 -m orchestration @job coordinate
py -3.13 -m orchestration @job context vr-creative-director
```

The example requests creative alternatives. It finds six roles across discovery and concept development, including the creative director. The supplied discovery report is a source input. The existing pending review leaves the ready queue empty. After approval, a director can bind that report as an equivalent for each upstream handoff its evidence actually covers.

## Coordination components

| Component | Runtime responsibility | Where to inspect it |
| --- | --- | --- |
| Master Orchestrator | Coordinates claims, submissions, reviews and release. Presents ready work, decisions awaiting approval and corrective actions. | [Workflow](workflow.py), `coordinate` |
| Skill Router | Resolves registry IDs, skill names and exact deliverable labels. Reports ambiguity for director selection. | [Routing](routing.py), `plan` |
| Task Planner | Converts selected requirements and deliverables into specialist assignments with objectives, acceptance criteria and upstream handoffs. | [Planning](planning.py), `plan` |
| Dependency Manager | Orders registry and project-specific prerequisites, checks for cycles, and links release QA to its build. | [Dependencies](dependencies.py), `plan` |
| Context Manager | Selects canonical records, configuration fields, pinned inputs and accepted handoffs for each assignment. | [Context](context.py), `context SKILL` |
| Tool Executor | Checks the claimed task, actor and project tool evidence before dispatching to the configured worker. | [Executor](executor.py), `dispatch` |
| Quality Gate Manager | Checks evidence and independent reviews, evaluates each selected stage and verifies candidate-specific release criteria. | [Quality](quality.py), `review` and `coordinate` |
| Correction Manager | Returns failed checks to the producing role, retains corrective instructions and reopens affected downstream work. | [Corrections](corrections.py), `reopen` and `coordinate` |
| Project State Manager | Journals claims, evidence, review findings, approvers and release decisions transactionally. | [State](state.py), `status` and `history` |
| Human Approval Manager | Resolves stage, equivalent-artifact, assignment and release approvals against the specified candidate and recorded authority. | [Approvals](approvals.py), `coordinate` |

`coordinate` is a read-only production report. A stage passes when every selected assignment in that stage has current independent acceptance. The release stage also requires the recorded release. The report groups approval requests by candidate and identifies their directly affected roles. Dependency checks propagate holds to downstream roles while unrelated assignments can proceed.

## Plan and authorize

Start with a project knowledge manifest in `projects/<project>/knowledge/project-knowledge.json`. The owner supplies the objective, requirements, decisions and authority to proceed. A director can prepare the [brief](examples/motul-concept.json) from the owner's words.

| Brief field | Use |
| --- | --- |
| `project_id`, `objective` | Match the knowledge manifest and describe the requested outcome. |
| `targets` | Use an exact output label, role name, or stable skill ID. Ambiguous labels require a role choice. Select deliverables from any of the 13 stages. |
| `inputs` | Supply existing repository-relative source files. The planner fingerprints their contents. |
| `requirement_ids`, `decision_ids` | Reference applicable canonical records. Omit these arrays during initial discovery if the records do not yet exist. |
| `acceptance_criteria` | Supply observable criteria for the target deliverables. Upstream specialists are reviewed against their own assigned outputs. |
| `reuse` | Optional map of upstream skill name to `{"path":"…","approval_id":"APR-…" }`. The approval must apply to `sha256:<file digest>`. Inspect its scope and coverage for each substituted handoff before including it. |
| `capability_bindings` | Optionally map a skill name to a map of primary tool name to verified project capability ID. Use this for an existing project-wide capability whose recorded scope covers the specific operation. |
| `requirement_deliverables` | Map each canonical requirement ID to the deliverables it needs. The router finds their owners. The planner combines duplicate assignments, links the requirements to each producing task and adds prerequisites. For example, `{"FR-001":["Requirements specification","Creative alternatives"]}` selects work for the business analyst and creative director. Explicit targets may extend this selection. |
| `assignments` | Optional map keyed by canonical skill name. Use it to define role-specific objectives, records, inputs, configuration, prerequisites, review criteria and critical approvals. With neither targets nor requirement mappings, the assignment keys become the targets. Otherwise assignment keys must fall inside the selected dependency graph. |

For example, this work-order fragment gives the lighting artist a lighting-specific assignment. Substitute the actual IDs, scope and file paths from the project. The approval register's designated authority must sign for the exact candidate before this task can start.

```json
{
  "assignments": {
    "unreal-lighting-artist": {
      "objective": "Match the approved showroom lighting and capture the comparison on the target headset.",
      "records": {"requirements": ["NFR-003"], "assets": ["AST-008"], "visual_references": ["VIS-002"]},
      "inputs": ["projects/Example/art/lighting-brief.md"],
      "configuration_fields": ["targets", "constraints"],
      "after": ["unreal-environment-artist"],
      "acceptance_criteria": ["Comparison images show the same viewpoint as VIS-002."],
      "approval_gates": {"APR-009": "showroom-lighting-v2"}
    }
  }
}
```

Declare shared source files under the work order's `inputs`. The assignment's `inputs` selects from those paths. Its `records` object replaces the shared record selection for that role. Empty selections are valid. Omitted selectors inherit the brief's shared files and selected requirements and decisions. The default configuration includes target, input mode, offline operation, posture and constraints where present. Project-defined checks add to the required specialist outputs and target-level acceptance criteria. An `after` entry adds an upstream handoff to the graph. Approved equivalents may satisfy it.

Inspect a packet with `context SKILL` before issuing it. Scoped context determines what the orchestrator sends to the worker. Filesystem and MCP access control belong to the execution host.

The plan contains the selected dependency closure in handoff order, versioned roles, outputs and stage authorization keys. A changed work order, source file, selected requirement or decision, pinned source revision, project configuration or role contract produces a new run ID. Cross-run reuse requires explicit equivalent artifacts. New observations in other registers can be added while work proceeds.

Record actual owner authorization in the existing project approval register. The candidate ID printed in the plan authorizes one stage. The run ID can authorize the entire work order when the owner's scope covers it. Use the manifest's approved status, Project Owner or Product Owner authority, actual approver, approval date and evidence locator. The CLI reads that evidence. Release of a specific binary has a separate candidate key. Approval evidence belongs in the register even when work is carried out by an AI worker.

For a live tool such as Blender MCP or Unreal MCP, the technical lead records a successful target-project and operation check in the project's tool capability register. Set the status to `verified_available` and record the operation, project/editor, access scope and evidence. Use the candidate ID `<run ID>/<skill name>`, or explicitly select an existing verified project-wide record with a null candidate ID in the brief. A registry-listed alternative can satisfy the route when its verified operation covers the assignment. Missing tools appear in the blocked queue. Workspace input reads are verified directly. A specialist checks write access when authoring.

## Assign and execute

1. Read `status`. Choose a role in `ready_to_start`. Unrelated ready roles can run concurrently. Each successful claim locks the assignment to one worker and returns a JSON packet with the skill instructions, canonical sources, upstream outputs, tool routes and review criteria.
2. Run the claimed packet in the designated specialist session. The built-in `dispatch` adapter launches a fresh native Codex CLI process. It passes the packet on stdin, uses the configured tools and returns the final handoff. The default shell sandbox is read-only. Add `--workspace-write` for authorized local authoring. MCP permissions and actual editor connections are managed by the execution host. An existing Blender or Unreal session may also execute a claimed packet and submit through the same interface.
3. Save versioned output files under the project. Attach the specialist's structured handoff, files, captures or logs requested by its skill. Validate its output schema or run its role-specific validator where supplied. Update any shared assets, scenes, events and defects in their owning registers. For a linked register, update its source and review its revision pin.

```powershell
py -3.13 -m orchestration @job start vr-business-analyst --actor analyst-01
py -3.13 -m orchestration @job dispatch vr-business-analyst --actor analyst-01
```

The second command invokes the configured Codex provider. Use it only when that provider and the project's data scope are authorized. A failed dispatch returns the claim to the worker for retry. A hard interruption can be recovered with `reopen --reason`. Inspect the project for partial native edits before retrying. Codex's response is journaled and the work remains open until submitted.

## Inspect, correct and retest

A submission JSON contains the packet's `run_id`, `skill`, and numeric `attempt`. Its `outputs` object maps **every exact assigned output label** to an existing project file. Several labels may refer to distinct sections of one handoff. Include `candidate` with the package's repository-relative path for build, candidate QA and release tasks. The build's “Packaged build candidate” output must point to that same file. Use forward slashes in JSON paths.

```powershell
py -3.13 -m orchestration @job submit vr-business-analyst projects/Example/work/submission.json --actor analyst-01
py -3.13 -m orchestration @job review-packet vr-business-analyst
py -3.13 -m orchestration @job review vr-business-analyst projects/Example/work/review.json --actor reviewer-02
```

Use the current project's paths in place of the illustrative `projects/Example` paths. Give the review packet to an independent reviewer. The review JSON contains the exact `submission_sha256`, a verdict of `accept` or `reject`, and a `checks` object keyed by every acceptance check in the packet. For example, a single check entry may be:

```json
{
  "Requirement coverage": {
    "result": "fail",
    "observation": "The matrix omits the recovery path for FR-004.",
    "evidence": ["projects/Example/qa/coverage-attempt-1.md"]
  }
}
```

Use `pass`, `fail` or `blocked`. Each pass requires an observation and inspectable project evidence. A rejection needs at least one failed or blocked check and a top-level `corrective_action`. On rejection, the role returns to the ready queue with feedback. Its next claim increments the attempt. Use fresh paths for corrected deliverables and review evidence so earlier versions remain inspectable.

The journal rejects self-review across attempts, duplicate active claims, mismatched submissions and wrong-candidate QA. Accepted evidence is rechecked when dependent work advances. Use `reopen SKILL --actor ID --reason TEXT` to invalidate affected downstream work. Read `history` for the plan, actors, attempts, evidence hashes, findings and dispatch responses. Use `history --run RUN-ID` for an older recorded work order.

## Release and rollout

Target `vr-release-engineer` for a controlled release, or `vr-deployment-specialist` when authorized rollout is also in scope. The release graph schedules the packaged build before functional, visual, physical-device, performance and regression QA. It requires independent acceptance of each role's evidence against the same package path and SHA-256. Build and development workers cannot claim candidate QA in that run.

The release gate checks outstanding pre-release work, high and critical defects, changed evidence and the owner's approval of `<run ID>/release/<package SHA-256>`. Follow the key printed by `status`. An unknown defect severity also blocks release. When the gate clears, `release --actor ID` journals the authorized candidate and allows post-release tasks to start. The deployment specialist owns the actual rollout, smoke checks and rollback evidence. The CLI can complete a discovery-only or creative work order without labeling it an application release.

The identity and approval model assumes a trusted studio workspace. Operators supply real, stable identities, protect the canonical approval register and journal with repository and host permissions, and independently inspect reported evidence. File hashes detect changed bytes. Quality, hardware results and permission to distribute come from the responsible people and their evidence.

## Verify the layer

```powershell
py -3.13 -m unittest -v orchestration.test_workflow
py -3.13 skills/registry/validate.py
```

The tests use disposable projects, synthetic candidate bytes and a simulated Codex worker. They exercise the actual 79-role graph, project approvals, dependency reuse, scoped MCP eligibility, concurrent claims, correction and retest, evidence drift, candidate-specific QA and release-before-deployment ordering.
