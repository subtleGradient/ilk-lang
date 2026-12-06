---
id: task-mayaz-web-runtime
level: medium
status: done
blocked_by: ["task-mayaz-web-contract", "task-mayaz-web-wasm", "task-mayaz-web-webgpu"]
---

# Browser runtime paths

Provide a portable browser baseline and investigate accelerated alternatives
without presenting an unavailable API or an unverified path as supported.
Done when the low-level tasks establish the browser API, execution paths,
capability reporting, and reproducible correctness evidence.

## Done (2026-12-06)

All three blockers are done: the contract ([`proto/mayaz.ilk/web/README.md`](../proto/mayaz.ilk/web/README.md)), the
Wasm baseline (`wasm`, `wasm-simd128`) and WebGPU (raw WGSL, M1 via Chromium's
Vulkan path). Capability reporting and fallback reasons are part of the API;
browser evidence lives in `web/evidence/`, separate from `proto/ledger.json`.
WebGPU on tosh's GTX 1080 is blocked (headless `vkCreateInstance` -7) and not claimed.
