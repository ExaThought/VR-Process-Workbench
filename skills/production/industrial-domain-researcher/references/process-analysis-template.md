# Process analysis

## Sequence register

Separate normal operation, assembly/disassembly, maintenance, and inspection as applicable. Identify the trigger, actor or system, entry and exit states, and the supplied conditions. Preserve original document step numbers in evidence even when handoff step IDs differ.

| Sequence / step IDs | Phase or action | Preconditions | Inputs | Transformation | Outputs | Next condition | Visibility | Supporting claims |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SEQ-001 / STP-001 | [Action] | [Starting state, conditions, or unknown] | [Material, signal, fluid, energy, or action] | [Physical or logical change] | [Result] | [Condition and next step or terminus] | [External, internal, mixed, or unknown, with viewpoint] | [CLM IDs] |

## Flow diagrams

Render one small diagram per key process or circuit in Markdown using Mermaid or a readable text flow. Match node and edge IDs to the JSON graph when delivering both formats. Distinguish physical connectivity, state transitions, and operator chronology. A static circuit path supplies no startup sequence. If an SOP states a conditional action without its place in the chronology, show the condition and action as a separate branch without an incoming sequence edge. Label branches and loop returns. If a path is only inferred or disputed, label the evidence status explicitly. Omit unestablished connections and describe the gap beside the diagram.

| From node or STP ID | To node or STP ID | Flow or transition | Condition | Claim IDs |
| --- | --- | --- | --- | --- |
| [ID] | [ID] | [Fluid, signal, motion, or sequence] | [State, event, or evidence limit] | [CLM IDs] |

## Cause and effect

| ID | Trigger or failure mode | Context | Affected components | Mechanism | Local effect | System effect or evidence | Claim IDs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CAU-001 | [Cause or observed symptom] | [Mode and boundaries] | [CMP IDs] | [Supported mechanism or unknown] | [Effect] | [Outcome or confirmation need] | [CLM IDs] |

Failure modes are distinct from symptoms and possible causes. Preserve which direction of causality is evidenced. A static connection belongs in the function matrix or circuit diagram. Enter a cause-and-effect row only when the evidence supports an event or condition and a relevant effect, with the mechanism labeled unknown if needed. Identify observable indicators, system consequences, and approved responses if documented. Show missing diagnostic thresholds, return paths, or timing as gaps.
