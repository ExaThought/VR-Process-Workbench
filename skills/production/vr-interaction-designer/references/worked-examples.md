# Worked interaction examples and evaluation scenarios

Each example uses a fictional project, a limited source excerpt and its own ID namespace. These are virtual behavior specifications. Use the scenarios as test inputs and compare resulting state ownership, acceptance, engineering boundaries and event behavior with the expected outcomes here.

## A. Pick up an oil container and pour

**Input.** SRC-001 / MEC-04 describes picking up the permitted container and filling a simulated receiver to a reviewable scenario state. The source provides no real fluid behavior, flow rate, fill quantity, tilt threshold or operational procedure. Controller grasp is documented in SRC-002 for the fixture only.

| Contract | Action and object interface | Completion and events |
| --- | --- | --- |
| INT-001 Acquire container | Use INP-001 with OBJ-001, grip on the indicated handle, and acquire only when the object is available. Preserve the initial asset pose and identify the grip frame. | Accepted grab changes Available to Grabbed and emits EVT-001 Ownership acquired once for that acquisition. |
| INT-002 Simulated pour | With ownership, bring the virtual outlet into the receiver relationship and orient the container to initiate the approved simulation. OBJ-002 identifies a receiving region and an alignment frame. Exact limits are open. | Grabbed → Manipulating → Validation pending → Completed. Emit EVT-002 Fill committed only when the agreed scenario completion predicate passes. A proximity cue provides alignment guidance. |

If angle or alignment is invalid, suspend the effect and expose the needed relationship with a spatial cue. Early release stops the effect and cannot mark completion. The asset must expose grip, outlet and receiving reference points, contact boundaries, and a reviewable restore pose. Retaining partial simulated fill is an open gameplay decision. Reset to the approved start condition or keep the dependent flow gated. Use a stable fill-state cue and optional audio for progress. Duration, tactile capability, geometry and performance remain open.

- **AC-001 positive.** Acquire one eligible object, achieve the approved receiver relationship and satisfy the simulated predicate. Verify separate acquisition and one fill commit, with visible confirmation.
- **AC-002 negative.** Release mid-pour or move outside the receiver before the predicate. Verify effect stops, no fill commit occurs, and the user can recover or exit.
- **Failure conditions.** Inventing quantities or flow physics, committing on grip release, or merging pickup and fill outcome events.

## B. Install and tighten a mechanical component

**Input.** SRC-001 / FR-08 requires correct virtual seating before a simulated tightening action. SRC-002 / CMP-22 identifies the part and mounting datum. The excerpt provides no clearance, torque, angular travel or pass criterion for actual fastening.

| Contract | Spatial interface and sequence | State and event boundary |
| --- | --- | --- |
| INT-001 Virtual seating | Hold OBJ-001 by the indicated region. Align its local datum to the mount anchor. A candidate cue may appear near the anchor but attachment needs an eligible orientation and confirmed placement. | Available → Grabbed → Validation pending → Completed. EVT-001 Seating committed identifies the eligible part and mount once. Invalid alignment returns to an owned correction state. |
| INT-002 Simulated tightening | Require EVT-001 or equivalent committed seating state. Expose the approved manipulation affordance for OBJ-002 and its local rotation axis. | Enable manipulation only after seating. Keep tightening completion and any independent EVT-002 gated pending a domain-approved simulated predicate. |

Keep geometry, units, collision purpose and approved attachment representation separate. If the part is released unseated, use the agreed restore or regrasp state without unlocking tightening. Use distinct candidate and confirmed seating cues with readable form and optional sound. The domain owner approves seat conditions and any modeled limit. Proposed tolerances need representative prototype review. No physical instruction, torque value or credential follows from the simulation.

- **AC-001 positive.** Show confirmed virtual seating, then allow the tightening affordance. Confirm one seating event and correct dependency ordering.
- **AC-002 negative.** Attempt tightening while the part is visibly near the anchor but unseated. Tightening remains disabled and no fastening completion occurs.
- **Failure conditions.** Unlocking on proximity, inventing torque or rotation values, or treating a simulated result as proof of real fastening.

## C. Select equipment from hands-only world-space UI

**Input.** SRC-001 / FR-21 requires hands-only selection, SRC-002 / MEC-04 selects one available labeled tile, and SRC-003 / STATE-07 defines the eligibility window. Hover is preview. The target advertises generic hands support, while gesture recognition, runtime and output channels are unverified.

**INT-001** selects OBJ-001 using proposed INP-001, a fresh intentional confirmation on the currently eligible tile after input readiness. Position the label and preview affordance independently of exact screen dimensions. Test both hands, seated reach, focus change and hand re-entry. Treat a confirmation pose present as tracking begins as ineligible until the confirm input returns to neutral and a new intent is observed.

