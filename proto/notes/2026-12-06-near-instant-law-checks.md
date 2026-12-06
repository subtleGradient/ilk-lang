# Near-instant Mayaz law checks (2026-12-06)

Task: [`.tasks/task-ilk-near-instant-law-checks.md`](../../.tasks/task-ilk-near-instant-law-checks.md). Tools: `ilk/lawprof.py` (phase timer, diagnostic) and
`ilk/lawfast.py` (prototype: `quick` and `sweep`). Neither writes `ledger.json`; `ilk.py` is unchanged.
Hosts: **gold** (M1 Air, Asahi, 8 cores, shared with ~8 other agent lanes, load 3–11 during runs) and
**tosh** (i7-7700K, 4C/8T, idle at the start, load 0.07). Timings on gold are noisy; tosh numbers are clean.

## 1. Where the ~16 minutes go

Every phase was timed per column and tier, with no fresh end-to-end `ilk check`. The exh sweeps ran a 1/16 sample of their
chunks and were extrapolated. The other phases ran in full.

| phase | gold (load 1.7→3.3) | tosh (idle) | note |
|---|---|---|---|
| setup: toolchain pin, hashes, unit hash | 0.1 s | 0.4 s | |
| build (`write_build`, CPU + agx + vulkan libs) | 3.7 s | 2.8 s | |
| `law_namespace` (numpy, scipy, spec.py) | 0.4 s | 0.2 s | |
| 77 `rand` lines (14 columns × tiers) | **1.1 s** | 0.9 s | the largest is gemm on agx, 0.17 s |
| `exh` expneg, 4 tiers (1.12e9 floats each) | 133 s | 130 s (3 tiers) | |
| `exh` gelu, 4 tiers (4.28e9 floats each) | 597 s | 640 s (3 tiers) | |
| golden 22 ×5 driver cells | 0.9 s | — | |
| golden-poisoned 22 ×5 | 1.9 s | — | |
| pairs 462 ×5 | 22.7 s | — | 89% of the end-to-end time |
| **sum** | **≈ 761 s ≈ 12.7 min** | ≈ 13 min + golden | ~16 min under heavier load |

Inside one exh chunk on gold (gelu/c99, seconds over the whole sweep): generate inputs 7.8, **native cell 10.4**,
reference `0.5·x·erfc(-x/√2)` in float64 40.4, compare 39.1, stats (max rel, ulp, NaN) 46.9. **The native code is
about 7% of the sweep. The checker's NumPy work is the other 93%**, and it repeats for every tier, though
the reference is the same for all of them. In ledger history, the last full gold check ran 00:35→00:46. That was
11.5 min with three tiers.

Three properties of the current `ilk check` set the target:
1. It reruns every cell even when its `cell_hash` already passed. Unchanged reruns cost the full 13 min.
2. Each tier computes the same exhaustive reference again.
3. One-column edits are already possible with `--col`, but editing gelu still costs ~10 min (4 tiers).

## 2. Coronagraph (quick run, one controller, **not isolated**)

Sky: `notes/2026-12-06-near-instant-law-checks.sky.toml` (20 stars, 10 slices, 12 glimpses).
`darkness.py` output is summarized below.

Masked bright stars: rerun everything; Bazel/Nix-style content-hash cache of cells; remote cache; thread or process
pools; move the comparison to C or SIMD; exhaustive sweep on the GPU; QuickCheck sampling; edge-case sampling; watch
mode; Gappa/FPTaylor/Flocq proofs; Sollya/RLIBM certified bounds; Bend/BendTT proof; translation validation; golden
diff; differential testing; mutation testing; precomputed reference table; profiling the checker; CI sharding;
statistical confidence bounds.

- **Fish-water edge:** S1 "unit of reuse = a whole cell". All 20 stars reuse or rerun whole cells. None of them reuses a
  *fragment of the domain* or *output bits*.
- Faint edges: S2 (the key hashes *behaviour*, not sources; only golden diff lives there) and S4 (runs *before or
  during* the edit).
- Surprising empty cells: {key on outputs × reference recomputed}, {reference persisted × graded verdict},
  {graded verdict × no execution}, {fleet × checker checked}.

Glimpses, darkest first (distance to nearest star). ✔ = prototyped and timed here.

