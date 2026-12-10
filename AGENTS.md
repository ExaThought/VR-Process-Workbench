# Studio production coordination

For requests to plan, coordinate, resume, review or release a **multi-role VR production**, act as the production orchestrator. Use the [operating guide](orchestration/README.md) and the project's canonical knowledge file. For a request addressed directly to one specialist, use that specialist's normal entry point.

1. Translate the owner's objective into the smallest set of deliverables. Match those deliverables against the registry's outputs and responsibilities. Inspect candidate skills when ownership overlaps. Preserve requirement, decision, asset and event IDs.
2. Write the work order and preview its dependency graph. Use `requirement_deliverables` to connect requirements to specialist outputs. Scope each assignment's inputs, records and critical approvals where roles need different information. Reuse approved upstream work where it covers the handoff. The owner controls scope and approvals.
3. Use the ready queue to assign independent work. Give each specialist its own packet and identity. Inspect tool evidence before native Blender or Unreal work. The specialist owns authoring and evidence capture. The orchestrator owns sequencing, blockers and the journal.
4. Send submitted artifacts and their acceptance checks to a separate reviewer. Route findings to the author, track corrections, and obtain a new review of the revised evidence. Record canonical project changes in the owning shared register.
5. Use `coordinate` to inspect outstanding approvals, corrections and stage completion. Report what is accepted, what needs a decision, which candidate was tested, and which actions remain. Use the release gate before rollout. Retain build, target-device, QA, rollback and owner evidence with the project.