| From → To | Trigger and guard | Effect and event |
| --- | --- | --- |
| Available → Hovered | Eligible tile under stable focus | Preview label emphasis. No selection. |
| Hovered → Completed | Fresh supported confirm with the same eligible target and usable tracking | Commit one choice and emit EVT-001 with tile and attempt identity. |
| Hovered → Paused | Tracking lost or eligibility revoked before commit | Clear stale focus, block confirmation and retain any previously accepted result. |
| Paused → Available | Valid tracking and readiness are restored and confirm input is neutral | Require fresh acquisition and confirmation. No selection is replayed. |
| Completed → Available | Authorized session reset | Clear selection and re-arm only when ready. |

Visual confirmation names the chosen tile and completion persists through an interruption. Optional audio reinforces the result. No physical haptic intent is set. Duration, the exact confirmation gesture, reliable tracking signal, and feasible staff-assisted exit require on-device validation. No visitor controller is used.

- **AC-001 positive.** Focus an available tile, then give one supported confirmation. Verify only that tile commits and reholding the pose does not duplicate EVT-001.
- **AC-002 negative.** Enter tracking already posed, change focus before confirmation, or lose tracking before commit. Verify no selection until a new eligible action.
- **Failure conditions.** Selecting on hover, changing the hands-only scope, replaying a stale gesture, or presenting a proposed gesture as verified.

## D. Recover from release, invalid alignment and tracking loss

**Input.** SRC-001 / FR-10 requires a correct virtual placement and restartable attempts. A failed placement does not count as completion. The exact target defines no supported loss-recovery capability or physical restore behavior.

**INT-001** moves OBJ-001 between an authored origin and OBJ-002's target anchor. Ownership, eligibility and validation are separate. A visually plausible overlap is a candidate, not completion. Use the relative frame and reserve positional tolerances for asset review and testing.

| Condition | State and precedence | Retention, event and resume |
| --- | --- | --- |
| Incorrect alignment with tracking available | Grabbed → Invalid, or stay Grabbed with a reversible error cue | Retain ownership if allowed. Offer a correction. Do not emit EVT-001 Placement committed. |
| Early release without valid commit | Grabbed → Cancelled or Resetting | Clear ownership, restore a reviewed safe pose and require fresh grab. Record release only if downstream needs it. |
| Tracking loss concurrent with release | Before commit, loss takes precedence and moves to Paused | Suppress completion and stale release. Use approved pause or restore and reacquire deliberately. If tracking cannot return, allow an authorized independent exit. |
| Loss after commit | Completed result remains recorded | Keep the event from the completed attempt and suppress duplicate completion on recovery. |

Use different visible cues for correction, lost input, and completed placement. Validate that scene reset clears attempt-specific state and any suspended input. Device-supported pause and staff control ownership are open.

- **AC-001 positive.** Recover deliberately from a pre-commit loss and complete a new guarded placement. Verify one committed event for the accepted attempt.
- **AC-002 negative.** Replay simultaneous loss and release before validation. Verify no completion and no unexpected ownership after recovery. Repeat with a prior commit to verify persistence and deduplication.
- **Failure conditions.** Treating loss as a successful release, placing based on intersection alone, or rolling back an already accepted result without authority.

## E. Two-handed industrial manipulation

**Input.** SRC-001 / MEC-12 defines a simulated hold-and-move task. One hand must stabilize at a support region and the other moves a part. SRC-002 / CMP-09 supplies component identity only. The exact device's simultaneous tracking behavior remains unverified.

**INT-001** uses OBJ-001 support and OBJ-002 manipulation contact. Link separate local attachment frames and the approved axis of movement once known. Name the support and moving roles instead of assigning a permanent dominant hand. Allow opposite handedness when the approved geometry and procedure permit it. Movement requires an eligible support hold and separately acquired moving role. Acquiring the second role should be possible without a prolonged awkward pose.

**Available → Grabbed support → Manipulating → Validation pending → Completed** is the nominal logical sequence. Swapping roles requires an explicit permitted release and reacquisition sequence. Loss of either required role stops movement before commit. If the gesture arrives before support is established, maintain prior state and cue the missing role. Reacquisition must re-establish both roles and cannot accelerate motion or emit EVT-001 Task committed. Reset clears both ownership roles and returns to the reviewed pose.

Use distinct role labels and movement feedback. Keep audio supplementary. Test users of different hand dominance, seated reach, occlusion by the object or the other hand, recovery, and comfort on the intended device. No exact rotation or effort is assumed.

- **AC-001 positive.** Acquire support and moving roles, then carry out the allowed movement to the reviewed simulated endpoint. Verify one commit and role feedback.
- **AC-002 negative.** Attempt motion without support or occlude either hand mid-motion. Verify no unauthorized movement or commit, and a validated retry or safe exit.
- **Failure conditions.** Inferring two-hand capability from generic hand support, accepting one-hand motion, requiring prolonged exertion without evidence, or treating the motion as a real procedure.
