---
id: task-mayaz-web-support
level: high
status: done
blocked_by: ["task-mayaz-web-runtime", "task-mayaz-web-demos"]
---

# Run Mayaz in the browser

Make MayaZ-17M usable locally in a browser through multiple real web-native
execution paths and multiple practical demos. Browser support means inference
runs in the browser, not a server-side proxy to the existing CLI.

Done when the runtime and demo components are complete, supported paths have
reproducible correctness evidence, and the documentation distinguishes tested
browser/device combinations from unavailable or untested ones.

## Done (2026-12-06)

Runtime and demos are complete. Tested: gold (M1, Asahi) Chromium 158 with
webgpu, wasm-simd128, wasm; tosh Chromium/Chrome 158 with wasm. Untested or
unavailable: WebGPU on NVIDIA (blocked), Firefox, Safari, mobile devices.
