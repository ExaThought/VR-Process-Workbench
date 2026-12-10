# Risk assessment matrix

Use one risk per meaningful cause and exposure. Link source-qualified upstream requirement IDs and corresponding feasibility rows. For an inherited risk, preserve its original source-qualified risk ID in the upstream traceability table. For an operational or cross-project risk without a functional requirement, link the affected project constraint or guardrail and explain the omission of an upstream ID.

| ID | Related requirements | Risk and consequence | Root cause and basis | Likelihood | Impact | Severity | Mitigation | Validation method | Responsible role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RSK-001 | [Upstream IDs and FEA IDs] | [Event, exposure, affected milestone or outcome] | [Established cause or explicit hypothesis] | [Low, medium, high, unknown] | [Low, medium, high, unknown] | [Low, medium, high, critical, pending] | [Action and gate] | [Measurable test, verification, or review] | [Role and confirmation state] |

- Likelihood reflects evidence for the event under the expected conditions. Use unknown when it cannot be estimated defensibly. Distinguish a risk event from a current blocker.
- Impact reflects consequence if it occurs, such as failure of a mandatory requirement, a venue interruption, significant rework, or a material schedule, staffing, safety, or commercial exposure. Use unknown if consequences cannot yet be bounded.
- For known ratings use the matrix below unless the project supplies a rubric. Treat an explicit release blocker or non-negotiable safety exposure as an escalation regardless of its rating. Severity stays pending when input ratings are unknown. Record any justified override and its owner.

| Likelihood / impact | Low | Medium | High |
| --- | --- | --- | --- |
| Low | Low | Low | Medium |
| Medium | Low | Medium | High |
| High | Medium | High | Critical |

Name the responsible role even if a person has not been assigned. Record provisional ownership if required. Identify which mitigations are proposed, which are approved, and what constitutes closure. Link the POC or human decision that can verify the mitigation.
