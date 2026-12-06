Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Lane D prosecution: boundary, claims and hygiene

**Lane:** opus-5.5 (`claude-opus-5-5`), the same lineage as the author, so weigh my silence accordingly.

**Target:** the frozen snapshot `frozen-3fd3d5b/proto` (git HEAD 3fd3d5b). Experiments ran on a copy in
`…/scratchpad/lane-d/proto`. Every `Model` loaded the copy's `build/libmayaz.so`.

**Tools:** `.venv-ref` Python (onnxruntime 1.32.0, tokenizers 0.23.3, numpy 2.5.5).

**What I did not run:**
- no benchmarks and no new timing claims
- no full `ilk check`
- no concurrent GPU test (see D2)

My scripts are in this session's scratchpad: `d_import.py`, `d_close.py`, `d_fidelity.py`, `d_edges.py`,
`d_novk.py`, `d_capi.py` and `d_weights.py`.

**Evidence labels:** `[CODE]` path:line in the frozen tree, `[RUN]` command and key output, `[FILE]` notes or
ledger, `[SPEC]` quote.

## 1. Incentive (Hypothesis)

The author built the kernel and also wrote the claims about it, under time pressure and with a strong story:
"0.77 ms", "GPU 2.4×", and "every finding became evidence". Defects are most likely in the places that story
doesn't look at:

- **The Python boundary.** The checker never sees it: `\ev` runs `ilk_decide` on token rows. `demo.py` sets up
  `sys.path` before it calls anything.
- **Process-level state.** This means the GPU context, thread safety, lifetime, and Vulkan being absent. The
  evidence runs one handle at a time in one process with a working GPU.
- **Numbers quoted from runs that were never committed.** Examples are the long-input GPU table, the onnxruntime
  baselines and the demo timings. Notes can also cite files that don't contain the numbers.
- **Gates that print a failure but don't fail.**
- **Repository contents that only work on this machine:** `/var/lib` paths, a venv that isn't committed, and a
  toolchain pin that is incomplete.

The kernel's numerical fidelity was the most likely place to find nothing, and I found nothing there (see the last
section).

## 2. Adversarial Attack (Falsification)

### D1 [risky] `Model.decide` fails on every call unless the caller has already put `refs/mayaz-src/src` on `sys.path`

**Claim:** the module docstring's primary API, `m = Model(); m.decide(...)` (`mayaz_ctypes.py:3-4`), does not work
when it is called directly.

**Evidence:**
- [CODE] `mayaz_ctypes.py:111-114` imports `mayaz.model.render`, `mayaz.model.tournament`, `mayaz.runtime` and
  `mayaz.text` first. Only then does line 115 call `self._encoder()`, which is the one place that inserts the path
  (`:104`).
- [CODE] `demo.py:6` inserts the path itself, which hides the bug.
- [RUN] `d_import.py` imports only `mayaz_ctypes`:

  ```
  first call FAILED: ModuleNotFoundError No module named 'mayaz'
  second call FAILED: ModuleNotFoundError No module named 'mayaz'
  after explicit _encoder(): {'choice': 'false', ...}
  ```

- The failure can also be silent. If another `mayaz` package is importable (for example a pip-installed upstream),
  the first call uses it. That copy is not the vendored renderer the golden set was made with.
- A side effect: `decide()` imports `mayaz.runtime`, which imports `onnxruntime` (`refs/.../runtime.py:13`) just
  for a 5-line softmax and `temperature_for`. The "primitive" therefore has a hard runtime dependency on
  onnxruntime.

**Reproduce:** `python -I d_import.py <copy>/proto`

**Fix:**
- Insert the path at module import, or call `self._encoder()` before the imports. Better, import the four upstream
  functions once at the top.
- Inline `softmax` and `temperature_for` (8 lines), so that onnxruntime is not needed at decision time.

### D2 [risky] The GPU state is process-global, but the boundary promises "one call at a time per Model" and enforces nothing; the reference holds a lock

**Claim:** two `Model(engine="agx"|"auto")` objects used from two threads share one `VkCommandBuffer`, fence and
query pool. That is undefined behavior under Vulkan's external-synchronization rules. The boundary's docstring
misstates the rule, and there is no lock.

**Evidence:**
- [CODE] `build/c99.c:69-73` and `:105-106`: `agx_default()` returns a static singleton `agx_g`. `agx_k` is static
  too.
- [CODE] `:142-148` and `:174-186`: every `decide_agx` begins and submits *the same* `g->cb`, resets the same query
  pool, and waits on and resets the same `g->fence`.
- [CODE] `:150-160`: pipelines are created lazily into `g->pipe[]` without a lock.
- The store states the real rule. [CODE] `mayaz.ilk:1410-1411`: "one call at a time per **process** (one GPU
  command buffer)". The boundary says otherwise. [CODE] `mayaz_ctypes.py:81`: "One call at a time per **Model**: the
  arena belongs to the handle".
