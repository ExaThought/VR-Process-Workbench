# Industrial system decomposition

1. Set the boundary around the exact product and operating configuration. Identify upstream supplies, operators, tooling, utilities, adjacent equipment, and outputs. Separate site infrastructure and external services from built-in equipment.
2. Group components by functional system, then split into subsystems where this makes a flow, control boundary, service boundary, or interface intelligible. Give a component one primary parent and link secondary relationships. Label assemblies only as deeply as the evidence and production use warrant.
3. Record connections with type and direction. A mechanical fit, torque path, fluid circuit, power feed, data bus, signal condition, and mounting relationship are different claims. Guard against assuming that component proximity implies connectivity.
4. Distinguish operating positions, changes over time, and state-dependent branches. Record static, moving, or unknown status. Specify reference frame, mode, direction, and conditions when these change the meaning. Separate assembly order from an exploded drawing's visual order.
5. Map internal and exposed or occluded regions. Record the observer or viewpoint for visible behavior. Identify where a cutaway or flow overlay could convey information, and specify which internal geometry or motion remains unverified.

| System ID | Parent | Name | Purpose | Interfaces or boundary | Claim IDs |
| --- | --- | --- | --- | --- | --- |
| SYS-001 | [Root or parent SYS ID] | [Client/OEM label] | [Supported function] | [Energy, material, control, or structural boundary] | [CLM IDs] |

Select an analysis lens when it changes what must be verified.

| Domain | Useful distinctions |
| --- | --- |
| Engines and lubrication | Distinguish supply, pressure-side flow, return, bypass and relief functions, and operating states such as startup or warm operation when documented. |
| Mobile and mining equipment | Distinguish base machine, installed options, attachment, motion reference frame, and site duty or load case. |
| Hydraulic and pneumatic circuits | Distinguish circuit mode and valve state, source and return or exhaust, and which paths or pressures are model-specific. |
| Electrical and electronic systems | Distinguish supply, control, feedback, protection, and interface boundaries. Check normal and de-energized states against the drawing revision. |
| Manufacturing and service | Distinguish material flow, tooling, inspection, assembly dependencies, alternate branches, and rework authorization. |
| Lift and conveying systems | Distinguish drive, guidance, load, controls, interlocks, and configuration-specific inspection scope. |
