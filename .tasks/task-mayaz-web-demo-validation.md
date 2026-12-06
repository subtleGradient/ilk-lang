---
id: task-mayaz-web-demo-validation
level: low
status: done
blocked_by: ["task-mayaz-web-demo-apps", "task-mayaz-web-webgpu"]
---

# Validate browser demos and engine selection

Exercise each demo end to end in available browsers, including loading real
assets, repeated decisions, missing assets, unsupported GPU and fallback.
Compare the available engines on the same inputs and weights; record actual
engine, browser/version, OS, device, initialization and warm timings, and
correctness evidence. Test small screens and keyboard use. Distinguish tested,
unsupported and untested combinations; do not claim unavailable WebGPU or
WebGL paths passed.

Done when reproducible commands and a results matrix accompany the demos,
with blockers and limitations explicit and no native checker PASS represented
as browser evidence.

## Evidence (2026-12-06, gold: M1 Air, Asahi aarch64; tosh: x86_64, GTX 1080)

- **Commands:**
  - `bun proto/mayaz.ilk/web/validate.ts`: a new CDP driver, no packages, real headless browser; `--ssh tosh` runs
    the browser there through an SSH tunnel.
  - `bun proto/mayaz.ilk/web/demos.ts`: the existing smoke run, ALL PASS.
- **What each case covers:**
  - both demos with real assets
  - every engine request (`auto`, `wasm`, `wasm-simd128`, `webgpu`), with the WebGPU flags on and off
  - the 5 fixture decisions through the demo's own worker model against onnxruntime (2e-4), and a cross-engine
    comparison on the same inputs and weights
  - 7 repeated warm decisions
  - missing weights (`asset-missing` shown with the URL)
  - an unsupported GPU (fallback with the reason in the panel)
  - a GPU lost mid-session (with webgpu: the panel names the loss, the next decision runs on wasm-simd128 and is
    correct)
  - keyboard: Tab order reaches submit, Enter runs it, the focused element is rendered
  - no horizontal overflow at 390×844 and at 1280
- **Results matrix:** in [`proto/mayaz.ilk/web/README.md`](../proto/mayaz.ilk/web/README.md), "Demo validation".
  - gold, Chromium 158: GPU flags on 8/8 (webgpu on `Apple M1 (G13G B1)`, cross-engine max |Δp| 1.1e-6); flags
    off 7/7 (webgpu unsupported → wasm-simd128)
  - tosh, Chromium 158 and Chrome 158: 14/14 each (webgpu unsupported: SwiftShader refused, or null adapter;
    wasm, wasm-simd128)
  - Evidence: `evidence/2026-12-06-{gold-chromium,tosh-chromium,tosh-google-chrome-stable}-demos.json`
- **Timings:**
  - warm on gold: webgpu 10–13 ms, wasm-simd128 24 ms, wasm 97 ms
  - warm on tosh: wasm-simd128 103–108 ms, wasm 361–385 ms
  - load: 0.4–0.6 s on gold; 8–27 s on tosh, dominated by the 71 MB over the SSH tunnel
- **Load:** gold 2.0 → 2.5; tosh 0.01 → 0.81 (`uptime` there). The `loadavg*` in the tosh files is gold's, the
  serving host.
- **Not tested:**
  - Firefox and Safari (not installed)
  - real phones (only emulation), headed browsers, touch, screen readers, focus-ring visuals
  - Windows and macOS
  - WebGPU on NVIDIA (the blocker in task-mayaz-web-webgpu)
  - WebGL (no such engine exists)
- **Boundaries:** no native checker PASS is represented as browser evidence; demo runs are validation, not
  `test.ts` evidence.