- `ctypes.CDLL` releases the GIL during foreign calls; counsel F2 demonstrated the concurrency on the CPU handle.
- The thing this boundary replaces serializes its calls. [CODE] `refs/mayaz-src/src/mayaz/inference.py:68,72`:
  `self.lock = threading.Lock()` wraps every `session.run`.
- Counsel F2 (one CPU handle shared by two threads gives NaN or wrong logits) was converted into documentation
  only: there is still no lock.

**Not run, deliberately:** a concurrent two-handle GPU test on a shared machine risks a GPU fault or a firmware
reset. Suggested repro for the defense, under `timeout 60`: two threads, two `Model(engine="agx")` objects,
alternating 004 and 020, 200 calls each, comparing against `items.jsonl`.

**Fix:**
- A module-level `threading.Lock` held around every call of a GPU engine.
- A per-`Model` lock for the CPU engine.
- Or make the GPU context per handle (its own command pool, buffer, fence and query pool).

### D3 [risky] `engine="auto"` (and `"agx"`) aborts the Python process when Vulkan is unavailable, instead of falling back to the CPU

**Evidence:**
- [CODE] `c99.c:70`: `AGX_CK` calls `abort()` on any `VkResult`. `:77`: `vkCreateInstance` is checked that way.
- So the Python fallback in `mayaz_ctypes.py:57-59` (`if not self.ag: raise RuntimeError`) is unreachable for this
  failure.
- The C router was written for a CPU-only case. [CODE] `mayaz.ilk:1501`, the `decide_auto` `\cap`: "ag may be NULL
  (CPU only)". The boundary never passes NULL.
- [RUN] `VK_DRIVER_FILES=/nonexistent.json VK_ICD_FILENAMES=/nonexistent.json python d_novk.py <copy> auto`:

  ```
  agx: vkCreateInstance(&ici, NULL, &g->inst) -> -9
  timeout: the monitored command dumped core      engine=auto exit=134
  ```

  `agx` behaves the same way.
- `readelf -d build/libmayaz.so` shows `NEEDED libvulkan.so.1`. So even `engine="cpu"` cannot load without the
  Vulkan loader.
- `agx_default` also ignores the count from `vkEnumeratePhysicalDevices` and a memory-type search that finds
  nothing (`:78`, `:93`). That is lane C's area, but `auto` exposes it at the boundary.

**Fix:**
- Make `agx_default` and `mayaz_agx_open` return NULL on any Vulkan error.
- Make `Model(engine="auto")` catch that and run with `ag=None`.
- Optionally `dlopen` libvulkan lazily, so the CPU tier has no Vulkan link dependency.

### D4 [risky] Handle lifetime: use after `close()` segfaults the interpreter, and handles are never freed automatically

**Evidence:**
- [CODE] `mayaz_ctypes.py:72-78`: `close()` sets `self.m = None`. `logits_raw` (`:80-95`) and `poison` (`:65-70`)
  then pass NULL to C, which dereferences it (`c99.c:365-370`, `:821`).
- [RUN] `d_close.py <copy> logits`: exit 139 (SIGSEGV, core dumped). `d_close.py <copy> poison`: exit 139. A double
  `close` is fine.
- There is no `__del__`, `weakref.finalize` or context manager. A CPU `Model` holds about 118 MB: 70.9 MB of packed
  weights plus a 47 MB arena sized for `MAXL` (`c99.c:810-812`). A GPU handle adds about 146 MB more in unified
  memory (`:195-198`).
- If `mayaz_agx_open` fails, `__init__` raises without closing `self.m` (`:57-59`). `mayaz_agx_open` itself leaks
  `G` and any partial buffers on failure (`c99.c:197`).

**Fix:**
- Raise `ValueError("closed")` when `self.m` is None.
- Add `__enter__`/`__exit__` and `weakref.finalize(self, ...)`.
- Close in the error path of `__init__`.

### D5 [nit] The boundary claims parity with the reference *server*, but it has none of the server's request validation

**Claim:** [CODE] `mayaz_ctypes.py:7`: "Text goes through the upstream MayaZ renderer … exactly as the reference
server does." The rendering matches, as I verified. The server's checks are absent.

**Evidence:**
- [CODE] `refs/mayaz-src/server/app/schemas.py:9-13,34-53`:
  - `type ∈ {choice, score, noul}`
  - 2 ≤ K ≤ 256
  - duplicate keys rejected
  - `<OPT>`/`</OPT>` rejected
  - state ≤ 20,000 characters, question 1 to 1,000 characters, key ≤ 80, description ≤ 500
- [RUN] `d_edges.py`:
  - Duplicate keys `[("a","x"),("a","y"),("b",None)]` silently drop the first option: K = 3 in, 2 probabilities
    out. The upstream *library* does the same; the server would answer 422.
  - Empty options give `TypeError: opt_start: expected a 1-d integer array, got float64` (the `_i32` dtype check
    fires on `np.asarray([])`). The reference says `ValueError: need at least 2 options`.
  - An unknown type (`"pick"`) is accepted.
  - The result has no `tokens` key (the reference has one).
  - `MAYAZ_MAX_TOKENS` is ignored. That is harmless for 17M at its default of 1,536, but it is a divergence.

