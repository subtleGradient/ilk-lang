Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Lane G: independent golf scoring

**Rater.** opus-5.5 (`claude-opus-5-5`) in OpenCode. This is the same model lineage as the implementing lane and as
opposing counsel, so what I failed to notice says little.

**Target.** `proto/` at HEAD 3fd3d5b, read from the frozen copy. The whole tree arrived in one commit (8dac1e2, 194
tracked files), so every Thing is `NEW`. Unless prefixed otherwise, code paths below are relative to `proto/`.

**What I ran.** Only read-only commands: `git ls-files`, `git log`, `readelf`, `nm`, `objdump`, `sha256sum`, `grep`,
and short `python3 -I` reads of the JSON files. I ran no benchmarks, no `ilk.py check` and no builds. Speed and
fidelity numbers are the author's. I checked that they agree with `notes/` and `ledger.json`; I did not reproduce them.

## Rubric mapping

### Thing Golf v3.1 (written for TS monorepo PRs)

- **"PR"**: the whole `proto/` tree compared with nothing, so every Thing gets `change = NEW` and Burden +2.
- **"Thing"**: one named unit:
  - a store column, or a group of columns that share a role
  - a driver
  - the `_api` surface together with the exported symbol table
  - one `ilk.py` subcommand, or a group of them
  - the ledger
  - the bench
  - the spec and golden set
  - a vendored tree
  - a class of committed binary artifacts
- **"prod"**: any caller of `build/libmayaz.so`, which means `mayaz_ctypes.Model` users, `demo.py` and
  `bench/bench`. Code on a decision path gets Safety +1.
- **"Exported API / public runtime surface"**: the dynamic symbols of `libmayaz.so` and `mayaz_ctypes.Model`.
  **"CLI command"**: an `ilk.py` subcommand. `bench` modes count as internal tooling and get no surface bump.
- **"Dependency"** covers:
  - the toolchain: gcc, binutils and glslc
  - `libvulkan.so.1` and the vendored Vulkan headers
  - the `.venv-ref` packages: numpy, scipy, onnx, onnxruntime and tokenizers
  - `refs/mayaz-src`
  - `/var/lib/shared-models`

  **"Cross-cutting"** means every cell, build or check depends on it. That covers the prelude, the ledger, the
  Vulkan runtime, the import of onnx by the law namespace, the weights and the vendored upstream.
- **"Tests / CI honesty"**: `\ev` lines, the golden, golden-poisoned and pairs runs, the exhaustive runs, counsel's
  scripts, and the ledger as the record of what passed.
- **"Removes safety / `any` casts"** maps to:
  - abort-on-error inside a library
  - an ABI declared by hand as `void *` in several places
  - `eval`'d strings as an evidence language
- **No PR-level bands.** The rubric file ends at the weights (`thing-golf.md:202`). I report the total, the per-axis
  split, and the part of the total that any greenfield tree would score anyway.

### Decision Golf v1.0 (written for negotiation)

- **Calibration vs Deafness**: was the decision made from measurement and from the consumer's stated needs, or from
  the author's assumptions? The user's brief asked for fidelity, useful intelligence, latency, a small understandable
  implementation, and use of the CPU, GPU and ANE through reverse-engineering work.
  - −2: the question went to the hardware (a probe), to an attacker, or to the intent holder.
  - −1: the decision serves the user's own words.
  - +1 or +2: decided by internal argument, by convenience, or from a warm-loop measurement that doesn't match how
    the primitive will be called.
  - +3: a half-measure.
- **Obscurity vs Exposure**: how much surface or claim the decision exposes to being wrong or attacked.
  - −2: we learn more than we expose (probes, attacks, poisoned evidence).
  - +1 to +3: new surface that nobody attacked, or claims wider than the evidence.
  - +5: overriding the intent holder's authority. I found no case.
- **Sovereignty vs Reactivity**: deliberate, or reactive and done by default.
  - +2: made under pressure or by habit.
  - +3: a reactive patch with no root cause.
  - −3: willingness to walk away, such as leaving `\ane` as a stated gap. That gap isn't one of the scored decisions.
- **Asymmetry vs Ruin**: is the downside capped?
  - −1: a fallback tier, opt-in use, or options kept open.
  - +1 to +4: relies on the environment being kind, such as a driver that never errors or callers who respect
    preconditions nobody enforces.
  - +10: unbounded downside. I found no case.