| glimpse | dark region | dist. | evidence status |
|---|---|---|---|
| Fleet idle sweep: tosh and M4 fill memo chunks overnight | S1 S2 S4 S8 S10 | 5 | memo per platform; only that platform's own chunks count for its build |
| Keystroke sweeper: sweep while typing, cancel on the next edit | S1 S2 S4 S5 | 4 | partial until it completes |
| Envelope atlas: per-x accepted float32 [lo, hi]; the check becomes 2 compares | S1 S2 S4 S8 | 3 | needs 34 GB for gelu; compress by monotone segments |
| Law-text diff: tolerance only tightened → re-judge stored per-chunk worst errors | S1 S2 S5 | 3 | exact if per-chunk max error ratios are stored |
| Equivalence certificate: identical output bits carry the same evidence across tiers and hosts | S2 S8 S10 | 2 | ✔ within one sweep |
| ✔ **Near-miss witness replay** (`quick`) | S1 S2 S5 | 2 | partial |
| Monotone-segment proof + endpoint sweep | S1 S2 S5 | 2 | proof obligation on the reference, not the cell |
| ✔ **Output-digest memo** (`sweep`) | S1 S2 S10 | 2 | exact: same verdict as run_exh |
| Planted-fault canary in every quick run (a known-bad mutant must fail) | S1 S5 S9 | 2 | checks the checker |
| Edit-diff domain: rerun only floats whose code path changed | S1 S5 | 2 | needs path analysis of asm |
| Guard-band reference in C; NumPy only within the guard band | S1 S9 | 2 | exact if the band ≥ the measured libm/NumPy gap |
| ✔ **One reference, every tier** | S1 S10 | 2 | exact |

What the mask showed: every bright star treated "the cell" as the atom of evidence. The law's verdict is a pure
function of (inputs, **output bits**, law, tolerance, reference libraries). The source hash is only a proxy for
the output bits. Keying on the outputs themselves stays exact when the code changes but its output bits do not:
refactors, comments, flags, and tiers that agree bit-for-bit (84% of gelu chunks across the 4 gold tiers).

Comparison with plain profiling fixes: trimming NumPy temporaries or moving the stats to C would give a constant
factor of about 2–3× on the 93%. Reusing ledger evidence by cell hash is the obvious star, and it gives the biggest
everyday win (0.2 s). The output-keyed ideas are what make *edits to the exh columns* cheap.

## 3. Prototype: `ilk/lawfast.py`

### `quick` (partial feedback)

For each checked cell:
- **Reused**: the ledger record passed at the current `cell_hash`, and the toolchain entries a verdict depends on
  match (python, numpy, scipy, kernel, host, compilers; *not* the sha of all of `ilk.py`, whose checker region is
  already in the cell hash). Nothing is built or run. This is existing evidence, which `ilk build` would accept anyway.
- Otherwise it runs a **partial** check:
  - CPU cells: a one-cell library cached by cell hash (0.1–0.3 s gcc).
  - Device cells and drivers: `write_build`, cached by an impl/ + signature + binding hash.
  - Then: every `rand` line in full, the first `golden` line, and for each `exh` line ~1–3 M sentinels. The
    sentinels are 3 phases per 4096 bit patterns, plus domain edges, specials, and the near-miss witnesses (largest
    err/tol per chunk) of earlier sweeps under any tolerance.
- Results go to `build/lawfast/partial.json`, keyed by cell hash + pin, and are always labelled PARTIAL with their
  pending lines. They never reach `ledger.json`, so `ilk build` cannot see them.

### `sweep` (exact exhaustive lines)

Threads over 1 M-float chunks. Each chunk's reference is computed once for all tiers. The comparison and stats are
`run_exh`'s. A blake2b digest of each tier's output bits is looked up in a per-chunk memo keyed by
`ev_key` = checker identity + law + evidence line + `judge` source + numpy/scipy versions + chunk size. A known digest reuses
its verdict and figures; a new one is judged. The native cell always runs, so the guard canaries are still checked.
Device cells are serialized, because agx is not thread-safe (the first threaded attempt failed on agx and was fixed
with a per-tier lock).

The figures match `ledger.json` exactly for every tier: max abs, max rel, the `at` x, max ulp, NaN count, and float counts.

### Timings