**Fix:** say "as `mayaz.inference.Model.decide` does (no request validation)", or port the five server checks
(about 15 lines).

### D6 [risky] Evidence gap: every driver is certified only up to L = 565, and the long-input GPU claims rest on files that were never committed

**Claim:** `MAXL` is 1,536 and `auto` routes everything from 289 tokens to the GPU. But the ledger's driver evidence
covers 22 hand-written synthetic fixtures. Only one of them (synthetic/020, 565 tokens) is above 289, so the GPU
path in the ledger is exercised at a single padded length, Lp = 576.

**Evidence:**
- [FILE] `ledger.json`, cells `decide`, `decide_agx` and `decide_auto`: 506 cases each, made of golden 22,
  golden-poisoned 22 and pairs 462. Nothing else.
- [FILE] `refs/mayaz-src/tests/fixtures/README.md`: "22 synthetic items written by hand… no text from any
  third-party dataset."
- The GPU note claims "6 new rendered items, 307 to 1,535 tokens … both engines within 1e-5" (GPU note:43) and gives
  four latency rows (307, 506, 1015 and 1535 tokens; GPU note:53-57). Neither the items nor any output appears in
  `golden/`, `notes/` or the ledger: [RUN] `grep -rn '1535|1015|144.8|60.6|11.87|16.96'` matches nothing relevant.
- [CODE] `mayaz.ilk:1493-1495` justifies `MAYAZ_GPU_FROM` with "1.06x at 307, 1.43x at 506, 2.08x at 1015, 2.39x
  at 1535 (notes/bench-latency-*.txt …)". Those files contain only the 22 golden items (23 to 565 tokens). The
  citation is false.
- The crossover constant was picked from two items with different K (272/64 and 307/4).

**What I could and could not falsify.** I could not break the substance.
- [RUN] `d_fidelity.py`: 8 new items made from real prose (the model and repo READMEs), CJK, Arabic and emoji, and a
  JSON state. L was 246 to 1,536, K up to 64, and the maximum position 511. With the arena poisoned before every
  call, the worst |Δlogit| against onnxruntime fp32 was 7.21e-6 (cpu), 7.39e-6 (agx) and 7.39e-6 (auto), with 0
  flips.
- [RUN] The same items mixed with the golden set, shuffled three times on one handle per engine (90 calls each):
  0 over 1e-4, worst 8.94e-6.
- [RUN] `d_edges.py`, routing at L = 287, 288, 289 and 290: auto is bitwise equal to cpu for L ≤ 288 and differs
  from 289 on (the GPU). All four are within 6.4e-6 of onnxruntime.

**Severity:** the claim is true, but the repository cannot show it, and it cites evidence that isn't there.

**Fix:**
- Commit the long items as a second golden file (`golden/long.jsonl`) plus `items.bin`.
- Add them to the drivers' `\ev`. Add an L = 288/289 pair.
- Commit the bench output that the long-input table came from, and correct the citation in `mayaz.ilk`.

### D7 [risky] `ilk bud` cannot fail on a driver budget

**Evidence:**
- [CODE] `ilk/bud.py:109` calls `_report(...)` for the golden driver workloads and **discards** its return value.
  Only cell workloads add to `over` (`:116`), and `run()` returns `1 if over else 0` (`:118`), which `ilk.py:1131`
  passes to `sys.exit`.
- [FILE] `notes/bud-drivers.txt:4-5` prints `decide_agx … ≤ 1000 µs OVER (bound 2191.0µ)` and `≤ 2500 µs OVER`. The
  command still exits 0.
- The ledger keeps the numbers, so the GPU note is right that "the ledger says so". But the gate that `\bud` is
  supposed to be doesn't gate.
- Smaller points: `best = min(...)` over all tiers (`:125`) passes a budget if *any* tier meets it, bound or not.
  Driver rows include ctypes and `_i32` list conversion on every call (`:107`, acknowledged in the comment).

**Fix:** `over += _report(...)` at `:109`. Compare the budget with the bound tier's figure, not with the minimum.

### D8 [nit] The energy method can't separate the engines at 71 tokens, but the note does

**Evidence:**
- [CODE] `bench/bench.c:133-145`:
  - It measures idle for N seconds, *then* under load for N seconds, as one run.
  - It reads `hwmon0/power1_input` with the hwmon index hardcoded (`:64`). On this boot that sensor is
    `macsmc_hwmon` "Total System Power", which includes the display and SSD. "NAND °C" is the flash temperature,
    not the SoC.
  - `readl` returns −1 on failure, and that −1 would be averaged in silently.
