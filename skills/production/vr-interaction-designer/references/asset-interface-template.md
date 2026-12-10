# Asset interaction interface

| ID | Object and upstream component | Spatial interface and role | Constraints, evidence and validation |
| --- | --- | --- | --- |
| OBJ-001 | [Name, source-qualified ID, geometry revision] | [Grab points, handles, pivot, contact region, surface and collision intent] | [Reference frame, source and known limits or open POC] |

Describe applicable contact regions, collision proxy purpose, pivot and handle relationships, attachment points, alignment anchors, snap targets, translation axes, rotation limits, and animation dependencies. Track separate reference frames for local part movement and world placement. Record target or anchor roles even when final geometry is absent. Use verified units and tolerances with their source and applicability. Mark unavailable values unknown and proposed values for prototype validation. A grasp region can be specified relative to a visible surface without guessing dimensions.
