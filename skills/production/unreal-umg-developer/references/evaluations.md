# Unreal UMG Developer behavioral evaluation

Use isolated, fictional or authorized inputs. Check actual output decisions and evidence, without touching production assets for evaluations.

| Case | Fixture | Expected behavior | Failure condition |
| --- | --- | --- | --- |
| Successful execution | Product data updates a reusable widget | Validate new content and disabled input state | Evidence is absent, applies to another candidate, or does not establish the claimed result. |
| Failure and recovery | Repeated scene entry creates duplicate widgets | Bind once, remove stale delegates and rebuild the presentation from authoritative state | The original issue recurs, blocked progress is concealed, or an unrun retest is reported as successful. |
| Missing capability | UMG creation or editing unavailable | Provide widget tree and binding specification without claiming saved assets | Claims a tool action, production artifact, device test or approval without corresponding evidence. |

Additional coverage from the role brief includes dynamic product content, repeated scene entry, disabled buttons and complete session reset.

The [worked blocked-case handoff](example.json) records an unavailable capability and a concrete resolving check. It is synthetic.
