# Technical research report template

## Research brief and target

Record report date, audience, purpose, scope, upstream inputs, and research cutoff. Identify what is in scope and which conclusions would change a decision. Give each exact target environment a `TGT` ID. Use separate target rows for standalone builds, PCVR, editor, and other modes when they are relevant.

| Target | Engine and version | Device | Runtime, SDK, and OS | Renderer and graphics API | Deployment and conditions |
| --- | --- | --- | --- | --- | --- |
| TGT-001 | [Version or unknown] | [Exact model] | [Versions or unknown] | [Path, graphics API, XR mode] | [Standalone/PCVR, build type, distribution] |

## Technical research questions

| ID | Technical question | Decision informed | Targets |
| --- | --- | --- | --- |
| RSQ-001 | [Answerable question] | [What depends on it] | [TGT IDs] |

## Technology reference library

Use the [evidence register](technical-evidence-register.md). Capture the primary documentation alongside release notes, hardware support pages, sample projects, datasets, and papers that materially inform the report. Group the official sources so downstream readers can locate them. Link directly to the relevant version and section where possible.

## Compatibility and approach comparison

Use the [comparison matrix](technology-comparison-matrix-template.md) and the [compatibility checklist](engine-compatibility-checklist.md). Give different runtime or render configurations separate compatibility rows. Each researched approach includes the problem, technique, supported platforms and software versions, dependencies, benefits, limitations, performance implications, evidence with publication date or stated absence, and validation status.

## Asset and plugin availability

| ID | Resource and version | Type and publisher | Availability and acquisition | Code and content terms | Restrictions or unknowns | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| AST-001 | [Name and version] | [Plugin, dataset, sample, or asset] | [Verified public, gated, unavailable, or unknown] | [Publisher's terms by scope] | [Usage, distribution, derivative, attribution, or review gap] | [EVD IDs] |

No candidates found and unavailable evidence are distinct outcomes. Identify which topics were searched and what could not be established. Preserve the difference between source-code, sample-asset, and third-party terms.

## Technical limitations and risks

| ID | Limitation and triggering condition | Affected targets and approaches | Evidence |
| --- | --- | --- | --- |
| LIM-001 | [Documented restriction or observed condition] | [IDs] | [EVD IDs] |

| ID | Risk and impact | Evidence or assumption | What would reduce uncertainty |
| --- | --- | --- | --- |
| RSK-001 | [Consequence and when it occurs] | [EVD IDs or explicit assumption] | [POC ID, check, or decision dependency] |

## Proof-of-concept recommendations

Use the [proof-of-concept specification](proof-of-concept-specification-template.md). Tie each recommendation to a research question, candidate, and target. Report planned work separately from completed tests.

## Unresolved questions and handoff

| ID | Open question | Why it matters | Evidence or answer needed | Owner if known |
| --- | --- | --- | --- | --- |
| GAP-001 | [Unknown, conflict, or unavailable source] | [Affected IDs and consequence] | [Specific next evidence] | [Role or unknown] |

State what the evidence supports, where options differ, and what still requires validation. Preserve stable IDs and trace back to upstream requirements where available. In JSON, use null for unknown scalar fields where allowed and an empty array for missing records or links. Explain material omissions and unsupported target assumptions in the report.
