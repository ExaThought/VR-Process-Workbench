# Proof-of-concept specification

Use a small experiment that can change a decision. A recommendation specifies the test and evidence to collect. Run a test only when authorized and equipped, and record actual observations separately from expected results.

| Field | Content |
| --- | --- |
| ID and question | POC-001 and linked RSQ, RES, TGT, or GAP IDs |
| Hypothesis and decision | Concrete expected behavior and how success, failure, or inconclusive evidence would change the recommendation |
| Test environment | Physical device, OS and runtime, engine/plugin versions, release or representative build configuration, graphics settings and profiling tools |
| Fixture and baseline | Smallest representative scene, assets, content complexity, and comparison case; match unrelated settings |
| Variables and procedure | Specific changes, normal and edge scenarios, repeat count or run duration, and controlled conditions |
| Metrics and artifacts | Behavior, frame-time summaries or traces, CPU/GPU timing, memory, dropped frames, temperatures or sustained behavior where relevant; record toolkit and measurement conditions |
| Acceptance | Evidence-backed criteria and their source. Use defined when all are known, partial when some are known, or pending when none are known. Record any agreed functional checks and leave missing thresholds open. Use relative baseline measurements for metrics without thresholds |
| Validation status | Proposed, in progress, completed, or blocked, with observed results or blocker and evidence |

Tailor the measurements. For tracking, record occlusion, reacquisition, interaction success and input mode transitions. For rendering or simulation, hold view, content and refresh target steady, account for thermal behavior on standalone devices, and capture fidelity or interaction limits as well as timing. Link any actual result to the exact app build, test conditions, device and raw artifact. Preserve inconclusive results.
