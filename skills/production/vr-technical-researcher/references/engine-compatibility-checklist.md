# Engine and platform compatibility checklist

Use the items relevant to the research question. Record which exact versions and conditions are verified and which are unknown.

- Separate target device and deployment mode from workstation or headset used through PC tethering. Check on-device architecture, OS, runtime, distribution and signing path, plus exact headset and input capabilities where material.
- Pin the engine/editor, render pipeline and settings, API (such as Vulkan or OpenGL ES), stereo mode, and mobile versus desktop shader path. Read feature table legends and caveats for the exact row, column, and relevant rendering mode.
- Check plugin or package releases against engine compatibility and neighboring dependencies. Separate package availability, import, compile, build, feature initialization, and actual target behavior. Confirm maturity, platform modules, required build tooling and access.
- For OpenXR, verify the runtime exposes the required interaction profile, extension or equivalent feature, that the engine/provider supports it, and that it is configured in the target build. Account for permissions, device settings, input loss, and controller fallback where applicable.
- For CAD and Blender pipelines, separate editor-only import, offline conversion/baking, runtime loading, and on-device consumption. Check maintained formats, versioned exporters, required extensions, units, hierarchy, materials, and output size.
- For rendering and simulation, check selected feature level, unsupported operations, authoring versus runtime execution, and GPU/CPU/memory implications on the target. Label software support separately from suitability for the required scene.
- Reconcile hardware and engine/provider documentation. Missing support documentation remains an open question. Bring relevant requirements, measurements, and unsupported combinations into the comparison and proof plan.
