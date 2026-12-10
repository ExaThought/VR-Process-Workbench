# Technology and compatibility matrices

## Researched approaches

| Research ID | Problem and question | Technique | Supported targets and versions | Dependencies | Expected benefits | Limitations | Performance implications | Evidence | Validation status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RES-001 | [Problem, RSQ IDs] | [Method] | [Scoped platforms and versions, with IDs] | [SDK, renderer, APIs, assets, tooling] | [Reason it might help] | [Applicable conditions] | [Measured or qualitative impact] | [EVD IDs to dates and sources] | [Status] |

Compare like-for-like workloads and target criteria. Include fallback behavior, integration and authoring cost, fidelity, distribution and licensing constraints, and on-device validation when they change the comparison. Label directional costs as hypotheses. Compare measured values only when measurement methods and workloads are known and differences are explained.

Use `documented` for an explicitly supported capability relevant to the approach, `observed` for a bounded actual result, `proposed` for a method that still needs validation, `conflicting` for credible incompatible findings, and `unverified` for insufficient evidence. A candidate assembled from documented features can remain proposed. State the scope of a documented or observed result.

## Hardware and software compatibility

| ID | Approach and target | Component and version | Status | Condition, gap, or prerequisite | Evidence |
| --- | --- | --- | --- | --- | --- |
| CMP-001 | [RES and TGT IDs] | [Engine, runtime, graphics path, plugin, device, or deployment] | [supported, conditional, unsupported, or unknown] | [Scope or gap] | [EVD IDs] |

Mark a feature as supported only for the evidence-backed configuration. Use conditional when applicable evidence verifies support subject to named conditions. A plausible prerequisite still awaiting verification is an unknown, even if authoring is documented or a nearby engine version supports playback. Base unsupported on an explicit exclusion or verified incompatibility within the same scope.
