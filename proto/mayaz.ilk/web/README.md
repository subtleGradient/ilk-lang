# web: Mayaz in the browser

MayaZ-17M decisions computed entirely in the page: the package's complete C99 tier compiled to WebAssembly, the
upstream renderer and tokenizer in JavaScript, and the calibrated softmax and tournament. No native shell, Python,
or inference server is involved at run time. The only network requests fetch the assets named in `assets.json`.

```sh
python3 proto/mayaz.ilk/web/build.py          # dist/*.wasm + dist/build.json (needs uv; fetches zig 0.15.1 per user)
bun proto/mayaz.ilk/web/serve.ts              # http://localhost:8417/mayaz.ilk/web/  (demos, test.html)
bun proto/mayaz.ilk/web/test.ts [--quick]     # the evidence run in headless Chromium -> evidence/*.json
```

## API (`src/mayaz.js`)

```js
import { load, loadInWorker } from "./src/mayaz.js";
const m = await loadInWorker({ engine: "auto", onProgress: ({ stage, loaded, total }) => {} });
const r = await m.decide("choice", "Charged twice after the upgrade.", "Which team?",
                         [["billing", "charges, refunds"], ["technical", "bugs, outages"]]);
// r: { choice, probabilities: {key: p}, confidence, margin, entropy, tokens, passes, ms, engine }
m.info;              // engine {requested, actual, fallback: [{engine, reason}], features}, build, assets, memory, timings
await m.close();     // releases the Wasm instance (and the worker); later calls fail with code "closed"
```

- **`load(opts)`** runs in the calling thread. **`loadInWorker(opts)`** runs the same model in a module worker:
  every method returns a promise, and the page stays responsive during loading and inference. Demos use the worker.
- **`opts`:**
  - `engine`: `auto` (default), `wasm-simd128`, `wasm`, or `webgpu`. `auto` takes the first usable engine of
    `AUTO` (`wasm-simd128`, then `wasm`).
  - `fallback: true`: an unusable explicit engine falls back to `auto` instead of throwing. Each skipped engine and
    its reason appears in `info.engine.fallback`.
  - `manifest`: the URL of an `assets.json` (default: this folder's).
  - `assets: { weights, tokenizer, temperatures }`: overrides by URL, `ArrayBuffer` or typed array, or, for the JSON
    assets, a parsed object.
- **Methods (one model per instance, reused across calls):**
  - `decide(type, state, question, options)`: type `choice`, `noul`, or `score`; options `[key, description?]`, a
    bare key, or `{key, description}`. Lists over 64 options use the upstream tournament.
  - `logits(row)`: a rendered row in `golden/items.jsonl` form → `Float32Array`.
  - `render(item)`, `tokenize(text)`, `poison()` (the evidence hook), and `close()`.
- **Errors** are `MayazError` with a `code`:
  - `asset-missing`: a 404 or network failure, with the URL
  - `asset-mismatch`: the sha256 or size differs from the manifest
  - `engine-unavailable`: includes the reasons
  - `bad-input`, `refused` (decide's return code), `closed`, `out-of-memory`
- Engine names are API, not branding. `webgpu` belongs to `task-mayaz-web-webgpu`. Until it has browser evidence,
  it reports *"no WebGPU engine in this build"* and does not join `AUTO`. A future engine joins `AUTO` only when this
  page's test run passes on it.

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

## Engines and build

| engine | what | requires |
|---|---|---|
| `wasm` | c99 tier, wasm32 MVP + bulk memory, single thread | any current browser |
| `wasm-simd128` | the same source with `-msimd128` (auto-vectorised; no FMA, so the same bits) | wasm SIMD (feature-detected) |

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
| identity | the manifest and `build.json` hashes | equal |
| lifecycle | the engine actually used, close then call (`closed`), a missing asset, a mismatched asset, an unavailable engine, `webgpu` with fallback, and worker = page thread | as named |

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
  - Demos are not evidence (as in `../demo/README.md`).
- **Coordination:**
  - When `task-ilk-capability-based-platform-support` and `task-ilk-platform-manifest-format` land, a browser
    engine is a platform. Its requirements (wasm, simd128, webgpu limits) are feature-detected capabilities, and
    `build.json` can move into that manifest format.
  - Nothing here depends on those tasks.

### Results so far

| browser | host | engines | result |
|---|---|---|---|
| Chromium 158.0.8127.107 headless (Omarchy) | gold: M1 Air, Asahi Linux aarch64 | `wasm`, `wasm-simd128` | 27/27 PASS, full pairs (`evidence/2026-12-06-gold-chromium.json`) |

On that run, the maximum |Δlogit| against onnxruntime was 7.2e-6, with no argmax flips (the same on both engines).
Warm latency, measured with a load average of about 9 from parallel jobs, was:

- `wasm-simd128`: 23, 48, and 436 ms at 23, 71, and 565 tokens
- `wasm`: 93, 220, and 2561 ms

**Untested:** Firefox, Safari, and mobile browsers. This host has no Firefox or WebKit. Chromium headless reports
`navigator.gpu`, but no WebGPU engine exists yet.