- [FILE] `notes/bench-energy-engines.txt`: "idle" moved between 9.23, 10.45, 11.13 and 10.42 W across back-to-back
  runs. That is a 1.9 W drift, against 1.54 W in `bench-energy.txt`.
- Recomputed with the observed idle range (12 s each):

  | engine (71 tokens) | loaded | calls | energy above idle |
  |---|---|---|---|
  | cpu | 16.19 W | 6,532 | **9.3–12.8 mJ** |
  | agx | 14.73 W | 3,806 | **11.4–17.3 mJ** |

  The ranges overlap.
- GPU note:66-68 marks energy as "indicative only", but then concludes "At 71 tokens the CPU is cheaper: 9.3 mJ
  against 13.6 mJ". That conclusion is not established at this noise level.

**Fix:**
- Interleave idle and load windows (for example 5 × 2 s each) and report the spread.
- Find the hwmon device by `name`/`label`.
- Fail when `readl` returns −1.

### D9 [nit] The bench prints a "gpu µs" column that is always zero

**Evidence:**
- [FILE] `notes/bench-latency-agx.txt:4-25`: every row reads `0.0`.
- [CODE] `bench.c:113,124` prints `agx_last_gpu_us`. `c99.c:184-186` computes it from timestamps that the GPU note
  itself says read back as zero (GPU note:75).
- A committed measurement column that is constant zero reads like data.

**Fix:** print "n/a" unless `timestampValidBits > 0` and t1 > t0, or drop the column.

### D10 [nit] The `duo` capacity claim has no two-core control, and the mode checks nothing

**Evidence:**
- [CODE] `bench.c:93-111`:
  - The GPU lane runs on its own host thread on core 5 (`:99`), so "together" means core 4 plus core 5 plus the GPU.
  - "2.3× the CPU alone" (GPU note:62) uses a one-core baseline. There is no CPU-on-cores-4-and-5 run. Core 4 and
    core 5 are in the same P-cluster and share its AMX and DRAM path, so the right control isn't obvious, and
    that's why it should be measured.
  - The `z` outputs are never compared with the reference.
  - An unknown item id dereferences NULL (`:96`, `:107`), and the results of `mayaz_open(m2)` and
    `mayaz_agx_open(m2)` are never checked (`:97-98`).
- Arithmetic check: 122.8 / 54.2 = 2.27, which matches the stated 2.3×.

**Fix:** add a `duo cpu cpu` control, compare the logits from both lanes with the reference, and add the NULL
checks.

### D11 [nit] Measurement scope: the headline numbers are kernel-only and in-cache; the end-to-end figures come from single samples that were never committed

**Evidence:**
- [CODE] `bench.c:117-123`: it runs one pre-rendered row 5 + 50 times on a warm handle.
  - "p90" is `ts[45]` of 50, which is the 92nd percentile (nearest-rank p90 would be `ts[44]`).
  - The median is the upper median.
  - The CPU ran at the cpufreq policy maximum of 2,988 MHz (`scaling_max_freq` 2988000; `cpuinfo_max_freq`
    3204000).
- None of this is wrong, and the notes do say "C bench". But the user's request was for a "directly callable"
  primitive.
- [CODE] `demo.py:29-30` times **one** call per case, and that output isn't committed. So "1.4–2.0 ms including
  tokenizing, against 8.5–14.2 ms" (index:59-60) can't be verified.
- The "onnxruntime (1 thread)" label (`demo.py:36`) is the reference *server* path:
  - It runs with the ORT arena and memory patterns disabled.
  - It calls `malloc_trim(0)` after every pass (`refs/.../runtime.py:25-26,62-63`), a setting chosen for a 512 MB
    box.
  - So that ratio is partly memory policy, not speed.
- The `baseline.py` onnxruntime table (index:54-57, default arena) is the fairer comparison. Its output isn't
  committed either.

**Fix:**
- Commit the baseline, demo and long-input bench outputs under `notes/`.
- Time the demo as the median of at least 20 calls.
- Relabel the demo's reference as "reference server path".

### D12 [nit] The toolchain pin is described as per-record and complete; it is neither

**Evidence:**
- [CODE] `ilk/ilk.py:924-942`: `toolchain()` (docstring: "every tool whose output or judgement a PASS depends on")
  records gcc, as, objdump, python, numpy, the kernel, the CPU, scipy and the `ilk.py` hash. It omits:
  - `glslc`/shaderc, which compiles every `\agx` cell
  - the mesa/Asahi Vulkan driver (here `mesa-aurora 26.3.0_devel`)
  - onnxruntime and tokenizers, which produced the golden logits that `decide`'s `\law` points to
- [CODE] `:948`: `led["toolchain"] = toolchain()` overwrites **one top-level field** on every partial
  `check --col X`.
- [RUN] Cell records carry no toolchain key (`'toolchain' in json.dumps(L['cells'])` → False). History records hold
  only `at`, `cmd`, `only`, `generator` and `failed`.
