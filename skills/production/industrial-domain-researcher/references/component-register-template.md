# Component register and function matrix

Assign a stable `CMP` ID. Record exact source terminology and disambiguate instance or orientation if part numbers repeat. Use `SYS` IDs for parent nodes and `CLM` IDs for factual fields.

| Component ID | Name | Parent | Physical location | Function | Mechanical or electrical behavior | Movement and states | Material | References | Confidence and basis |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CMP-001 | [OEM name and drawing tag] | [SYS ID] | [Position and reference frame or unknown] | [Function] | [Transfers, senses, moves, controls, or supports] | [Static, moving, modes, or unknown] | [Verified grade or class, or unknown] | [CLM IDs and resolvable SRC locators] | [Level and basis] |

Use the matrix to link components and functions explicitly, including direction and interface. Records for the same component can cover different modes.

| From | To or affected component | Relationship | Condition or state | Result or function | Claim IDs |
| --- | --- | --- | --- | --- | --- |
| CMP-001 | [CMP ID] | [Mechanical, structural, fluid, electrical, control, or material] | [Mode] | [Supported effect] | [CLM IDs] |

Record unknown attributes explicitly. Do not infer material from finish, scale from a photo without a reliable datum, or movement from an exploded pose. If identification is only inferred, attach the claim and its status to the name or affected attribute. Use a named external interface with a claim if no in-product component can be identified.
