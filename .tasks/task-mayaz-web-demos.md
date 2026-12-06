---
id: task-mayaz-web-demos
level: medium
status: done
blocked_by: ["task-mayaz-web-demo-apps", "task-mayaz-web-demo-validation"]
---

# Browser-native Mayaz demos

Ship multiple usable browser demos that exercise the shared browser runtime,
not just a benchmark or screenshots. Done when their local setup, actual
engine and model requirements are understandable and the validation task
records real browser results.

## Done (2026-12-06)

Two demos (decision playground, ticket triage) run on the shared API;
`validate.ts` records real-browser results on gold (Chromium, webgpu and wasm)
and tosh (Chromium and Chrome, wasm only). Firefox, Safari and real phones are untested.
