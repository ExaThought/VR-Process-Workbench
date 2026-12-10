# Recovery flow matrix

| Situation | Detection and precedence | Immediate state change | Retained state | Resume, exit, and owner |
| --- | --- | --- | --- | --- |
| Idle or hesitation | [Which clock and start event] | [Hint, wait, or assisted route] | [Completed prerequisites] | [Cancellation and safe exit] |
| Invalid or early action | [Action and failed condition] | [Contextual correction or pause] | [Prior accepted progress] | [Retry and no false completion] |
| Tracking loss | [Supported event or facilitator procedure] | [Suppress affected input, enter safe state] | [State, timers, attempt disposition] | [Reacquire, orient, confirm resume or exit without missing input] |
| Interruption and resume | [Headset removal, pause, staff event] | [Appropriate pause] | [Authorized checkpoint and playback state] | [Resume only after readiness; otherwise restart or exit] |
| Early exit | [User, staff or operational trigger] | [Handoff and incomplete disposition] | [Required records as authorized] | [Reset trigger and operator confirmation] |

For each applicable case, name affected states, outgoing transitions, and timing or narrator precedence. Keep progress and headset-session state separate from scoring or learner results. Where platform event support or a technical fault policy is unknown, document the required behavior and verify feasibility. A restricted interaction stays restricted during pause and recovery. Do not make the exit path depend on the unavailable input that caused the failure.
