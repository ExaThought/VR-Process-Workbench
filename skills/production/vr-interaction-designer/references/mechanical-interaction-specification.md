# Mechanical interaction specification

Specify the observed behavior of a virtual object and the boundaries of the simulation. Use this guide for grab and release, push/pull, slide, rotate, twist, insert/remove, align/snap, connect/disconnect, screw motions, pouring, and simulated tool use.

| Topic | Record |
| --- | --- |
| Reference and geometry | Component or assembly ID, model and revision, coordinate frame or physical datum, applicable engineering or SOP evidence, and any illustrative simplification. |
| Ownership and kinematics | Which hand or tool owns the object, constrained axes and roles, legal travel, rotation, stop and sequencing conditions. |
| Alignment and commit | Candidate alignment cues, seating or contact requirements, verified constraints, guard for completion, and handling of inconsistent or partial engagement. |
| Release, failure and reset | Where the object goes, what progress persists, whether there is a retry, and how the flow recovers from invalid alignment, conflicting inputs or loss of tracking. |
| Validation | Target hardware, representative assets, test cases and owner. Hold fidelity or assessment claims when necessary evidence is unavailable. |

Preserve known engineering order, geometry, movement limits and approved evaluation criteria. Keep a simulated completion predicate separate from a real-world procedure or certification. Separate visual feedback for proximity from actual eligibility. If a teachable tolerance, torque, angle, flow relation or physical clearance is unknown, name its owner rather than substituting a plausible number. Proposed tolerances belong to prototype validation.
