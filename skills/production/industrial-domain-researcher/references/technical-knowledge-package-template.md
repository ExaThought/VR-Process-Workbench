# Technical knowledge package template

Identify the project and package revision. Include each section below and state material evidence gaps. Best available evidence may support some sections while others await review. Use stable IDs with at least three digits.

## Product overview and working principle

Record OEM, product, model, variant, serial applicability, revision, and operating configuration where established. Summarize the purpose, boundaries, and primary working principle. Link each substantive statement to a claim. Use context or scope notes to distinguish general principles from product-specific statements.

## Source and claim registers

| Source ID | Title and type | Issuer and revision | Applicability | Review coverage | Reference |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | [Title and type] | [Issuer, edition/date] | [Model, serial, configuration, or general] | [Reviewed, partial, or unreviewed and locator scope] | [File, drawing, or direct URL if available] |

| Claim ID | Statement or unknown | Applicability and conditions | Status | Confidence | Evidence and reasoning |
| --- | --- | --- | --- | --- | --- |
| CLM-001 | [Technical finding] | [Target, general, other model, or unresolved] | [verified, inferred, disputed, or unknown] | [high, medium, low, or unassessed] | [SRC ID and exact locator, plus inference basis or evidence needed] |

Use one claim per independent factual assertion or clearly scoped uncertainty. Evidence records include the locator and its relationship to the claim, such as supports, contradicts, context, or limitation. Record each disputed position explicitly so the original alternatives remain intelligible. For an unknown claim, evidence may be empty if no relevant source exists, with a reason in the claim. For other statuses, cite the applicable evidence or the basis for the inference or dispute. Label any general or other-variant claim before using it to contextualize the target.

## Architecture and components

Use the [system hierarchy](industrial-system-decomposition.md) and the [component register and function matrix](component-register-template.md). Show the hierarchy as a readable tree or table and map component interfaces. Cite attributes individually through claim links. A grouped reference suffices only when the source clearly supports every attribute in that group.

## Process diagrams and sequences

Use the [process analysis template](process-analysis-template.md). Include normal operation, maintenance, and inspection. Add assembly or disassembly when in scope. Link each flow node and edge to the relevant claims or sequence steps. If documentation cannot support a flow, describe which links need verification.

## Cause, effect, failures, and safety

Use the process template for the cause-and-effect matrix. Give failure modes `FLR` IDs and record mode, indicator, consequence, affected components, and documented response if any. Give safety findings `SAF` IDs and record hazard or condition, documented control or procedure, and its scope. Link claim IDs and identify gaps affecting use. Use the [SOP checklist](sop-interpretation-checklist.md) where applicable.

## Technical glossary

| Term ID | Term as used by source | Definition and local meaning | Claim IDs |
| --- | --- | --- | --- |
| TRM-001 | [OEM term, abbreviation, or alias] | [Definition with mode, jurisdiction, or domain if relevant] | [CLM IDs] |

## Visualization opportunities

| Opportunity ID | Teaching subject | Representation | Visibility or fidelity limit | Evidence and review |
| --- | --- | --- | --- | --- |
| VIS-001 | [Process or component] | [External observation, cutaway, exploded view, flow overlay, or scientific visualization] | [What's visible, what is schematic, and what remains unknown] | [CLM IDs and needed review] |

## Technical uncertainties, missing information, and handoff

| Gap ID | Issue or competing positions | Claim IDs | Impact | Evidence needed and owner |
| --- | --- | --- | --- | --- |
| GAP-001 | [Unknown, dispute, or unverified configuration] | [CLM IDs] | [What depends on resolution] | [Specific artifact, confirmation, or qualified reviewer] |

State what is usable for production, what requires review, and what work depends on missing evidence. For JSON, use `null` for unknown scalar slots and empty arrays for unavailable records, with a corresponding gap or handoff note if the omission is material. Use structured adjacency lists for process diagrams. Render both formats from the same facts, IDs, statuses, and evidence.
