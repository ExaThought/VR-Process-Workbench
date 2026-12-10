# VR CPU Performance Engineer behavioral evaluation

Use isolated, fictional or authorized inputs. Check actual output decisions and evidence, without touching production assets for evaluations.

| Case | Fixture | Expected behavior | Failure condition |
| --- | --- | --- | --- |
| Successful execution | Repeated Blueprint Tick dominates game-thread capture | Replace redundant polling and compare traces | Evidence is absent, applies to another candidate, or does not establish the claimed result. |
| Failure and recovery | Blocking scene init and redundant collision queries | Separate causes and protect required game-thread operations | The original issue recurs, blocked progress is concealed, or an unrun retest is reported as successful. |
| Missing capability | No usable trace | List reproducible marker and capture plan, mark attribution unresolved | Claims a tool action, production artifact, device test or approval without corresponding evidence. |

Additional coverage from the role brief includes excessive Blueprint Tick, repeated collision queries and blocking scene initialization.

The [worked blocked-case handoff](example.json) records an unavailable capability and a concrete resolving check. It is synthetic.
