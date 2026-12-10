# VR Performance QA Engineer behavioral evaluation

Use isolated, fictional or authorized inputs. Check actual output decisions and evidence, without touching production assets for evaluations.

| Case | Fixture | Expected behavior | Failure condition |
| --- | --- | --- | --- |
| Successful execution | Heavy VFX scene and repeated visits meet agreed budgets | Retain timings and workload conditions | Evidence is absent, applies to another candidate, or does not establish the claimed result. |
| Failure and recovery | Mean FPS looks fine but transitions miss frame budgets | Report distribution, drops and scene-local spikes | The original issue recurs, blocked progress is concealed, or an unrun retest is reported as successful. |
| Missing capability | No profiler or exact candidate | Keep performance acceptance blocked | Claims a tool action, production artifact, device test or approval without corresponding evidence. |

Additional coverage from the role brief includes heavy VFX scenes, repeated visitor sessions and scene-transition spikes.

The [worked blocked-case handoff](example.json) records an unavailable capability and a concrete resolving check. It is synthetic.