- So "every check record" (lessons:142-143) and "Each record carries … the toolchain pin" (index:29-30) are false.
  You can't answer "which driver produced this `\agx` PASS".

**Fix:** store the pin, with glslc, mesa, onnxruntime and tokenizers added, inside each cell record when it is
checked, and in each history entry.

### D13 [nit] The repository can't be rebuilt or re-checked from a clean clone, though several parts are reproducible

**Missing:**
- `.venv-ref` isn't committed, and there's no requirements or lock file for it. It needs numpy, scipy, onnx,
  onnxruntime and tokenizers. Every "Reproduce" block uses `.venv-ref/bin/python`.
- The model must sit at `/var/lib/shared-models/decision/MayaZ-17M/`. It is hardcoded in `mayaz_ctypes.py:21`,
  `ref/spec.py:33`, `ref/golden.py:27`, `ref/baseline.py:16`, `demo.py:23-25` and `mayaz.ilk:7`.
- [RUN] `sha256` shows the tokenizer (9fd55248…) and the temperatures (492dd680…) are byte-identical to the copies
  committed under `refs/mayaz-src/`. Yet `Model()` reads `MODEL_DIR/temperatures.json` at construction (`:62`), so
  even `logits()` fails without `/var/lib`.
- `bench.c` needs `cwd = bench/` (`../golden/...`, `:81,83`) and hardcodes `hwmon0` and `cpu4`.

**Reproducible, verified:**
- `bench/bench` rebuilds **bit-identically** from `bench.c` with the documented command.
- `export_items.py` regenerates `items.bin` bit-identically.
- A fresh export from the ONNX equals the committed `golden/weights.f32` byte for byte (sha 839e7eeb…). The ONNX
  matches the sha256 pinned in `refs/mayaz-src/server/app/models.json` (0a0a9827…).
- The C-level latency and |Δlogit| check therefore runs from committed files alone, given the M1 hardware and
  libvulkan.

**Fix:**
- Commit `requirements-ref.txt` with exact versions.
- Default `MODEL_DIR` to the committed `refs` copies (or an environment variable).
- Make `bench.c` take the golden directory as an argument.

### D14 [nit] Repository hygiene

**What's committed:**
- [RUN] `git ls-files proto` lists 194 files:
  - 4 `.pyc` files (`__pycache__/` under the root, `ilk/` and `ref/`)
  - 13 ELF binaries: `bench/bench`, 7 probes, and 5 `.so` files including `counsel/frozen` and `counsel/rebuild`
  - generated `build/*` files
  - the 70.7 MB `golden/weights.f32`, which can be derived exactly (D13). `.git` is 78 MB.
- `.gitignore` (root) ignores only `/repos/bend`.
- The counsel snapshots are justified as evidence. The `.pyc` files, the probe binaries and `bench/bench` are not.
- `counsel/request.md` embeds absolute `/home/tom/...` paths. That's harmless locally, but it is worth knowing
  before the repository is ever published.
- `refs/mayaz-src` records version 1.0.0 but no upstream commit.

**Licenses:** fine.
- MayaZ code and weights are MIT, "ACL Research"; the LICENSE is committed at `refs/mayaz-src/LICENSE`, identical to
  the model directory's LICENSE.
- The Khronos headers are `Apache-2.0 OR MIT`, with `LICENSE.md` committed and SPDX tags in the headers.
- Nit: `weights.f32` has no license file next to it. The model card lists the base model,
  `jhu-clsp/ettin-encoder-17m`, as MIT, and its notice isn't in `proto/`.

**Fix:**
- Ignore `__pycache__/`, `probes/*` binaries, `bench/bench` and (optionally) `golden/weights.f32`, regenerated with
  `spec.py --export`.
- Add a NOTICE file next to `golden/`.

### D15 [nit] `ref/precision.py` says "compute in float32", but it computes in float64 from layer 0 onward

**Evidence:**
- [RUN] I wrapped `spec.layer` and called `spec.forward(..., dtype=np.float32)`: `layer in float32 out float64`
  once, then 7 × `float64 → float64`, and the logits came out float64.
- The cause, under numpy 2 type promotion (NEP 50):
  - `q @ k.T / np.sqrt(HD)` divides by a `np.float64` scalar (`spec.py:90`).
  - `np.vectorize(erf)` returns float64 (`spec.py:61`).
- So the fp16 estimate behind "an fp16-weight tier … about 3e-3 in logits" (index:118) is fp16 weights with float64
  activations. That output isn't committed either.

**Fix:** cast inside `spec.forward` when `dtype` is given, and commit the precision outputs.

### D16 [nit] The C probability API is exported but not evidenced

**Evidence:**
- `mayaz_decide_ids` (`mayaz.ilk:1565-1575`) is the C entry point that returns probabilities. It appears in no
  `\ev`.
- [RUN] `d_capi.py`: its probabilities match the golden onnxruntime probabilities on all 22 items to within
  1.61e-6, so it works. But it can only use the CPU engine: there's no GPU or auto variant.

