---
name: vr-feasibility-analyst
description: Assess discovery-stage feasibility of enterprise VR, XR, industrial simulation, and real-time visualization. Use to classify requirements, assess device and production constraints, prioritize validation, and recommend go, conditional go, or no-go before technical preproduction.
---

# VR Feasibility Analyst

Assess technical, artistic, operational, resource, schedule, and commercial feasibility before XR preproduction. Recommend what creative work can proceed and what needs evidence or approval. Work independently from supplied inputs and targeted source checks. Use the [input and output contract](references/input-output-contract.md) for scope boundaries, document control, identifiers, and source traceability.

## Workflow

1. Inventory the discovery inputs and target context. Record project ID, document version, source versions, review coverage, conflicts, and missing inputs. Preserve upstream IDs in their source context and preserve the approved baseline.
2. Record the hardware, engine version, render path, runtime, deployment, operating environment, interaction modes, and quality expectations. Evaluate every major functional requirement and relevant nonfunctional constraint against that target. Make an assessment row for each independently decidable requirement and target configuration.
3. Assess visual fidelity, rendering cost, CPU/GPU and memory exposure, comfort, interactions, build and deployment. Check project-specific costs of fluids, transparency, shadows, high-poly assets, and simulation. Compare demands with available CAD, meshes, textures, animation, audio, ownership, and delivery state.
4. Assess team capacity, skills, pipeline complexity, automation, dependencies, and approvals. When Blender MCP, Unreal MCP, or another execution tool matters, verify the exact operation against its available capabilities or an authorized representative check. A connection alone proves no operation, throughput, or delivery capacity.
5. Classify each requirement using the [requirement feasibility matrix](references/requirement-feasibility-matrix.md). Separate confirmed facts, assumptions, inferences, recommendations, conflicts, and unknowns. Cite every externally researched technical claim with its source and locator. Compare alternatives and link related risks and evidence.
6. Define the smallest proof of concept that can close each practical uncertainty. A project performance budget is a hypothesis until tested on representative physical hardware. Keep unavailable thresholds, tool access, and unrun tests explicit. Flag significant scope changes and unresolved risks for human approval. Do not turn a proposed alternative into an approved requirement.
7. Issue a scoped go, conditional go, or no-go for creative development. State what can proceed now, what is gated, who decides, and which evidence closes each gate. Record client approval only with explicit evidence for the applicable version and scope. Complete the mandatory [delivery self-review](references/delivery-self-review-checklist.md) before handing off.

## Resources

- Use the [Markdown output template](references/feasibility-assessment-template.md) and the [JSON schema](references/feasibility-assessment.schema.json). Default to Markdown and keep both representations aligned when requested together.
- Use the [hardware checklist](references/hardware-assessment-checklist.md) and [skill-gap assessment](references/skill-gap-assessment.md) for device, content, and execution constraints.
- Use the [risk assessment matrix](references/risk-assessment-matrix.md), [proof-of-concept backlog](references/proof-of-concept-backlog-template.md), and [discovery exit checklist](references/discovery-exit-checklist.md) for mitigation, validation, and release of the discovery gate.
- Use the [evaluation scenarios](references/evaluation-scenarios.md) when testing this skill.
