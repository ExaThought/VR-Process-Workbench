# Gameplay mechanic specification

Use one stable `MEC` ID for a player-facing rule set with a verifiable outcome. Split independently testable mechanics. State the action in intent language such as “select the component to reveal its role.” Leave gesture tolerances, hit targets, exact physical mappings, and control specifications to Interaction Design.

| Field | What to record |
| --- | --- |
| ID, name and trace | MEC-001, upstream source-qualified requirement IDs, and linked outcome IDs. |
| Player objective and purpose | What the visitor is trying to accomplish and what it teaches or communicates. |
| Action and required objects | Intent, objects and relevant upstream component IDs, and input capability dependencies. |
| Preconditions and challenge | What must already be true, what makes the activity meaningful, and assistance or difficulty boundaries. |
| Rules and valid completion | Allowed behavior, constraints, observable success, and applicable SOP or source locator. |
| Invalid actions and failure | Incorrect, unsafe, out-of-order, or unsupported behavior when relevant. Distinguish mistakes, tracking loss and system faults. |
| Hesitation, retry and recovery | When to offer help, what state is retained, and whether a retry resets, invalidates or continues the attempt. |
| Feedback and progression | FDB IDs for observable feedback and the condition that establishes progression. |
| Estimated duration | TIM IDs covering action and choice, plus any applicable recovery. |
| Technical dependencies and accessibility | Known limitations, POC owners, alternative cues, reach or motion concerns and objective-equivalent assistance. |
| Acceptance criteria | AC IDs with setup, action or observation, and a verifiable response. Include important invalid or interrupted cases. |

Create mechanics as proposed designs unless there is explicit approval for the specified version and scope. Preserve a verified behavior as a rule only within its applicable context. Mark missing prerequisites and unanswered questions as gates. Record observation in a loop or progression entry when there is no meaningful player input.
