# web: Mayaz in the browser

MayaZ-17M decisions computed entirely in the page: on the GPU through WebGPU (WGSL ports of the package's vulkan
kernels), or on the CPU with the package's complete C99 tier compiled to WebAssembly; the upstream renderer and
tokenizer in JavaScript, and the calibrated softmax and tournament. No native shell, Python,
or inference server is involved at run time. The only network requests fetch the assets named in `assets.json`.

```sh
python3 proto/mayaz.ilk/web/build.py          # dist/*.wasm + dist/build.json (needs uv; fetches zig 0.15.1 per user)
bun proto/mayaz.ilk/web/serve.ts              # http://localhost:8417/mayaz.ilk/web/  (demos, test.html)
bun proto/mayaz.ilk/web/test.ts [--quick]     # the evidence run in headless Chromium -> evidence/*.json
bun proto/mayaz.ilk/web/test.ts --engines wasm,wasm-simd128,webgpu   # ... with the GPU engine (adds GPU flags)
bun proto/mayaz.ilk/web/validate.ts           # the demos end to end over CDP: engines, fallback, keyboard, 390 px
```

## API (`src/mayaz.js`)

```js
import { load, loadInWorker } from "./src/mayaz.js";
const m = await loadInWorker({ engine: "auto", onProgress: ({ stage, loaded, total }) => {} });
const r = await m.decide("choice", "Charged twice after the upgrade.", "Which team?",
                         [["billing", "charges, refunds"], ["technical", "bugs, outages"]]);
// r: { choice, probabilities: {key: p}, confidence, margin, entropy, tokens, passes, ms, engine }
m.info;              // engine {requested, actual, fallback: [{engine, reason}], features}, build, assets, memory, timings
await m.close();     // releases the engine (Wasm instance or GPU device) and the worker; later calls fail with "closed"
```

- **`load(opts)`** runs in the calling thread. **`loadInWorker(opts)`** runs the same model in a module worker,
  and the page stays responsive during loading and inference. Demos use the worker. In both, `decide`, `logits`
  and `poison` return promises on every engine (WebGPU reads results back asynchronously); `render` and
  `tokenize` are synchronous on `load`'s model.