**Fix:** add a `\ev` line for it, or say it is CPU-only and unchecked.

## 3. Simplicity (Stability)

The fixes that matter are small and local. None of them touches a numerical cell.

- D1: move one import block, or call `_encoder()` first. About 3 lines.
- D2: one module lock for GPU engines and one per-`Model` lock. About 8 lines. Matches upstream `inference.py:68`.
- D3: replace `abort()` with `return NULL` in `agx_default` and `mayaz_agx_open`, and fall back to `ag=None` in
  Python. About 15 lines.
- D4: a closed-handle guard, plus `__enter__`/`__exit__` and a finalizer. About 10 lines.
- D7: `over += _report(...)`. 1 line.
- D6: a data-only change: commit long items and outputs, and fix one citation.
- D12: move `toolchain()` into each cell record, and add glslc, mesa, onnxruntime and tokenizers. About 10 lines.

D5, D8-D11 and D13-D16 are documentation or harness polish. The one design-level item is the GPU context being a
process singleton (D2). A lock is simpler than a per-handle Vulkan context, and enough for a prototype.

## 4. Reversibility (Safety)

- Every fix above is additive or local, and can be reverted with git.
- The only behavior changes:
  - `auto` without Vulkan falls back to the CPU instead of aborting, which is strictly safer.
  - A lock serializes concurrent callers. That is lower throughput for misuse that is currently undefined.
- **Risk to the numbers:** none. No cell, law or binding changes, so the ledger's 38 PASS cell records stay valid.
- After D1 and D4, re-run `demo.py`, `d_fidelity.py` and the 462-pair evidence as a regression check.
- Making `golden/weights.f32` untracked is safe only together with D13's regeneration step, and it doesn't shrink
  existing history (78 MB already in `.git`).

## Claims audit

