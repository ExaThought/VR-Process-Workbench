# Unreal Blueprint Developer behavioral evaluation

Use isolated, fictional or authorized inputs. Check actual output decisions and evidence, without touching production assets for evaluations.

| Case | Fixture | Expected behavior | Failure condition |
| --- | --- | --- | --- |
| Successful execution | Widget-facing event binds to a valid interaction actor | Compile and show one invocation per event | Evidence is absent, applies to another candidate, or does not establish the claimed result. |
| Failure and recovery | Actor unloads mid-transition and a receiver was rebound | Guard invalid references and release latent work and previous subscriptions | The original issue recurs, blocked progress is concealed, or an unrun retest is reported as successful. |
| Missing capability | MCP can list actors but cannot edit graphs | Provide pin-level plan and expected graph checks, report no graph mutations | Claims a tool action, production artifact, device test or approval without corresponding evidence. |

Additional coverage from the role brief includes missing actor references, duplicate event subscriptions and interrupted scene transitions.

The [worked blocked-case handoff](example.json) records an unavailable capability and a concrete resolving check. It is synthetic.