- **Fluidity vs Rigidity**: reversible, or locked in.
  - +2: a format lock-in, or something permanent in git history.
  - +1: a compile-time constant, or a grammar change.
  - −1: lets the evidence or the intent holder move first.
- **Scale.** Where a case was weaker than the rubric's canonical example, I used ±1 rather than the full bump.

## Thing Golf

Axis codes: S = Safety/Explosive, B = Burden, Ch = Chaos, Be = Betrayal, Co = Control-Freak. Every Thing is `NEW`.

| # | Thing | S | B | Ch | Be | Co | Bad | Reasons (one per axis) |
|---|---|---|---|---|---|---|---|---|
| 1 | `mayaz.ilk` store format and `_prelude` (AMX `.inst` macros, EXPV, GELUV, GEMM_BLOCK, D/NV/MAXL) | +1 | +4 | +1 | −1 | +2 | **7** | S: every cell expands the prelude macros on the decision path. B: NEW +2; cross-cutting +2 (every cell depends on it, and only `ilk.py` reads the bespoke format). Ch: law, ev and cap beside the code add structure (−1); one 1,576-line file mixes C, asm, GLSL, numpy and prose, and the 8-character margin leaks into asm labels (+2). Be: `@ratified no` and the `\ane — reason` gaps are honest (−1). Co: one prelude hash voids every machine cell on any macro edit (+2, deep coupling). |
| 2 | `gemm` column (c99, AMX t8103, agx) | +1 | +2 | 0 | 0 | +1 | **4** | S: runtime +1; undocumented AMX encodings with no runtime capability check, so a kernel without `apple_amx` gets SIGILL (+1); K = 1, odd K, aliasing and preemption (F25) evidence (−1). B: NEW. Ch: law and edge cases documented (−1), but the 384-instruction body can only be glossed by its first line (+1). Be: F16 precondition stated (−1); the `big` test is written in both the C grid and GLSL, and nothing checks they agree (+1). Co: a 13-integer signature (+1). |
| 3 | NEON cells: `ln`, `rope`, `softmax`, `colscale`, `geglu`, `expneg`, `gelu` | +1 | +2 | 0 | −1 | 0 | **2** | S: runtime +1; exported as `ilk_softmax` and the like while relying on free-text preconditions such as `ld ≥ ceil16(L)`, which an outside caller can break (+1); counsel's guards (`cbz`, M ≥ 1) (−1). B: NEW. Ch: tolerance and law rewrites documented (−1); 17M widths hard-coded: 256, 384, 8 × 64 (+1). Be: exhaustive evidence over every fp32 for the shared macros (−1). Co: none. |
| 4 | Input and head cells: `embed`, `rope_gather`, `bias`, `pool`, `bilin` | 0 | +2 | −1 | 0 | 0 | **1** | S: runtime +1; F1's root cause fixed, and the law now states the padding writes (−1). B: NEW. Ch: laws spell out the padding columns (−1). Be, Co: nothing notable. |
| 5 | `decide` (CPU driver) and the per-handle arena | +1 | +2 | +1 | −1 | 0 | **3** | S: runtime +1; input validation returns −1 to −3 (−1); "one call at a time per handle" is stated but not enforced, and counsel's F2 got NaN and finite-but-wrong results (+1). B: NEW. Ch: the local-layer pattern (layers 1, 2, 4, 5) and the 17M widths are inline, and the law is end-to-end only (+1). Be: golden-poisoned and pairs evidence was shown to fail on the pre-fix build (−1). |
| 6 | `_agx_host` GPU runtime | +2 | +4 | +1 | +2 | +1 | **10** | S: runtime +1; `AGX_CK` calls `abort()` in the host process on any VkResult, and the device count and memory type go unchecked [CODE] `mayaz.ilk:339`, `:347`, `:362` (+2); canary-guarded checker buffers and readonly inputs (−1). B: NEW +2; `libvulkan.so.1` becomes NEEDED by the whole library, including CPU-only callers (+2). Ch: timestamp code is kept although the driver returns zeros, so bench prints a `gpu µs 0.0` column (+1). Be: one process-global context and command buffer [CODE] `mayaz.ilk:338-340`, while `decide`'s `\cap` promises "separate handles share nothing" [CODE] `mayaz.ilk:1351`, and neither `decide_auto`'s `\cap` [CODE] `mayaz.ilk:1501` nor `mayaz_ctypes` repeats the one-call-per-process rule (+2). Co: a process singleton that every GPU handle goes through (+1). |
| 7 | `\agx` tier: 13 GLSL cells, generated recorders and wrappers | 0 | +4 | 0 | 0 | 0 | **4** | S: runtime +1; readonly inputs make a write to an input a compile error (−1). B: NEW +2; glslc and SPIR-V generation are required to build even the CPU library (+2). Ch: `$name` substitution (−1); grid expressions duplicated in C and GLSL (+1). Be: judged by the same laws, exhaustive runs included (−1); the toolchain pin omits glslc and the mesa/Asahi driver version (+1). |
| 8 | `decide_agx` | 0 | +2 | +1 | −1 | 0 | **2** | S: runtime +1; the same validation as the CPU driver (−1). B: NEW. Ch: a second hand-kept copy of the layer schedule, with `W()`/`TAKE()` macros (+1). Be: poisoned and pairs evidence, and the ledger reports OVER on short inputs (−1). |
| 9 | `decide_auto` (routing at 289 tokens) | +1 | +2 | 0 | 0 | 0 | **3** | S: runtime. B: NEW. Ch: the threshold's derivation is stated next to it. Be: `\in` cites the measured crossover (−1), but "faster for this length" was measured only in warm loops, while the notes record 100–300 µs GPU wake and a 0.32 → 0.70 TFLOP/s clock ramp (+1). |
| 10 | `_api` plus the exported symbol table of `libmayaz.so` | +1 | +4 | +2 | +1 | 0 | **8** | S: runtime +1; temperature guard for F20 (−1); 90 dynamic exports with no visibility control, and bound names resolve through the PLT, so `LD_PRELOAD` can replace a certified cell (+1). B: NEW +2, public surface +2. Ch: no header, so the ABI is declared by hand in three places, as `void *` throughout: generated C, `bench/bench.c:19-27` and `mayaz_ctypes.py:42-61` (+2). Be: two front doors with different guarantees (`mayaz_decide_ids` checks temperature; Python calls `ilk_decide` directly); the test hook `mayaz_poison`, 38 per-tier cells and the `agx_*` internals are all exported as if they were API (+1). |
| 11 | `mayaz_ctypes.Model` and `demo.py` | +1 | +4 | 0 | +1 | 0 | **6** | S: runtime +1; length and int32 checks for F18 and F19 (−1); hard-coded `/var/lib/shared-models/...` for the tokenizer and temperatures [CODE] `mayaz_ctypes.py:21` (+1). B: NEW +2, public Python API +2. Ch: clear docstring (−1); `sys.path.insert(0, …)` at the first text call [CODE] `mayaz_ctypes.py:104` (+1). Be: `decide()` takes the argmax with no finiteness check [CODE] `mayaz_ctypes.py:128-130`, so a future NaN becomes "choice = first key", which is the F1 symptom (+1). |
| 12 | `ilk.py align`, `view`, `across`, `extract` | 0 | +4 | −1 | 0 | 0 | **3** | S: read-only. B: NEW +2, CLI +2. Ch: one store with many readings, and `extract` keeps the edges as plain `.c`/`.s` (−1). |
| 13 | `ilk.py build` and the binding rule | 0 | +4 | 0 | +1 | 0 | **5** | S: refuses unchecked cells and stale driver bindings (−1), and decides what ships (+1). B: NEW +2, CLI +2. Ch: alias binding is simple (−1); a stale `build/bind.s` that binds everything to `__c99` sits beside the real binding (+1). Be: a stronger invariant (−1), but the stated guarantee [CODE] `ilk/ilk.py:21-24` is bypassed: `check` and `cap` rebuild the same `build/libmayaz.so`, with unpassed columns falling back to `"c99"` and no refusal [CODE] `ilk/ilk.py:568`, `:952`, `:1054` (+2). |
| 14 | `ilk.py check` (glossing checker and evidence language) | 0 | +4 | 0 | 0 | +1 | **5** | S: canaries, input-unchanged checks and aliasing cases (−1); overwrites the shipped `.so` as a side effect (+1). B: NEW +2, CLI +2. Ch: tests document edge cases (−1); `\ev` and `\law` are `eval`'d Python strings, with layout switches written as conditionals [CODE] `ilk/ilk.py:765-842` (+1). Be: evidence is shown to fail before it is trusted (−1); the toolchain pin is a single ledger-wide field, overwritten by every partial `--col` run and absent from the cell records (+1). Co: a full check takes about 8 minutes, and any prelude edit forces about 4 minutes of exhaustive re-checks (+1). |
| 15 | `ilk.py cap` (cage lint) | 0 | +4 | −1 | −1 | 0 | **2** | S: a static leaf, syscall and `adrp` lint (−1); also rewrites the `.so` (+1). B: NEW +2, CLI +2. Ch: structure (−1). Be: honest about what it doesn't check (−1). My disassembly spot check found that every bound t8103 cell saves the callee-saved registers it touches. |
| 16 | `ilk.py bud` and `profile` (`bud.py`, `libmayaz_prof.so`) | 0 | +4 | −1 | 0 | 0 | **3** | B: NEW +2, CLI +2. Ch: the profile lens builds a separate library, not the shipped one (−1). Be: the budgets were drafted after measuring (`decide_auto` ≤ 16 ms against 14.1–14.5 ms measured), but they are labeled UNRATIFIED (0). |
| 17 | `ledger.json` | 0 | +4 | −1 | 0 | 0 | **3** | B: NEW +2; cross-cutting state the build depends on (+2). Ch: a structured record (−1). Be: hash-pinned PASSes, the binding recorded per driver, and the 6 failing runs kept in history (−1); but the index note's "each record carries … the toolchain pin" doesn't match the file, and there is no undo (+1). |
| 18 | `bench/bench.c` and `export_items.py` | 0 | +2 | +1 | 0 | 0 | **3** | B: NEW, internal. Ch: the ABI is re-declared by hand (+1). Be: C-level timing without ctypes, and energy labeled indicative (−1); the dead `gpu µs` column (+1). |
| 19 | `ref/` executable spec and the golden set (`items.jsonl`, `items.bin`, `taps.npz`) | −1 | +4 | −1 | 0 | 0 | **2** | S: an independent oracle, onnxruntime in fp32 (−1). B: NEW +2; `law_namespace` imports `spec`, which imports `onnx` [CODE] `ilk/ilk.py:655`, `ref/spec.py:29`, so every check needs onnx from an unlocked `.venv-ref` (+2). Ch: documents behavior (−1). Be: independent oracle (−1); only one golden item is at or above 289 tokens (565), so `decide_auto`'s GPU branch rests on one item, and the 6 long items in the GPU note are not ledgered evidence (+1). |
| 20 | `golden/weights.f32` (70.7 MB) in git | 0 | +4 | −1 | +1 | 0 | **4** | B: NEW +2; permanent in history (+2; `.git` is 78 MB). Ch: `weights.toml` documents the layout (−1). Be: no sha256 for the weights or the source ONNX anywhere (store, toml or ledger), and `mayaz_open` checks only the size (+1). |
| 21 | Committed build products and binaries (`build/*.so`, `.s`, `.c`, `.spv`, `bind.s`, `libmayaz_prof.so`, probe and bench ELFs, `counsel/*/*.so`, `__pycache__/*.pyc`) | +1 | +3 | +2 | +1 | 0 | **7** | S: callers load the committed `build/libmayaz.so` by default, and nothing checks at checkout that it matches the store (+1). At 3fd3d5b it does match; I checked. B: NEW +2; generated files are tracked (+1). Ch: the stale `bind.s`, `.pyc` files, the 72 KB profile `.so` and the ELFs all sit beside the sources (+2). Be: a reader of `bind.s` would conclude the library is all C (+1). |
| 22 | `third_party/vulkan-headers-1.4.363` | 0 | +2 | −1 | 0 | 0 | **1** | B: NEW. Ch: the version is in the path, and the license is kept (−1). |
| 23 | `refs/mayaz-src` (vendored upstream) | +1 | +4 | +1 | −1 | 0 | **5** | S: the renderer and tournament run on the text path. B: NEW +2; the text path depends on it and on HF tokenizers (+2). Ch: a second, identical `tokenizer.json` that the boundary doesn't use (+1). Be: unpacked from a pinned tarball (−1). |
| 24 | `counsel/` (attacks, frozen snapshot, report) | −1 | +2 | −1 | −1 | 0 | **−1** | S: adversarial tests, and F1 fixed (−1). B: NEW. Ch: documents failure modes with repro commands (−1). Be: honest signals, with the lineage labeled (−1). |
| 25 | `probes/` sources and `notes/` measurements | 0 | +2 | −1 | −1 | 0 | **0** | B: NEW. Ch: the probes pin hardware semantics, such as `amx_bits.c` and the 128-byte rule (−1). Be: measurement conditions and ruled-out hypotheses are recorded (−1). |

