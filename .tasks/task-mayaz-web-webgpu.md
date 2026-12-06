---
id: task-mayaz-web-webgpu
level: low
status: done
blocked_by: ["task-mayaz-web-contract"]
---

# Implement and evaluate browser WebGPU inference

Probe WebGPU adapter features and limits and build a Mayaz compute path, using
Wasm for any explicitly identified CPU work. Evaluate raw WGSL against
[TypeGPU](https://docs.swmansion.com/TypeGPU/), a TypeScript toolkit that
generates WGSL and interoperates with WebGPU. Compare kernel expressiveness,
build/dependency cost, portability, debugging and measured performance; record
the choice rather than assuming TypeGPU is mandatory.

Handle missing adapters, insufficient limits, device loss and model resource
cleanup with visible, correct fallback. Measure initialization, uploads and
warm inference separately. Done when real browser/device runs produce golden
and text decisions within the contract's tolerances, identify actual GPU and
CPU work and build identity, and demonstrate fallback, or document a
reproducible blocker without claiming GPU support.

## Evidence (2026-12-06, gold: M1 Air, Asahi Linux aarch64; tosh probed)

- **Engine:** `proto/mayaz.ilk/web/src/webgpu.js`, the `webgpu` engine of the browser contract.
  - WGSL ports of `impl/vulkan`'s 11 kernels plus a fill kernel, in `decide_gpu.c`'s dispatch order: 211
    dispatches, one compute pass, one readback.
  - Selected by `load({engine})`, and first in `AUTO` (`webgpu`, `wasm-simd128`, `wasm`).
  - Refused, with its reason in `info.engine.fallback`, on:
    - no adapter, or a software adapter (SwiftShader, unless opted in)
    - insufficient limits
    - a WGSL compile or allocation failure
    - a failed load-time self-check (synthetic/004 against the onnxruntime logits, 1e-4)
  - Device loss after loading: falls back to Wasm when allowed, with the loss shown in `info`; otherwise the error
    is `device-lost`.
- **Where the work runs:**
  - GPU: the whole forward pass.
  - CPU (JS): the tokenizer, renderer, softmax and tournament, plus weight packing once at load.
  - No Wasm needed. Recorded in `info.build.work`.
- **Build identity:** the `webgpu` entry of `dist/build.json` (sha256 of `src/webgpu.js`, which the runtime
  verifies), plus a per-module WGSL sha256 and the adapter in `info.build`.
- **Raw WGSL vs TypeGPU:** chose raw WGSL. TypeGPU 0.12.12 is pre-1.0, 1.6 MB with 3 deps, and needs a bundler
  plugin for its TS shaders; the runtime has no build step. It would not change GPU time, and no TypeGPU variant
  was built or measured. The reasoning is in the README's "Raw WGSL, not TypeGPU".
- **Real browser and device (gold):**
  - `bun proto/mayaz.ilk/web/test.ts --engines wasm,wasm-simd128,webgpu`: **42/42 PASS**, full pairs.
    - Chromium 158.0.8127.107 headless with `--enable-unsafe-webgpu --enable-features=Vulkan --use-angle=vulkan`,
      adapter Mesa `Apple M1 (G13G B1)`, not a fallback adapter.
    - webgpu: golden, poisoned, 462 pairs, max |Δlogit| 5.96e-6, 0 flips; probabilities 2.6e-6; text decisions
      match.
    - The self-check, device loss both ways, the worker on webgpu, and the fallback for insufficient limits all
      pass.
    - `evidence/2026-12-06-gold-chromium-wasm+wasm-simd128+webgpu.json`, load average 1.95 → 2.09 (1-minute); rerun
      after merging master (tool moved to root `ilk/`, `build.json` regenerated, `.wasm` hashes unchanged).
- **Timings (gold):**
  - Warm, at 23/71/565 tokens: webgpu 7.3/7.2/30.1 ms, wasm-simd128 10.0/24.6/297 ms, wasm 38/97/1074 ms.
  - Load: 566 ms (device 7, pipelines 52, packing 45, upload 46, self-check 15); an earlier run took 308 ms.
- **Unsupported GPU:**
  - Without flags, `requestAdapter` returns null; the default `test.ts` passes 28/28 (full) and `--quick` 26/26, with webgpu refused
    and falling back (`evidence/2026-12-06-gold-chromium-quick.json`).
  - SwiftShader opted in: 19/19 PASS (`…-webgpu-swiftshader-quick.json`), WGSL checked on a second WebGPU
    implementation (CPU work, labelled so).
- **Blocker (tosh, GTX 1080):** headless Chromium/Chrome 158 fail `vkCreateInstance` with -7 under NVIDIA 580
  (also with the session's Wayland and X env), so only SwiftShader is offered, which is refused. No GPU-support
  claim for NVIDIA.
- **Seen once, not reproduced:** a null adapter on gold with two headless browsers running at once (README).
- **Not run:** `ilk check`/`build` (out of scope); Firefox and Safari (not installed).
