# Traceability and dependency matrix templates

Use IDs from the specification registers. An evidence cell points to a source ID and a locator so another reviewer can find the original statement, even after sorting or export.

## Requirements traceability matrix

| Requirement ID | Evidence references | Objective IDs | Acceptance IDs | Related decision IDs | Coverage or gap |
| --- | --- | --- | --- | --- | --- |
| FR-001 | SRC-001 §[step] | OBJ-001 | AC-001 | DEC-001 | [What is covered and what is pending] |

Create one row per requirement, including candidates and exclusions expressed as requirements. Ensure evidence, objective, and acceptance columns agree with the requirement register. Every acceptance criterion points back to its requirement. Check reverse coverage from each confirmed objective to its requirements and from each applicable source obligation to its disposition. Explain missing links in the coverage column.

## Requirement dependency matrix

| Dependency ID | Dependent requirement IDs | Predecessor IDs | External prerequisite | Relationship | Owner | Status | Impact if unavailable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DEP-001 | FR-001 | FR-002 | [Asset, approval, site, or service if relevant] | [Requires, validated by, or blocked by] | [Role or pending] | [open, satisfied, or blocked] | [Impact] |

The direction is from dependent requirement to prerequisite. Record an internal predecessor ID or a named external prerequisite. Check for cycles, missing owners where ownership matters, and scope or schedule impacts. Use the decision register to track unresolved conflicts rather than presenting competing statements as prerequisites of each other.
