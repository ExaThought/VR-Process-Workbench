# Input and output contract

## Inputs

Accept a feasibility question plus a concept, requirement, or other project artifact that describes an outcome. A user message can supply either. Accept Markdown, JSON, source documents, links, asset inventories, and test records. A full upstream discovery package is optional. Assess the supported portion of an incomplete brief and name the gaps that block a conclusion.

| Input | Record when available |
| --- | --- |
| Project and request | Client-supplied project ID, objective, intended decision and authority, scope, constraints and preferred output format. Mark an unassigned project ID unknown. |
| Baseline | Requirements, concept, approval evidence, component or asset references, applicable version and section, and discrepancies between sources. |
| Supporting evidence | Domain findings, technical research, market benchmarks, observed results and assumptions, each with provenance and applicability. |
| Delivery context | Hardware and software tuple, venue, visual targets, assets, rights, budget, schedule, team, and tooling evidence. |

Give each consulted input or source a local `SRC` ID. In its register include title, original document ID when supplied, exact version, date, issuer, URL or artifact, review status and coverage. Record inputs explicitly requested, expected by the brief, or referenced but unavailable. Specify whether a source was reviewed, partial or unavailable. Record why it was inaccessible or unreviewed and what it prevents. Preserve unknown versions rather than inferring them from dates or filenames.

The skill owns the feasibility decision support, risk assessment, and validation plan. Use requirements, domain research, technical and market evidence as supplied. Targeted evidence checks can resolve feasibility gaps. Keep elicitation and approval of new requirements, industrial process authoring, broad research or benchmarking, creative design, implementation, and detailed production planning with their respective owners. Apply this skill directly without invoking other specialist skills or creating an orchestration workflow.

## Identifiers and traceability

Keep every relevant upstream identifier exactly as issued, including case and punctuation. Register it with the local source ID, original ID, kind, title, and available locator. Use the pair `(source_id, upstream_id)` as identity. Render it in Markdown as `SRC-001 / FR-007` and in JSON as `{"source_id":"SRC-001","upstream_id":"FR-007"}`. Two source documents or revisions can both contain `FR-007`. Retain both and compare their content before asserting equivalence. If the same source uses an ID for different entries, keep one ambiguous register entry for the pair, cite the competing locations in a conflict record, and flag decisions that depend on it.

Local IDs identify artifacts introduced by the assessment. Keep existing local IDs stable across revisions. When assigning new IDs, skip IDs already used locally, retired IDs, and exact incoming IDs in the same project. If a later source uses an already-issued local ID, keep both and use the source-qualified form for the upstream entry. An assessment row is a separate record from the upstream requirement it evaluates.

| Record | Local ID prefix and linkage |
| --- | --- |
| Input, target, requirement assessment, evidence/research finding | `SRC`, `TGT`, `FEA`, `EVD`. Preserve existing requirement IDs with source-qualified links. A requirement without an upstream ID uses the local `FEA` and citation. |
| Assumption and unresolved question | `ASN`, `QST`. Keep upstream assumption and question IDs in source-qualified links. |
| Component and reference | Preserve source-qualified IDs when present. Use `CMP` or `REF` only for locally registered items without upstream IDs. |
| Assessment area, capability, dependency, risk, option, proof of concept, scope, gate | `ASM`, `CAP`, `DEP`, `RSK`, `ALT`, `POC`, `SCP`, `GAT`. Link inherited risk IDs and other originating records without rewriting them. |

Use at least three digits for local IDs. For all upstream kinds, use the traceability table to link a local record to its upstream items. Additionally, record source-qualified requirement links in the requirement and risk registers. A reference or component with an upstream ID remains in the upstream item register, even if it has no local counterpart.

## Evidence and approval

Use confirmed fact for a supported claim within stated conditions. Record whether the basis is documented, measured, or reported. For a reported result, the fact may be that a named source reported it. State what the source establishes and keep the underlying outcome unverified when evidence is insufficient. Classify assumptions as premises awaiting confirmation, inferences as reasoned conclusions, recommendations as proposals, and unknowns as missing evidence. Preserve conflicting positions separately. Report unverified assumptions and their decision impact in the assumption register. Record substantive unresolved questions with an owner or responsible role and the evidence needed.

Give each externally researched technical claim an evidence ID and direct source citation. Include the document or page title, issuing body, relevant version, direct URL where available, and precise page, section, table, figure, timestamp, or other locator. Record access date and target applicability. If an external source is inaccessible, record the attempted URL, what could not be inspected, and the decision affected. Keep the corresponding claim unknown unless independent applicable evidence supports it.

Track document review, client approval of the report, approval of the discovery decision, and baseline or scope approvals independently. Record client approval of the report only when the actual approval establishes the approver, exact report version and scope, with a traceable source. An approved upstream requirement, internal review, proposed decision or silence grants no client approval of the report.

Use draft before the mandatory checklist is complete, self-reviewed after completing it, and reviewed when a separate documented review covers the current report. State which revision or scope the review covered.

## Outputs

Produce the assessment described by the [Markdown template](feasibility-assessment-template.md) and [JSON Schema](feasibility-assessment.schema.json), including document control, source register, project and target context, requirement matrix, evidence, assumptions, unresolved questions, risks, alternatives, validation backlog, and scoped discovery recommendation. Default to Markdown and provide JSON when requested. Use the template's reader-facing headings and group evidence and decisions into readable sections. Include project ID, report version, report review status, client approval status, and input versions and review status in each representation, including brief or partial assessments. Use a literal “Unknown” in Markdown and null in JSON where the contract allows unknown scalars. Keep empty registers and explain material gaps.

The JSON contract version is separate from the report version. Version 2 replaces bare requirement IDs and free-text assumptions with source-qualified links and identified records. Existing version 1 reports remain historical records. Preserve source and local IDs when revising an older assessment, and verify source associations before upgrading the report format.