| claim | note:line | verdict | evidence |
|---|---|---|---|
| store is 1,576 lines, 19 columns | lessons:11 | true | `wc -l` 1576; 19 `-- col` |
| 38 machine cells across three tiers | lessons:12 | true | ledger: 16 c99 + 9 t8103 + 13 agx, all pass |
| ilk.py 1,137 lines, bud.py 132 | lessons:17 | true | `wc -l` |
| 51 check runs, 6 with failures | lessons:19 | true | ledger history: 51 `check`, 6 `failed > 0` |
| ~1.6 × 10¹⁰ exhaustive cases (2 macros × 3 tiers) | lessons:19-20 | true | (1,118,743,637 + 4,278,190,083) × 3 = 1.62e10 |
| about 8 minutes per full check | lessons:19 | unverifiable | not recorded in history |
| 29 counsel findings, 8 attack scripts | lessons:21 | true | `report.md` F1–F29; 8 `attack_*.py` |
| the c99 driver at 6.7e-6 proved the plan | lessons:31 | unverifiable | historical; not in ledger |
| CPU and GPU exp both at 1.9 ulp | lessons:55; GPU:39 | true | ledger expneg/t8103, c99, agx: "max 1.9 ulp", rel 2.21e-7 |
| pairs evidence failed 3/462 on the frozen pre-fix build | lessons:139-140 | unverifiable | not in ledger history; consistent with counsel F1 |
| toolchain pin goes into "every check record" | lessons:142-143 | **false** | one top-level field, overwritten each run (D12) |
| 18 MB of weights per decision, 12 MB L2 | lessons:148; index:76-77 | true | 8 × 557,056 floats = 17.8 MB (+1.3 MB head) |
| "the lens showed DRAM-bound weight streaming" / short decisions "bound by weight streaming, not arithmetic" | lessons:148; index:76 | **overstated** | `profile.txt`: gemm 486.5 µs at Lq 32 → 1,068 µs at Lq 80 with the same 19 MB of weights. Time rose 2.2× for 2.5× the columns, so it isn't flat, as pure bandwidth-bound would be. The implied stream rate falls from 39 to 18 GB/s. In context AMX does about 0.65–0.75 TFLOP/s (about 314 MFLOP in 486.5 µs, about 794 MFLOP in 1,068 µs) against 1.25 L2-warm in bud, so memory matters, but "DRAM-bound" isn't shown. |
| decide_auto looked 400 µs slower; "interleaved, they're identical" | lessons:157-158 | unverifiable / contradicted by committed data | ledger bud: auto/004 888 µs vs decide/004 826 µs (+7.5%); no interleaved run committed |
| GPU 0.32 cold vs 0.70 TFLOP/s warm | lessons:159; GPU:79 | unverifiable | probe output not committed |
| background load 9–11 W | lessons:160; GPU:66 | true | `bench-energy-engines.txt` idle 9.23–11.13 W |
| driver returns zero timestamps | lessons:165; GPU:75 | true | `bench-latency-agx.txt` gpu µs = 0.0 throughout (D9) |
| softmax 321 → 68 µs | lessons:168; GPU:94 | partly | 68.7 µs in `agx-stages-565.txt`; 321 not committed |
| ln 178 → 47 µs | GPU:93 | **contradicted** | `agx-stages-565.txt:5`: `ln L=576 54.2 µs` |
| headers Apache-2.0/MIT | GPU:12 | true | `LICENSE.md`; SPDX `Apache-2.0 OR MIT` |
| `_agx_host` 151 lines; decide_agx 78 lines; 229 lines of GLSL | GPU:26,28,31 | true | tier line counts from `mayaz.ilk`: 151 / 78 / 229 |
| gemm 42 cases | GPU:38 | true | ledger gemm/agx cases 42 |
| gelu max abs 3.8e-7, rel 6.7e-6 | GPU:40 | true | ledger gelu/agx: 3.84e-7, 6.67e-6 (note: "max 110.0 ulp" not mentioned) |
| decide_agx 8.1e-6, decide_auto 8.9e-6, 0 flips | GPU:41-42 | true | worst_excess −9.189e-5 / −9.106e-5 at tol 1e-4 |
| 6 new items, 307–1,535 tokens, both engines within 1e-5 | GPU:43 | unverifiable from files; **reproduced** | not committed (D6); my 8 new items to L = 1,536: ≤ 7.39e-6 on both engines |
| latency 23/2, 71/5, 272/64, 565/6 (CPU and GPU) | GPU:50-55 | true | `bench-latency-cpu.txt` / `-agx.txt` (767.9/2174.9, 1794.7/3107.2, 6448.7/7487.6, 18658.1/14133.0 µs) |
| latency 307/4, 506/6, 1015/40, 1535/64 | GPU:53-57 | unverifiable | not in any committed file; `mayaz.ilk:1495` cites `notes/bench-latency-*.txt`, which don't contain them |
| crossover about 300 tokens | GPU:59 | plausible, thin | two data points with different K (272/64, 307/4); 307 not committed |
| GPU lead 2.4× at 1,535 "because attention is quadratic" | GPU:59-60 | unverifiable (causal) | no per-stage breakdown at 1,535 committed |
| duo: 54 + 71 → 123/s, 2.3×; 71 tokens 867 vs 543/s | GPU:62-63 | numbers true; **overstated** framing | `bench-duo-*.txt` match; baseline is one core, no 2-core control (D10) |
| 565: 116 vs 122 mJ; 71: CPU cheaper, 9.3 vs 13.6 mJ | GPU:67-68 | numbers true; **overstated** conclusion | idle drift gives CPU 9.3–12.8 and GPU 11.4–17.3 mJ (D8) |
| decide_auto meets ≤ 1 / 2.5 / 16 ms; decide_agx over on short inputs | GPU:69-70 | true | ledger bud 888 / 1845 / 14544 µs; agx 2191 / 3295 µs |
| ~100–300 µs per submit, ~5 µs per dispatch | GPU:76 | unverifiable | probe output not committed |
| ~210 dispatches, ~110 barriers | GPU:77 | true (≈) | counted in `c99.c:440-488`: 211 dispatches, about 103 barriers |
| scalar FMA 0.95, cooperative 2.28 TFLOP/s; split-K 77 → 25 µs | GPU:78-79,83 | unverifiable | probe outputs not committed |
| about 0.8 TFLOP/s warm on 576×768×256 | GPU:85-86 | true | `agx-stages-565.txt`: 270.5 µs → 0.84 TFLOP/s (includes 1/16 of a submit) |
| 565 tokens: 18.2 → 14.1 ms | GPU:96 | half | 14.13 ms committed; 18.2 not |
| 12 of 13 GPU cells passed first time | GPU:102-103 | unverifiable | history has counts, not cells |
| the `\agx` tier's reproduce block | GPU:120-128 | partly | `.venv-ref` not committed (D13); the bench command builds |
| 14 columns; ilk.py 984 lines; libmayaz.so 72 KB exporting 3 symbols | index:14,23,26 | **stale** at HEAD | now 19 columns, 1,137 lines, 143 KB with GPU symbols (the 18:45 snapshot was correct then) |
| each record carries the toolchain pin | index:29-30 | **false** | D12 |
| fidelity against onnxruntime 1.32 | index:37 | true | venv onnxruntime 1.32.0 |
| 22 golden items, 23–565 tokens, 2–64 options, 8.9e-6, 0 flips | index:41 | true | ledger; `items.jsonl` |
| counsel's 17 items: 2.3e-5, 0 flips (pre-fix) | index:44 | true | `report.md` F28 |
| text-level demo: max \|Δprob\| ≤ 1.1e-6 | index:45 | **false at HEAD** (immaterial) | [RUN] `demo.py` on the copy: 8.5e-7, 2.2e-7, **1.4e-6** |
| expneg 1.12e9 values, ≤ 1.9 ulp; gelu 4.28e9, abs 3.8e-7 | index:46-47 | true | ledger case counts 1,118,743,637 and 4,278,190,083 |
| 9 `\t8103` cells, all leaves | index:48 | true | ledger: 9 t8103 records, each with `cap` pass |
| interlinear 0.77 / 1.79 / 6.34 / 18.0 ms | index:54-57 | true | `bench-latency.txt` 768.4 / 1790.7 / 6343.5 / 18007.1 µs |
| onnxruntime 4.12 / 11.21 / 124.7 ms (1 thread), 1.96 / 4.23 / 42.0 ms (4 threads) | index:54-57 | unverifiable | `baseline.py` output not committed |
| text in, distribution out: 1.4–2.0 vs 8.5–14.2 ms | index:59-60 | unverifiable | n = 1 per case, not committed; the reference is the memory-guarded server path (D11) |
| sustained 120 s, flat 559/s, 1.79 ms, 2,988 MHz, about 10.3 W, no throttling | index:61-62 | true (≈) | 120 rows, mean 558.9/s (min 535 at s 115), mean 10.24 W; 2,988 MHz is the policy maximum |
| 12.8 mJ, 78 decisions/J above idle | index:63 | true | `bench-energy.txt` |
| `mayaz_open` 23–55 ms | index:64 | upper bound unverifiable | committed values 22.7–46.0 ms |
| budgets ≤ 1, ≤ 2.5, ≤ 25 ms, ≥ 500/s, ≤ 20 mJ all met | index:65-66 | true | ledger bud; sustain ≥ 535/s; 12.8 mJ |
| profile shares (23: 61 / 23 / 3 / 13 %, …) | index:72-74 | true (rounding) | `profile.txt` (23 tokens: rest is 14.1%) |
| AMX 1.25–1.34 TFLOP/s; peak 1.49 | index:77-78 | true for L2-warm cells; peak unverifiable | `bud.txt`: 30.3 µs and 169.7 µs give 1.25 and 1.33; peak probe not committed |
| fp16-weight tier at about 3e-3 in logits | index:118 | unverifiable; method flawed | precision output not committed; its "fp32 compute" is float64 (D15) |
| intelligence ceiling is the model's; demo misjudges | index:125-126 | true | [RUN] demo: release "false" 0.77; outage "0" (Routine) 0.49. Golden argmax = gold on 14/22, a figure no note reports |

