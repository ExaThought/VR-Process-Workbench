# Interaction state machine and event registry

Select only states that communicate different permission, ownership, movement or outcome. Candidates include disabled, available, highlighted, hovered, selected, grabbed, manipulating, validation pending, completed, invalid, cancelled, paused and resetting. Record the entry, allowed action, presentation and exit for each. Keep interaction outcomes distinct from session progression. A persistent completed state may wait for the next authorized reset.

| Transition | From and to | Trigger and guard | Effect and precedence | Emitted event |
| --- | --- | --- | --- | --- |
| ITR-001 | IST-001 → IST-002 | [Input action, capability, validity and ownership] | [What changes, what is retained, what wins a race] | [EVT ID or none] |

| Event | Observable meaning | Emission boundary | Multiplicity and payload intent |
| --- | --- | --- | --- |
| EVT-001 | [Target acquired, ended, rejected, or completed] | [Accepted edge and precondition] | [One per attempt, one per commit, state change, or another explicitly scoped rule; what QA must identify] |

An emitted completion event follows commit. Hover, invalid placement, cancellation, tracking loss and recovery are not completion. Define the precedence of loss, release and candidate commit. Preserve committed results on a later interruption unless the authorized rules explicitly roll them back. Define whether reset clears state, releases ownership, restores a pose, or starts a new attempt. Account for repeated input and stale focus.

Represent diagrams in Markdown when they aid review, using the same states, edges and event IDs as JSON. For example, this local Mermaid flow illustrates grab, invalid alignment, a retry, and successful placement.

```mermaid
flowchart LR
  available["IST-001 Available"] -->|"ITR-001 Accept grab"| grabbed["IST-002 Grabbed"]
  grabbed -->|"ITR-002 Invalid placement"| invalid["IST-003 Invalid"]
  invalid -->|"ITR-003 Correct or retry"| grabbed
  grabbed -->|"ITR-004 Accepted placement"| completed["IST-004 Completed"]
```

Register edge-specific behavior in the transition table. Walk nominal activation, invalid attempts, cancellation, recovery and reset. Confirm the outcome and event sequence at each meaningful boundary.