**Total ThingBadness: 92**

| Axis | Score |
|---|---|
| Safety | +9 |
| Burden | +79 |
| Chaos | 0 |
| Betrayal | −1 |
| Control | +5 |

**How to read the total:**
- **Burden is 79 of the 92.** Of that:
  - 50 is the NEW floor (25 Things × 2)
  - 14 is public surface: five CLI groups, `_api` and `Model`
  - 14 is cross-cutting dependencies: prelude, Vulkan, glslc, ledger, onnx, weights, vendored upstream
  - 1 is tracked generated files
- **What's left over is about 13 points**, and it concentrates in two places: the GPU runtime (Safety, Betrayal and
  Control) and the coupling in the store (Control).
- **Chaos nets to 0:** the structure the notation adds about cancels the mega-file, the hand-declared ABI and the
  stale artifacts.
- **Betrayal nets to −1:** the honest signals (poisoned and pairs evidence, the `@ratified no` label, labeled gaps)
  slightly outweigh four overclaims:
  - the binding guarantee
  - the toolchain-pin claim
  - the GPU singleton
  - the dead GPU-time column

### The three worst Things

1. **`_agx_host` (10).** Changes that would lower it:
   - Return error codes in place of `abort()`.
   - Check the device count and the memory type.
   - Free resources on failure.
   - Put the GPU runtime in its own `libmayaz_agx.so`, or `dlopen` libvulkan, so CPU callers don't NEED it.
   - Make the context per-handle, or take a mutex in `decide_agx`.
   - State the one-call-per-process rule in `decide_auto`'s `\cap` and in `mayaz_ctypes`.
   - Remove the timestamp path until the driver reports timestamps.

   That would bring it to about 3.