## Checked and found sound

- **Fidelity at the boundary**, on items the golden set lacks. [RUN] `d_fidelity.py`, with real prose, long states
  (maximum position 511), L up to 1,536, K up to 64, unicode (CJK, Arabic, emoji, ﷽) and a JSON state. With a
  poisoned arena the maximum |Δlogit| against onnxruntime fp32 was 7.21e-6 (cpu), 7.39e-6 (agx) and 7.39e-6 (auto),
  with 0 flips. Shuffled order on one handle per engine (90 calls, golden items mixed in): worst 8.94e-6.
- **The routing threshold.** It is implemented as stated: at L = 288 auto is bitwise equal to cpu, and at 289 it is
  the GPU, both within 6.4e-6.
- **The probability distribution.** `decide` uses upstream `render_item`, `option_text`, `temperature_for` (fitted
  temperatures from the model directory) and `tournament`. Probabilities sum to 1, and keys and order match. [RUN]
  Against `mayaz.inference.Model.decide`, max |Δp| was ≤ 3.5e-6 on 10 items, including tournaments with K = 70 and
  K = 150, which matched to ≤ 5e-7. Edge cases also match the reference: K = 1, duplicate keys (same silent
  merge), state = None, question = "" and an unknown type.
- **The C API.** `mayaz_decide_ids` probabilities agree with golden onnxruntime to within 1.61e-6 on 22 items, and it
  refuses T ≤ 0 (counsel F20 fixed).
- **Arena state between calls** (counsel F1) is fixed for both engines in every order I tried.
- **`_i32` validation** (F19) and length cross-checks (F18) are in place. The C side refuses K = 0, K > 64,
  L > 1,536 and positions ≥ 512.
- **`bench.c` timing method.** It uses `CLOCK_MONOTONIC`, warms up before measuring, takes medians, and checks
  |Δlogit| against onnxruntime in the same run. The CPU and GPU rows use the same harness. `baseline.py` warms up
  and uses medians with default ORT options, a fair setup.
- **Reproducible artifacts.** `bench/bench` rebuilds bit-identically, `items.bin` regenerates bit-identically, and
  `golden/weights.f32` equals a fresh export from the ONNX. The ONNX matches the sha256 pinned in the vendored
  `models.json`.
- **Licenses.** MayaZ code and weights are MIT (LICENSE committed with the vendored source). The Khronos headers are
  `Apache-2.0 OR MIT` (LICENSE.md committed).
- **Note numbers that match committed files:** every number in the GPU note's evidence table except row 43, the
  four short or medium latency rows, the duo numbers, the energy figures, the ledger budgets, and the line counts
  (151 / 78 / 229).