- **`opts`:**
  - `engine`: `auto` (default), `webgpu`, `wasm-simd128`, or `wasm`. `auto` takes the first usable engine of
    `AUTO` (`webgpu`, then `wasm-simd128`, then `wasm`). WebGPU is usable only with a real (not software) adapter
    that meets the limits and passes the load-time self-check (see [WebGPU engine](#webgpu-engine)).
  - `fallback: true`: an unusable explicit engine falls back to `auto` instead of throwing. Each skipped engine and
    its reason appears in `info.engine.fallback`.
  - `manifest`: the URL of an `assets.json` (default: this folder's).
  - `assets: { weights, tokenizer, temperatures }`: overrides by URL, `ArrayBuffer` or typed array, or, for the JSON
    assets, a parsed object.
  - `webgpu: { allowFallbackAdapter, powerPreference, needs }`: accept a software adapter such as SwiftShader
    (default false; its work is CPU work and `info.build.adapter.fallbackAdapter` says so), the adapter preference
    (default `high-performance`), and extra required limits (the tests use an impossible one).
- **Methods (one model per instance, reused across calls):**
  - `decide(type, state, question, options)`: type `choice`, `noul`, or `score`; options `[key, description?]`, a
    bare key, or `{key, description}`. Lists over 64 options use the upstream tournament.
  - `logits(row)`: a rendered row in `golden/items.jsonl` form → `Float32Array`.
  - `render(item)`, `tokenize(text)`, `poison()` (the evidence hook), and `close()`.
  - `loseDevice()` (webgpu; the evidence hook for device loss) and `lastRun` (webgpu: the last call's dispatch count,
    encode time and submit-to-readback time; `lastRun()` on the worker).
- **Errors** are `MayazError` with a `code`:
  - `asset-missing`: a 404 or network failure, with the URL
  - `asset-mismatch`: the sha256 or size differs from the manifest
  - `engine-unavailable`: includes the reasons
  - `bad-input`, `refused` (decide's return code), `closed`, `out-of-memory`
  - `device-lost`: the GPU went away after loading and fallback was not allowed (with `auto` or `fallback: true`
    the model reloads on Wasm instead, adds `{engine: "webgpu", reason: "after loading: …"}` to
    `info.engine.fallback`, and updates `info.engine.actual`; the worker's `info` follows)
  - `engine-failed`: the GPU reported a validation error during a decision
- Engine names are API, not branding. An engine joins `AUTO` only when this page's test run passes on it; `webgpu`
  joined with `evidence/2026-12-06-gold-chromium-wasm+wasm-simd128+webgpu.json`.

## Demos

Serve them with `bun proto/mayaz.ilk/web/serve.ts`, then open `http://localhost:8417/mayaz.ilk/web/`.

- **`decide.html`:** a decision playground. Enter a type, a context, a question, and options as `key: description`
  lines. It shows every option's probability, the confidence, the margin over the runner-up, and the normalised
  entropy, and flags low confidence.
- **`triage.html`:** support-ticket triage, adapted from `demo/triage.py`. Tickets go into team queues, and any below
  an adjustable cutoff go to *Needs review*. You can expand each ticket's distribution, stop a run, and copy the
  queue as Markdown.
- **Behaviour common to both:**
  - **Inference:** the model runs in a worker through `loadInWorker`. It is loaded once and reused for every
    decision.
  - **Status panel:** shows fetch and pack progress, the actual engine, skipped engines with reasons, weight
    verification, and errors.
  - **Engine choice:** a selector reloads the model on another engine. An unavailable engine falls back, and the
    panel says so.
  - **Safety and accessibility:** user text is rendered only through `textContent`, and the controls are native,
    labelled form controls.
  - **Privacy:** everything stays in the tab; the only requests are for the assets in `assets.json`.
  - **Drafts:** each demo says that its output is a draft for a person to review.
- **Smoke run:** `bun proto/mayaz.ilk/web/demos.ts` drives both demos in headless Chromium through their
  `?selftest=1` hooks, at a 390 px window. It checks:
  - repeated decisions on one model
  - an input the model refuses
  - hostile HTML kept as text
  - missing weights, via `?weights=URL`, shown as `asset-missing`

  It is a smoke run, not evidence.

### Demo validation (`validate.ts`)

`bun proto/mayaz.ilk/web/validate.ts [--browser B] [--ssh HOST]` drives both demos in a real headless browser
through the DevTools protocol; nothing is installed. It writes `evidence/<date>-<host>-<browser>-demos.json`. With
`--ssh`, the browser runs on HOST and the page is served from here through an SSH tunnel, so the origin stays
localhost. In that case `runner.loadavg*` is the serving host's load.

It runs every case twice: with the WebGPU flags and with the browser's defaults.

- **Engines:** each demo on `auto`, `wasm`, `wasm-simd128` and `webgpu`.
- **Correctness:** the 5 fixture decisions through the demo's own loaded model (its worker), against onnxruntime
  (2e-4), plus a cross-engine comparison on the same inputs and weights.
- **Repeated decisions:** 7 warm runs on one model.
- **Keyboard:** Tab from the top until the submit button has focus, then Enter, and the result must appear. The
  focused element must be rendered. This does not check that a focus ring is drawn.
- **Layout:** no horizontal overflow at 390×844 (phone emulation) and at 1280.
- **Errors and fallback:**
  - missing weights, shown as `asset-missing` with the URL
  - when WebGPU loads, a GPU lost mid-session: the status panel names the loss and the next decision runs on Wasm,
    correctly

This is validation, not the `test.ts` evidence, and no native checker result stands for it.

| browser | host, device | WebGPU flags | engines that ran | webgpu requested | result |
|---|---|---|---|---|---|
| Chromium 158 headless | gold, M1 GPU (Mesa) | on | webgpu (`auto` picks it), wasm, wasm-simd128 | runs on the GPU; loss → wasm-simd128 | 8/8 PASS; cross-engine max \|Δp\| 1.1e-6 |
| Chromium 158 headless | gold | off | wasm-simd128 (`auto`), wasm | unsupported (null adapter) → wasm-simd128, reason shown | 7/7 PASS |
| Chromium 158 headless | tosh, x86_64 (GTX 1080 unused) | on / off | wasm-simd128, wasm | unsupported (SwiftShader refused / null adapter) → wasm-simd128 | 14/14 PASS |
| Chrome 158 headless | tosh | on / off | wasm-simd128, wasm | the same | 14/14 PASS |

- **Warm latency** (median of 7 decisions, the 2-option fixture, worker round trip included):
  - gold: webgpu 10 to 13 ms, wasm-simd128 24 ms, wasm 97 ms
  - tosh: wasm-simd128 103 to 108 ms, wasm 361 to 385 ms
- **Load:** 0.4 to 0.6 s from a warm cache on gold. It took 8 to 27 s on tosh, where the 71 MB of weights come
  through the SSH tunnel.
- **Evidence:** `evidence/2026-12-06-{gold-chromium,tosh-chromium,tosh-google-chrome-stable}-demos.json`
- **Untested:**
  - Firefox, Safari, and real phones or tablets (only 390 px emulation)
  - headed browsers and touch input
  - screen readers
  - Windows and macOS
  - WebGPU on NVIDIA (see Results so far)
- **WebGL:** there is no WebGL engine, so nothing about WebGL is claimed.

## Engines and build

| engine | what | requires |
|---|---|---|
| `wasm` | c99 tier, wasm32 MVP + bulk memory, single thread | any current browser |
| `wasm-simd128` | the same source with `-msimd128` (auto-vectorised; no FMA, so the same bits) | wasm SIMD (feature-detected) |
| `webgpu` | WGSL ports of `impl/vulkan`'s kernels, the whole forward pass in one compute pass | a non-software WebGPU adapter, default limits, the self-check |

- **Unity build:** `build.py` builds one unity file per engine, just as `ilk build` does:
  - the generated `ilk.h`
  - every `impl/c99/<col>.c`
  - `impl/c99/_model.c`, unchanged
  - each column's name bound to its c99 cell
- **Weights loading:** `_web_io.h` maps the loader's `fopen`/`fread`/`fgetc`/`fclose` onto one import,
  `env.mayaz_web_read`. The module imports nothing else: no WASI and no file system.
- **Compiler:** zig cc 0.15.1 (clang + wasi-libc, with musl's libm). It comes from PyPI via `uv run --with ziglang`;
  no system package is needed. Set `$MAYAZ_ZIG` to use another command.
- **Flags:** ILK's `-O2 -ffp-contract=off -fno-math-errno`. The build is reproducible: rebuilding yields the same
  hashes.
- **`dist/build.json` is the build identity:**
  - compiler and flags
  - sha256 of every source in the unit
  - sha256 and size of each `.wasm`
  - the runtime refuses a `.wasm` whose hash differs and reports the hash in `info.build`
- **Threads:** not used. They would need `SharedArrayBuffer`, so cross-origin isolation, which `serve.ts` can turn
  on with `MAYAZ_WEB_ISOLATE=1`. `features().threads` reports whether the page is isolated.

## WebGPU engine

`src/webgpu.js` holds the engine and its WGSL. Each kernel is a port of `impl/vulkan/<column>.comp` (agx's kernels
plus vulkan's plain-fp32 GEMM). It keeps the same grids, the same arena carving, and the dispatch order of
`impl/vulkan/decide_gpu.c`: 211 dispatches for one decision, in one compute pass and one submit.

- **What runs where:**
  - **GPU:** the whole forward pass: embedding and layer norm, rope, attention masks, every GEMM, softmax, GeGLU,
    pooling, and the bilinear head.
  - **CPU (JS):** the tokenizer, the renderer, the calibrated softmax and tournament (the same code as the Wasm
    engines), and one-time weight packing at load. The packing is a port of `impl/c99/_model.c`'s `mayaz_open`,
    written straight into the mapped GPU buffer.
  - **Wasm:** not used. Nothing on the per-decision path is CPU arithmetic worth moving there; this is recorded in
    `info.build.work`.
- **What differs from vulkan:**
  - WebGPU has no buffer addresses. Kernels see two storage buffers: `W` (packed weights, read-only) and `A` (the
    arena, read-write, with the inputs and logits at its tail). They take float offsets into those buffers.
  - GEMM operands can sit in either buffer. WGSL `override` constants select which, so there are 6 pipelines.
  - WebGPU has no push constants. Each dispatch's parameters go in a 256-byte slot of one uniform buffer, bound at
    a dynamic offset and written once per decision.
  - Barriers are WebGPU's own, between dispatches.
- **Requirements:**
  - **Limits:** WebGPU's defaults suffice: 71 MB of weights and a 74 MB arena (`L` ≤ 1536), each below the
    128 MiB `maxStorageBufferBindingSize`; 16 KB of workgroup storage; and 256 invocations per workgroup.
  - **Features:** none optional.
  - **Probe:** `probe()` checks the adapter's limits before any weights are fetched.
- **Refusals and fallback:** every refusal reason is recorded in `info.engine.fallback`.
  - **No adapter:** `navigator.gpu` is absent, or `requestAdapter` returns null.
  - **Software adapter:** SwiftShader is refused unless `allowFallbackAdapter` is set.
  - **Insufficient limits.**
  - **Failed load:** a WGSL compile error (reported with its line), a failed allocation, or a device lost while
    loading.
  - **Failed self-check:** at load, the engine runs `golden/items.jsonl`'s `synthetic/004`, which exercises every
    kernel, and compares it to the embedded onnxruntime logits at the contract's 1e-4. A GPU or driver that misses
    is refused, so an untested device cannot give wrong decisions silently.
- **Device loss:**
  - after loading, with `auto` or `fallback`: the model moves to Wasm, as described under Errors
  - without fallback: `device-lost`
  - `close()` destroys the buffers and the device
- **Build identity:** `dist/build.json`'s `webgpu` entry holds:
  - the sha256 of `src/webgpu.js`, which the runtime compares (`info.build.kernels.verified`)
  - the hashes of the `impl/vulkan` sources it ports
  - `info.build.kernels.wgsl`, the sha256 of each compiled WGSL module
  - `info.build.adapter`, the adapter's vendor and description, as far as the browser reveals them
  - `python3 build.py --webgpu` refreshes just that entry, without the compiler.
- **Timings:** `info.timings` separates `adapterMs` (adapter and device), `compileMs` (pipelines), `packMs`,
  `uploadMs`, `selfCheckMs`, and the whole `loadMs`. Warm inference is measured per call; `lastRun` separates
  encoding from submit-to-readback.

### Raw WGSL, not TypeGPU

We evaluated [TypeGPU](https://docs.swmansion.com/TypeGPU/) 0.12.12 from its npm package (1.6 MB unpacked, three
dependencies, pre-1.0) against the kernels as they are. We chose raw WGSL:

- **Expressiveness:** the kernels are line-for-line ports of GLSL that already passes `ilk check` on two GPUs.
  WGSL covers everything they use: workgroup memory, barriers, bitcasts, and override constants. TypeGPU's typed
  schemas and bind-group layouts would mainly help with the 12 parameter structs, which the engine generates from a
  field list instead.
- **Build and dependency cost:** this runtime has no JS build step and vendors its one dependency. TypeGPU's
  TS-to-WGSL functions need its bundler plugin (`unplugin-typegpu`). Its WGSL-string path would add a runtime
  without changing the shaders.
- **Portability:** both produce WGSL for the browser's compiler, so there is no difference.
- **Debugging:** raw WGSL compiles to exactly the text we wrote and hash. Compile errors come back with a line in
  that text (`getCompilationInfo`), and the kernels diff against `impl/vulkan`.
- **Measured performance:** TypeGPU emits WGSL, so with the same kernels the GPU time would be the same. Its cost
  would be load-time JS. We did not build a TypeGPU variant to measure this, and we make no performance claim for
  it.

Revisit if the kernels start to be generated, for example fused or specialised per shape. A typed toolkit would pay
for itself there.

### Running WebGPU in headless Chromium on Linux

Chromium 158 on Linux offers WebGPU only with flags:

- **The flags:** `--enable-unsafe-webgpu --enable-features=Vulkan --use-angle=vulkan` (`test.ts` adds them when
  the engines include `webgpu`).
- **Gold (Asahi):** the flags yield Mesa's driver, reported as `Apple M1 (G13G B1)`.
- **Without the Vulkan feature:** the only adapter is SwiftShader, which is refused.
- **Without any flags:** `requestAdapter` returns null, and `auto` falls back to `wasm-simd128`.

## Assets

`assets.json` names each asset with its URL (relative to the manifest), size, sha256, source, and license. All three
assets are MIT (ACL Research, MayaZ-17M).

| asset | bytes | from |
|---|---|---|
| weights | 70,737,920 | `golden/weights.f32` (the fp32 ONNX weights, one blob, `golden/weights.toml` layout) |
| tokenizer | 2,132,967 | `refs/mayaz-src/src/mayaz/assets/tokenizer.json` (= the model directory's) |
| temperatures | 597 | `refs/mayaz-src/server/artifacts/temperatures-mayaz-17m.json` (= the model directory's) |
| engine | ~30 KB each | `dist/mayaz-*.wasm` |

- **Serving:** any static server rooted at `proto/` serves these as they are. To use another location (a CDN, or a
  local copy of the model directory), point `opts.manifest` to another `assets.json` or override `opts.assets`.
- **Missing or altered assets:** a missing asset fails with `asset-missing` and its URL. A changed one fails with
  `asset-mismatch`.
- **Unverified identity:** outside a secure context (`file://`, or plain HTTP on a non-localhost host), `crypto.subtle`
  is unavailable. The assets then load with `verified: false`, and `info` says so.
- **Download:** about 73 MB on the first load. Browsers cache it under normal HTTP caching; `serve.ts` sends
  `no-cache`, so the browser revalidates each asset.
- **Memory:** the Wasm memory grows to about 145 MiB:
  - 71 MB of packed weights
  - a 47 MB arena for rows of up to 1536 tokens
  - the transient 71 MB fetch buffer, freed after `mayaz_open`
- **Peak and limits:** the JS heap briefly holds the 71 MB fetch buffer as well. The memory limit is 1 GiB.
- **Tokenizer:** `@huggingface/tokenizers` 0.2.0 (Apache-2.0), vendored at
  `proto/third_party/huggingface-tokenizers-0.2.0/` with its LICENSE.
- **Renderer:** `src/render.js` is upstream's `web/src/render.js` (MIT). Only its import line differs.

## Evidence and tests

`test.html` is the browser's evidence. `test.ts` serves it on localhost, runs it in a real headless browser with a
throwaway profile, and saves the report together with host and browser identity to
`evidence/<date>-<host>-<browser>.json`.

For each engine, against the same reference as `spec.ilk`, the run checks:

| check | reference | tolerance |
|---|---|---|
| tokenizer parity | `fixtures/text.json` (tokenizers 0.23: NFC, bytes, whitespace, added and special tokens) | exact ids |
| render parity | the 22 golden rows rendered from their items, and every pass of the text decisions | exact |
| golden | `golden/items.jsonl` logits (onnxruntime 1.32 fp32) | abs 1e-4, rel 0, no argmax flip (= `decide`'s `\ev`) |
| golden-poisoned | the same, with the arena NaN before every call | the same |
| pairs (not `--quick`) | all 462 ordered pairs on one handle | the same |
| probabilities | golden probs at the calibrated temperature | abs 2e-4 |
| text decisions | `fixtures/text.json`: onnxruntime per pass, tournament (70 options) | logits 1e-4; probs 2e-4; same choice and pass count |
| identity | the manifest and `build.json` hashes (the `.wasm`, or for webgpu `src/webgpu.js`) | equal |
| lifecycle | the engine actually used, close then call (`closed`), a missing asset, a mismatched asset, an unavailable engine (webgpu with impossible limits), `webgpu` with fallback, and worker = page thread | as named |
| webgpu here | what this browser's WebGPU does unaided: loads, or `engine-unavailable` with the reason (recorded in `webgpuHere`) | either, not a crash |
| webgpu device loss (with `webgpu`) | `loseDevice()` then decide: with fallback, the next decision runs on Wasm, matches the reference, and `info` names the loss; without, `device-lost` | as named |
| webgpu worker (with `webgpu`) | the worker on WebGPU = the page thread on WebGPU | equal probabilities |

- **What the evidence records:**
  - the browser: UA, client hints, cores, `deviceMemory`, features, isolation
  - the host: hostname, OS, kernel, CPU, and DT model
  - each engine's `info`: wasm sha256, asset sha256s, and the build sources' hashes
  - every check's maximum error
- **Warm latency:** the median of 9 runs of the `\bud` items. These are measurements, not checks; they rise when the
  host is busy.
- **Regenerating fixtures:** `proto/.venv-ref/bin/python -I proto/mayaz.ilk/web/fixtures.py` regenerates
  `fixtures/text.json`. It needs onnxruntime and the model directory.
- **Relation to `ilk check` and `proto/ledger.json`:**
  - Browser evidence never enters the ledger. A native PASS for c99 or t8103 does not certify the `.wasm`, and a
    browser PASS does not certify a native build.
  - A browser report certifies only the `.wasm` hashes, asset hashes, and browser recorded in it. Rebuilding with a
    different identity makes it stale.
  - `build.json` lists the source hashes, so a stale report can be detected by comparing them.
  - Demos are not evidence (as in [`../demo/README.md`](../demo/README.md)).
- **Coordination:**
  - When `task-ilk-capability-based-platform-support` and `task-ilk-platform-manifest-format` land, a browser
    engine is a platform. Its requirements (wasm, simd128, webgpu limits) are feature-detected capabilities, and
    `build.json` can move into that manifest format.
  - Nothing here depends on those tasks.

### Results so far

| browser | host | engines | result |
|---|---|---|---|
| Chromium 158.0.8127.107 headless (Omarchy) | gold: M1 Air, Asahi Linux aarch64 | `wasm`, `wasm-simd128`; no flags, so webgpu is refused | 28/28 PASS, full pairs (`evidence/2026-12-06-gold-chromium.json`) |
| the same, GPU flags | gold, Mesa Honeykrisp: `Apple M1 (G13G B1)` | `wasm`, `wasm-simd128`, `webgpu` | 42/42 PASS, full pairs (`evidence/2026-12-06-gold-chromium-wasm+wasm-simd128+webgpu.json`) |
| the same, no flags | gold (no adapter: `requestAdapter` returns null) | `wasm`, `wasm-simd128`; webgpu refused, fallback | 26/26 PASS, quick (`evidence/2026-12-06-gold-chromium-quick.json`) |
| the same, `--swiftshader` | gold, SwiftShader (software adapter: CPU work) | `webgpu` | 19/19 PASS, quick (`evidence/2026-12-06-gold-chromium-webgpu-swiftshader-quick.json`) |

- **Accuracy:** the maximum |Δlogit| against onnxruntime was 7.2e-6 on both Wasm engines and 6.0e-6 on WebGPU,
  with no argmax flips. SwiftShader matched the M1's numbers, a second WebGPU implementation for the same WGSL.
- **Warm latency** (median of 9; load average about 2 during the three-engine run):

  | tokens | `wasm` | `wasm-simd128` | `webgpu` (submit to readback) |
  |---|---|---|---|
  | 23 | 38 ms | 10.0 ms | 7.3 ms (6.6) |
  | 71 | 97 ms | 24.6 ms | 7.2 ms (6.9) |
  | 565 | 1074 ms | 297 ms | 30.1 ms (28.9) |

  Under a load average of about 9, an earlier run measured 5.0, 7.7, and 30 ms on `webgpu` and 17.6, 58, and 765 ms
  on `wasm-simd128`. The GPU is less sensitive to a busy CPU.
- **WebGPU load:** 300 to 570 ms in all, across runs:
  - adapter and device: 3 to 7 ms
  - pipelines: 28 to 52 ms; 118 ms on a first, cold run
  - packing: 23 to 45 ms
  - upload: 39 to 46 ms
  - self-check: 15 to 18 ms

  This excludes fetching. GPU buffers total 145 MB; the Wasm engines' memory is 152 MB.

**Untested or unsupported:**
- **Browsers:** Firefox, Safari, and mobile browsers. Neither host has Firefox or WebKit.
- **tosh (GTX 1080):** WebGPU on its GPU is unsupported headless. Chromium and Chrome 158 there fail
  `vkCreateInstance` with -7 (`VK_ERROR_EXTENSION_NOT_PRESENT`) under NVIDIA 580, with or without the session's
  Wayland and X environment, so only SwiftShader is offered and refused. A headed browser on its desktop was not
  tried.
- **An unreproduced null adapter on gold:** once, with a second headless Chromium (SwiftShader) running at the same
  time and a load average of about 9, gold's Mesa adapter came back null. The test then failed instead of falling
  back, because it asked for `webgpu` without fallback. Four sequential runs since then got the adapter.