2. **`_api` and the exported symbols (8).** Changes that would lower it:
   - Build with `-fvisibility=hidden` and export about 8 names.
   - Generate `mayaz.h` from the store, and have `bench.c` and the ctypes argtypes consume it.
   - Move `mayaz_poison` and the per-tier cells into the checker-only build.
   - Pick one front door, or make the two agree.
   - Add an ABI version.

   That would bring it to about 3.
3. **Tie at 7.**
   - **Committed build products (#21).** Add `proto/.gitignore` for `build/`, the probe and bench ELFs,
     `__pycache__` and `counsel/rebuild`. Delete `bind.s`. If a shipped `.so` is wanted, add an `ilk verify` that
     compares the `.so` aliases with `binding.json` and the ledger hashes. That would bring it to about 2.
   - **The store format and prelude (#1).** Use per-macro dependency hashing (the author's ILK 0.2 item 5) and let
     the store include sub-files. The Control +2 and Chaos +1 would fall to about 0, so about 4.

## Decision Golf

Axis codes: Cal = Calibration/Deafness, Exp = Obscurity/Exposure, Sov = Sovereignty/Reactivity, Ruin =
Asymmetry/Ruin, Rig = Fluidity/Rigidity.

| # | Decision | Stakes | Cal | Exp | Sov | Ruin | Rig | Total | Band |
|---|---|---|---|---|---|---|---|---|---|
| D1 | Write the primitive in ILK (one store, interlinear tiers) | HIGH | −1 | 0 | 0 | −1 | +2 | **0** | Solid |
| D2 | fp32 everywhere; defer fp16 to a labeled future tier | HIGH | −1 | 0 | 0 | −1 | 0 | **−2** | Masterstroke |
| D3 | Write AMX assembly against the undocumented corsix/amx encodings, probe first | HIGH | −2 | +1 | 0 | 0 | 0 | **−1** | Masterstroke |
| D4 | Add a GPU tier through Asahi Vulkan, with Khronos headers vendored to `third_party/` because the system package needed root | HIGH | −2 | +3 | 0 | +1 | +1 | **3** | Solid (upper edge) |
| D5 | Route in `decide_auto` with a compile-time threshold of 289 tokens | LOW | +1 | +1 | 0 | +1 | +1 | **4** | Weak |
| D6 | Bind only cells that passed at their current hash; refuse stale driver bindings | HIGH | −2 | +1 | 0 | −1 | 0 | **−2** | Masterstroke |
| D7 | Run an opposing-counsel lane on a frozen snapshot | HIGH | −1 | −2 | 0 | −1 | 0 | **−4** | Masterstroke |
| D8 | Keep build outputs in the tracked tree, and commit them with `.pyc` files and the 70 MB weights | LOW | +1 | +1 | +1 | 0 | +2 | **5** | Weak |
| D9 | Leave `\in` and `\law` unratified (`@ratified no`) rather than self-certify | HIGH | −1 | +1 | 0 | −1 | −1 | **−2** | Masterstroke |
| F1 | ILK 0.2 #1: buffers with owners and lifetimes | HIGH | −2 | −1 | 0 | +1 | +1 | **−1** | Masterstroke |
| F2 | ILK 0.2 #2: fused columns with composite laws | HIGH | −1 | +1 | 0 | −1 | +1 | **0** | Solid |
| F3 | ILK 0.2 #3: a batch dimension in laws | LOW | +1 | 0 | 0 | −1 | +1 | **1** | Solid |

### Per-decision notes

**D1, ILK as the notation.**
- **Cal −1.** The user asked for the prototype in the notation the coronagraph run picked, with its strengths and
  deficiencies exposed [FILE] index note, lines 6–9.
- **Ruin −1.** `extract` emits plain `.c`/`.s`, and `\c99` is a portable second implementation, so leaving ILK keeps
  working code.
- **Rig +2.** The store is the source of truth, in a bespoke grammar (8-character margin, `= tier` inheritance,
  `eval`'d evidence) that only `ilk.py` reads. The author's proposed 0.2 changes all break the format.
- **Cost borne by the brief.** The notation forbids fusion and can't express state across calls. The author's notes
  call these "where the speed is" and "where the bugs live". The brief asked for that exposure, so I count it as the
  cost of the experiment, not a deafness bump.

**D2, fp32 everywhere.**
- **Cal −1.** Fidelity comes first in the user's list, and the fp16 cost was measured before it was deferred (about
  3e-3 in logits; `ref/precision*.py`).
- **Not −2.** The decision leaves the largest measured speed lever unused. Short decisions are bound by streaming
  18 MB of fp32 weights that miss the 12 MB L2 [FILE] index note, lines 76–78, and the brief also says "ludicrously
  fast".
- **Ruin −1.** fp16 stays an additive, labeled tier.

**D3, AMX through undocumented encodings.**
- **Cal −2.** The brief asked for existing open-source reverse-engineering work, and the semantics were pinned by a
  probe (`probes/amx_bits.c`) before any GEMM existed. The GEMM passed its cases on the first try [FILE] lessons note,
  §3.
- **Exp +1.** Correctness rests on reverse-engineered behavior. There is no runtime capability check: [RUN]
  `grep apple_amx mayaz.ilk mayaz_ctypes.py` finds nothing. On a kernel without AMX support, the library dies with
  SIGILL rather than falling back.
- **Ruin 0.** Preemption was tested (F25), the c99 tier exists, and the kernel advertises `apple_amx` (ledger
  toolchain `cpu`). The missing runtime fallback cancels the fallback credit.

**D4, the GPU tier.**
- **Cal −2.** The user asked for it, and the design followed probes: dispatch and barrier costs, peaks, cooperative
  matrix support [FILE] GPU note, "What the GPU taught".
- **Exp +3.** This is new surface that no one attacked:
  - Counsel's frozen store had 15 columns and no `\agx` [RUN] `grep -c '\\agx' counsel/frozen/mayaz.ilk` → 0.
  - The author's own lesson says "an attacking lane is not optional".
  - The GPU branch's ledgered evidence includes only one golden item at or above 289 tokens [RUN] item lengths: max
    565, then 272.
  - The runtime aborts on errors and shares one process-wide command buffer (Thing #6).
- **Ruin +1.** The GPU is opt-in (the default engine is `cpu`), but `libvulkan.so.1` is NEEDED by every caller [RUN]
  `readelf -d build/libmayaz.so`.
- **Rig +1.** The GPU runtime is compiled into the single library with no off switch.
- **Vendored headers.** This was a clean response to the missing root access: pinned, licensed and read-only. I gave
  no Sovereignty bump.

**D5, `decide_auto` at 289.**
- **Cal +1.** Two warm-loop points (272: CPU 6.45 ms against GPU 7.49 ms; 307: GPU 1.06× faster) [CODE]
  `mayaz.ilk:1493-1495`. The primitive is likely called sporadically, and the cold path (100–300 µs GPU wake, clock
  ramp) wasn't measured.
- **Exp +1.** "The engine that is faster for this length" is a claim that cold calls can falsify.
- **Ruin +1.** For L ≥ 289, two `Model(engine="auto")` instances in two threads share one GPU command buffer. The
  rule against that is stated only in `decide_agx`'s `\cap`, so the bug would show up only on long inputs.
- **Rig +1.** A `#define` in the store, repeated in a docstring [CODE] `mayaz_ctypes.py:39`.

**D6, bind only what passed.**
- **Cal −2.** The rule was learned from a measured incident: a 342 s check that had silently run under an all-C
  binding [FILE] lessons note, §5. It was tested on purpose, and it later fired legitimately.
- **Exp +1** (−2 + 3).
  - −2: the ledger records which binding each driver's evidence ran under.
  - +3: the tool states the guarantee absolutely ("the library cannot be built with an unchecked cell") [CODE]
    `ilk/ilk.py:23-24`. Yet `check` and `cap` write the same `build/libmayaz.so` through `write_build`, where any
    column without a PASS becomes `"c99"`, with no refusal [CODE] `ilk/ilk.py:568`, `:952`, `:1054`.
- **Ruin −1.** The c99 fallback keeps the library shippable.

**D7, opposing counsel on a frozen snapshot.**
- **Cal −1.** The rubric's −2 move is handing the problem to someone else, here an attacker. It is only −1 because
  the attacker shares the implementer's lineage, and both labeled that [FILE] `counsel/report.md:3-4`.
- **Exp −2.** The project learned F1 (sticky all-NaN results) and 28 more findings before any user did.
- **Ruin −1.** The cost was bounded, and the attacks ran on a frozen copy.
- **Conversion.** Each finding was converted into evidence, and that evidence was shown to fail on the old build
  (3 of 462 pairs). This is the best decision in the tree.

**D8, artifacts and weights in git.**
- **Cal +1.**
  - Some committed binaries have a consumer: counsel's frozen `.so` anchors the hashes in its report.
  - But `.pyc` files, the probe ELFs and the stale `bind.s` have none.
  - Upstream's norm for weights is fetch-and-verify by sha256 [CODE] `refs/mayaz-src/README.md:54`.
- **Exp +1.** The stale `bind.s` misleads readers, and 70 MB sits in a repository that may be shared.
- **Sov +1.** The commits look like default behavior, not a decision: [RUN] `git log` shows 8 commits all titled `++`
  between 20:54:51 and 20:55:16. That could be the user's snapshot habit rather than the lane's choice. The lane's
  part is producing outputs in a tracked tree with no `.gitignore`.
- **Rig +2.** History is permanent unless rewritten [RUN] `git count-objects -vH` → 77.41 MiB.

**D9, unratified laws.**
- **Cal −1.** Defers to the intent holder rather than self-certifying. It isn't −2 because nothing makes ratifying
  tractable: there is no `ilk ratify` and no view that puts a law beside its evidence. The user is left with
  1,576 lines.
- **Exp +1.** The headlines ("all budgets met") are graded against budgets and laws the lane drafted itself.
- **Ruin −1.** The end-to-end golden check uses an independent oracle (onnxruntime), which caps the cost of a wrong
  law.
- **Rig −1.** The intent holder moves first.

**F1, owners and lifetimes.**
- **Cal −2.** Derived from the two classes of failure that actually happened: F1 (state between calls) and F4–F10
  (write footprints).
- **Exp −1.** Static checks would find these before an attacker does, but there's some risk of claiming "static"
  soundness over hand-written asm.
- **Ruin +1.** Making a static region checker sound over AMX and NEON assembly is an open-ended tool project, and
  `ilk.py` already grew reactively from about 500 to 1,137 lines.
- **Rig +1.** A grammar change to every signature.

**F2, fused columns.**
- **Cal −1.** Grounded in the profile: `geglu` is 23% at short lengths and softmax is 35% at 565 tokens. But the gain
  hasn't been measured with even one hand-fused cell, and the author's own speed list ranks fp16 weights first.
- **Exp +1.** Fused cells get bigger, which worsens the notation's main legibility problem (the 384-line `gemm` is
  already unglossable).
- **Ruin −1.** The unfused cells stay as the fallback binding.
- **Rig +1.** Joint binding across columns.

**F3, a batch dimension.**
- **Cal +1.** The measured cost is about 5 µs per dispatch and barrier, so batching the 4 heads saves on the order of
  100 dispatches, roughly 0.5 ms on the GPU. That saving lands mostly on short inputs, which `decide_auto` already
  sends to the CPU. On the CPU, four calls instead of one cost almost nothing.
- **Ruin −1.** Additive.
- **Rig +1.** A change to the law language.

### Corrections (for scores ≥ 4, plus two near the edge)

- **D5 (4, Weak).**
  - Measure a sweep from 256 to 400 tokens in steps of 16, cold and interleaved (one sporadic call after idle, not a
    warm loop), and set the threshold from the profile the primitive will actually see.
  - Make the threshold a `mayaz_agx_open` parameter, with the measured default.
  - Put "one call at a time per process when `ag != NULL`" into `decide_auto`'s `\cap` and the ctypes docstring, or
    take a mutex in `decide_agx`.

  That would score about 0.
- **D8 (5, Weak).** Add `proto/.gitignore`, delete `bind.s`, and stop tracking `.pyc` files, ELFs and
  `counsel/rebuild/*.so`. Replace `weights.f32` with the existing `ref/spec.py` export step, and record the sha256 of
  the ONNX and the blob in `weights.toml` and the ledger. Shrinking history needs a rewrite, which is destructive and
  is the user's call, not a lane's. That would score about 1.
- **D4 (3, near the edge).**
  - Give a second attack lane, ideally from another lineage, a frozen copy that includes `\agx`, `decide_agx` and
    `decide_auto`.
  - Add the 6 long items (307 to 1,535 tokens) to the golden set, so the GPU branch has ledgered evidence.
  - Split the GPU runtime into its own `.so`.
- **D6 (−2, but it leaks).** Point `check` and `cap` at a scratch library path, or have them call `cmd_build`'s
  refusal logic, so that the only writer of `build/libmayaz.so` is the guarded one. Otherwise the docstring's "cannot"
  is false.
- **ILK 0.2 order.** Judged as forward decisions, I would rank:
  1. #5, per-macro hashing with evidence caching: it pays off on every edit.
  2. #8, the ABI lint: it closes a silent caller-corruption hole that the laws can't see.
  3. Both of those ahead of #3, the batch dimension.

  For #1, start with footprints that are declared and checked dynamically (canaries at the exact end of each region,
  and poisoning per region). Go static later.

## What I could not judge

- **Speed, energy and fidelity numbers.** I didn't reproduce them (no benchmarks, no `ilk check`). I checked only
  consistency:
  - The ledger's `store.sha256` (c034f6ff979c8ed7) and its `ilk.py` hash (1b2d606df955c140) match the snapshot [RUN]
    `sha256sum`.
  - The `.so` aliases match `binding.json` [RUN] `nm`.
  - The notes' tables match the index.
- **GPU correctness beyond the evidence.** I didn't analyze whether the barriers are sufficient under the Vulkan
  memory model, or how the shaders behave on shapes outside the golden set.
- **The GPU race.** The race between two `Model(engine="auto")` instances is inferred from code (one process-wide
  command buffer, [CODE] `mayaz.ilk:338-340`); I didn't run it.
- **ABI hygiene.** I spot-checked the bound t8103 cells statically: only `softmax` touches v8–v11, and it saves
  d8–d11; `gemm` saves x19–x30. I didn't check stack alignment, AMX_SET/AMX_CLR pairing on early-exit paths, or
  the restores.
- **Who decided to commit.** I can't tell whether the commits (D8) were the lane's or an automatic snapshot by the
  user.
- **Weight licensing.** The weights were added to git, so I assumed MIT redistribution is fine because the upstream
  license is vendored. I didn't compare the model card against the weights.
- **The two rubrics are judgment once adapted.**
  - Thing Golf has no PR-level bands, so 92 carries no verdict by itself.
  - Most of it is the size of the surface: 25 new Things, 5 CLI groups, 2 public APIs.
  - Compare per-Thing scores, not totals, with the implementing lane's scoring.
- **Lineage.** I share a lineage with the author and with counsel. I may be lenient toward process moves I would make
  myself (probe first, attack lane, fallback tier), which is where most of the negative Decision Golf scores are.