| scenario | gold | tosh (idle) | baseline (`ilk check`) |
|---|---|---|---|
| unchanged rerun, whole package | **0.17–0.26 s** (53/53 reused) | 1.0 s (32 reused; gemm/c99 had changed since tosh's record) | ~13 min |
| comment edit, c99/gelu.c | **1.5 s** (load 9.5) | **0.94 s** | gelu 4 tiers ≈ 10 min (`--col gelu`) |
| deliberate violation, c99/gelu.c (×1.00002 for x < −5) | **0.81 s, FAIL** | **0.94 s, FAIL** | caught after minutes |
| comment edit, x86_64_v3/expneg asm | — | 0.72 s | |
| tolerance edit in spec.ilk (gelu abs 1e-38, rel 5e-6) | 1.3 s (6.4 s with a cold device build), 4 FAIL | — | |
| **fresh** exh sweeps (expneg + gelu, every tier, empty memo) | 262 s (load 4.7→11.8) | **264 s** | 730 s / 770 s sequential |
| exh sweeps, memo warm, output bits unchanged | 114 s (load 11) | 64 s | 730 s / 770 s |
| gelu/c99 sweep after the broad violation (memo warm) | — | **26.7 s, FAIL**: 12 chunks re-judged, 6,481,735 floats out of tolerance | ~4.5 min |

The fresh full check with `lawfast` would be build ~3 s + rand ~1 s + golden ~25 s + sweeps ~263 s ≈ **4.9 min**, versus
~13 min (16 min under load). Pairs (22.7 s) and the remaining NumPy judging are the next targets.

### Demonstrations

- **A violation is caught.**
  - Broad: `* (x < -5 ? 1.00002f : 1)` in c99/gelu.c.
    - `quick`: PARTIAL FAIL in 0.8 s, at x = −8.209 (sampled) and in the rand line.
    - `sweep`: FAIL with the exact count.
  - Single float: `+ (x == 0.3f ? 1e-3f : 0)`.
    - `quick` still says **PARTIAL pass** with the exh line *pending*. Partial is not evidence.
    - `sweep` catches it: FAIL at x = 0.30000001, 1 out of tolerance, 58.8 s on gold.
    - It re-judged 996 chunks, not 1, because the added `+ 0.0f` turns −0.0 outputs into +0.0. The memo reacts to real bit changes only.
- **Relevant input changes invalidate reuse.**
  - A comment edit changes the cell hash, so that cell is no longer *reused evidence*; it runs a partial check.
    Restoring the file brings 53/53 back as reused (content-addressed, no bookkeeping).
  - Tightening gelu's tolerance in spec.ilk changes the cell hash of all 4 gelu cells (49 reused, 4 rechecked) and the
    memo's `ev_key`. The sweep under rel 5e-6 judged all 5058 distinct outputs again and reused none from the old key.
    It still passed, because abs 1e-20 covers the max-rel points in the deep tail.
  - With abs 1e-38, `quick` fails all 4 tiers in 1.3 s, using witnesses from the earlier sweep.
  - A numpy/scipy upgrade changes `ev_key` and the verdict pin. Not demonstrated; it follows from the key definitions.

## 4. Evidence status per candidate

| candidate | recomputed | reused | proved | still pending |
|---|---|---|---|---|
| ledger reuse at cell hash (quick) | nothing | the whole ledger record | — | — (already `ilk build` evidence) |
| quick partial | rand lines, golden 22, ~1–3 M exh sentinels | — | — | rest of the exh domain, golden-poisoned, pairs: **not evidence** |
| sweep, fresh | every chunk's reference once, the judgement per distinct output | identical outputs across tiers within the run | — | ledger write (would need to be routed through `ilk check`) |
| sweep, memo | native run + digest for every float; judgement for changed chunks only | verdicts of chunks with the same output bits under the same ev_key | — | same |
| guard-band C reference (not built) | everything, in C | — | equivalence to NumPy needs a measured max gap per libm/NumPy pair | |
| Bend/BendTT proof | — | — | see below | the native binary still has to run |

## 5. Bend and BendTT

`bun repos/bend/bend2/main.ts guide` works; no `bend` binary is installed on gold, and there is no Lean for
`--verdict`. What the checkout shows:
- **F32 is postulated.** In `base.bend`, `F32.add/mul/exp/…` are bodiless `law`s (`for a: F32 → F32`). The kernel
  has no IEEE-754 model, so BendTT cannot state, let alone prove, `|cell(x) − gelu(x)| ≤ tol`. `--verdict` also
  rejects anything that depends on foreign code.
- **What Bend could establish.** A law over a *model*: F32 as U32 bits, with the IEEE operations defined on `Nat`/`Word`
  (Base already proves `U32.add_comm` via `Word`), plus an error-analysis proof of the erfcc polynomial. That is a
  research project. It would prove a property of the Bend model, not of `impl/t8103/gelu.s` or the GLSL kernel.
- **Tying it to the native code** would need either translation validation of the asm against the model, or Bend
  emitting the cell (`comp.ts` emits C, Metal and CUDA, but the emitter itself is not proven), plus the
  `-ffp-contract=off` / FTZ / GPU-compiler fast-math settings in the model.
- **What still requires executing the binary:**
  - the hardware's real rounding (FMA contraction, FTZ/DAZ on x86, GPU driver codegen)
  - writes outside buffers (canaries)
  - preserved registers and ABI
  - alignment faults (AMX pair loads)
  - GPU synchronization
  - the arena-poison and pair-order properties
  - the end-to-end golden logits against onnxruntime

  In short, the `cap` column and all the drivers.
- Bend's realistic role here is the Coronagraph glimpse "monotone-segment proof": prove a property of the *reference*,
  such as monotonicity of gelu on a segment, so that sweeping the endpoints plus the error envelope covers the segment. It does
  not replace running the cell.

## 6. What's left

1. Route `sweep` results into `ilk check` (a `run_exh` that takes the shared reference + memo). Until then, the
   ledger evidence for `ilk build` still comes from `ilk check`.
2. A guard-band C judge. Judging is 70–80% of fresh sweep thread time. Estimated 5–10× on fresh sweeps; not measured.
3. Run pairs on separate handles in parallel (handles share nothing on CPU tiers; agx needs one process per call).
4. Make the memo per platform and shareable (the fleet glimpse); add mutant self-checks to `quick`.
5. The device build in `quick` is ~5–8 s cold, because the whole device library builds even for one kernel. A per-kernel SPIR-V
   cache would cut that.
6. Gap noticed: neither the cell hash nor the toolchain pin records the Mesa/GPU driver version, which can change
   agx/vulkan results without changing any hash.

## 7. Follow-up: the sweep inside `ilk check` (ledger evidence)

`ilk check` now runs each `exh` line as one sweep for every checked tier of the column (`run_exh` in the
glossing checker; `lawfast sweep` is gone, and `lawfast quick` stays partial-only).
- Threads work over 1 M-float chunks. Only chunks whose bit patterns can hold a domain float are visited
  (`exh_starts`), and the float counts match the previous records.
- Every cell runs on every chunk, with canaries and GPU guards on every call. Device cells run one call at a time.
- The reference is computed at most once per chunk, and only if some output is new. Each distinct output is
  judged once (`exh_judge`).
- `build/exh-memo/<col>-<key>.json` remembers judged output digests (blake2b-128) per chunk. The key `exh_memo_key`
  covers checker_identity (the glossing checker + ref/spec.py), the law, the evidence line (domain and tolerance), the chunk
  size, python, numpy and scipy. New output bits are always judged. `--fresh` ignores the memo.
- Records keep the same format and figures. A device cell's record also names its driver (`driver`).

Two related fixes:
- **checker_identity was not hashing the checker.** It found its region markers inside its own `src.index("…")`
  line, so it hashed a 40-character fragment plus spec.py. Edits to `run_cell`/`run_exh` therefore never staled
  any PASS. The markers are now matched at line starts, so every existing cell needs a recheck (as it did anyway today).
- **GPU driver identity:** `device_identity(prog, tier)` goes into device cells' `cell_hash` and the unit hash of the
  devices used. Vulkan: the loader, each ICD manifest, and the bytes of the driver library it names (Mesa's shader
  compiler lives inside it), plus `/proc/driver/nvidia/version`. Metal/Core ML: the macOS build. CPU cells are
  unaffected. Seen: gold `libvulkan_asahi.so (api 1.4.363)`; tosh `libGLX_nvidia.so.0 (api 1.4.312), nvidia 580.196.11`.

Verification:
- `test_ilk.py` passes 12 tests, including a driver update that stales device cells and the unit but no CPU cell.
- `test_check.py` passes 7 tests on the real cmd_check with a temp package and two CPU tiers:
  - the shared reference, and a full unchanged-rerun reuse
  - a single-float violation caught and recorded as `fail` at x=1.0005, with only its chunk re-judged and the failure remembered
  - re-judging after tolerance, domain or law edits
  - key changes for numpy, python and checker edits
  - `quick` leaving the ledger byte-identical
- Mutation check: dropping the evidence line from the memo key fails 2 subtests, and dropping the driver from the
  cell hash fails the device test.
- `align` OK.

Focused checks:

| | master `ilk.py` | new, cold memo | new, warm memo |
|---|---|---|---|
| tosh `--col expneg` (3 tiers) | 165.0 s | **56.8 s** (2.9×) | 15.1 s (10.9×) |
| tosh `--col gelu` (3 tiers) | 679.2 s | **199.9 s** (3.4×) | 50.1 s (13.6×) |
| gold `--col expneg` (4 tiers, load 2→7) | aborted after 4m40s at load 18: vulkan could not allocate its 64 MB chunk buffer | **42.6 s** | 15.5 s |

Ledger evidence strings, case counts and worst excess are identical to master's on tosh (all 3 tiers, both
columns). On gold they are identical to the previous ledger record (all 4 tiers). After today's identity changes
every host starts from an empty memo, so the cold column applies to the full recheck: about 3× on the 96% of
check time the sweeps take.
