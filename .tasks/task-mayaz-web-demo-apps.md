---
id: task-mayaz-web-demo-apps
level: low
status: done
blocked_by: ["task-mayaz-web-wasm"]
---

# Create multiple practical browser demos

Build at least two distinct interactive, browser-native Mayaz demos, such as
a question/context/choices decision playground and a support-ticket triage
tool adapted from the existing text demos. They must run real local inference
through the shared API, display probabilities and uncertainty, and make clear
that output is a draft for human review.

Show asset loading, progress, errors, current engine and fallback; allow
repeated decisions without reloading the model. Keep the page responsive
during loading and inference, handle user input safely, and provide accessible
controls. Document how to serve and use the demos, where assets come from,
what stays local, and any network requests needed for initial assets.

Done when both demos work in a real browser with the Wasm baseline and can
use other verified engines as they become available.

## Evidence (2026-12-06, gold)

- Demos: `proto/mayaz.ilk/web/decide.html` (question/context/choices playground) and
  `proto/mayaz.ilk/web/triage.html` (support-ticket triage from `demo/triage.py`), on the shared API
  (`loadInWorker`), shared status/probability UI in `apps.js`/`apps.css`, landing page `index.html`. Documented in
  [`proto/mayaz.ilk/web/README.md#demos`](../proto/mayaz.ilk/web/README.md#demos) (serving, assets, what stays local, network requests).
- `bun proto/mayaz.ilk/web/demos.ts` in Chromium 158 headless (390 px window): ALL PASS. decide: 3 examples +
  1 refused input on one loaded model (billing 0.741, false 0.885, score flagged low-confidence 0.37);
  triage: sample twice on one model, same queues as the CLI sample (#5 to Needs review at 51%), injected
  `<img onerror>`/`<b>` rendered as text (0 elements); missing weights → `asset-missing` with URL in the panel.
  Engine actually used: wasm-simd128 (auto); the selector switches to wasm or falls back from webgpu with the reason.
- Not done here: other browsers, real-device small screens and screen-reader passes (task-mayaz-web-demo-validation);
  WebGPU engine (task-mayaz-web-webgpu) plugs into the same selector once it has evidence.
