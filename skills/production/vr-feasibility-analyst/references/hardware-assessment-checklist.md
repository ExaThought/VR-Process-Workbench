# Hardware, software, and performance assessment checklist

Pin the device model, OS, runtime, engine and patch, render path, graphics API, build type, input provider, deployment channel, and operating context where relevant. Separate native standalone, tethered PCVR, editor preview, and remote streaming evidence. Check package/provider compatibility and device support independently from project behavior.

| Area | Investigate on the actual target |
| --- | --- |
| Refresh rate and frame timing | Confirm requested and supported refresh modes. If the target is known, derive the nominal interval as 1000 divided by Hz. The interval is not a measured or fully available application budget. Track CPU and GPU intervals separately, frame misses and compositor effects. |
| CPU, GPU, and thermal conditions | Identify expensive per-frame work and likely bottlenecks. Use a representative packaged build, workload, resolution, interaction, and sustained run on physical hardware. Record the profiler, build fingerprint, firmware/runtime, and relevant thermal conditions. |
| Memory and content | Inventory texture and geometry footprints, transient and streaming peaks, and startup or scene transitions. Assess CAD tessellation, draw calls, materials, animation, textures, package size, and contention for device memory. |
| Visibility and effects | Compare transparency layers and overdraw, lighting and shadows, reflections, particles, fluids, physics, and expensive materials in the expected viewing conditions. Distinguish offline authoring and baking from on-device features and performance. |
| Input and comfort | Check hand tracking and controller support, reach, occlusion, tracking loss and recovery, posture, motion cues, and reset. Assess the real lighting, space, and attendee or operator context. A controller fallback changes scope when hands-only is approved. |
| Build and deployment | Check packaging and install rights, device management, offline behavior, restart and recovery, facilitators, and access to physical test devices. Distinguish demo availability from release operability. |

Use project-specific budgets or hypotheses. Avoid universal polygon, draw-call, or memory ceilings. State whether a constraint comes from an approved target, documentation, measured baseline, or estimate. Compare workload and conditions before transferring a performance figure. If a budget or representative target is missing, record the gap and plan a baseline measurement without promising acceptance.
