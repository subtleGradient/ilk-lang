# dllm tokens per second: profile, ceilings, coronagraph, shortlist (2026-12-06)

Task: [`.tasks/task-dllm-max-tokens-per-second.md`](../../.tasks/task-dllm-max-tokens-per-second.md). Lane `lane/dllm-toks`. Coronagraph run bundle:
`log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/` (finder chart in its index note).
Prototypes and harnesses: `proto/bench/dllm_toks/` (none of them is a cell, none wrote `ledger.json` or `bin/`).
Raw outputs: `proto/bench/dllm_toks/logs/` (every batch, with load), `out/` (dumped canvases, `traces-tosh.npz`).

**Conditions.** gold (M1 Air) was shared with 2–3 other lanes' model processes the whole time. Every gold timing
below names the 1-minute load. Batches ran through the gold slot wrapper (nice 10, CPU weight 20) at load 8–10, so
their absolute times are 3–7× an idle gold's, and a neighbour's phases swung single runs by up to 3.5×. Only ratios
measured **interleaved in one process** (`ab.py`) or **back to back in a quiet window** (batch 4, load 4.5–5.7,
which reproduced the recorded `bud`: 113.7 s = 2.25 tok/s for the exact 256-token generation) are quoted as
speedups. tosh was at load 8 (other lanes) during its trace run.

## 1. Where a step's time goes (gold, CPU tiers as published: aarch64_amx + aarch64)

Workload: one denoising step at L = 291 (the 256-token chat-dfs generation's row: 35 prompt + 256 answer), 64
masked, as `hooks.workload("L291")`. A 256-token generation is 256 such steps (the head shrinks from 64 to 1 masked
columns across each block), so tokens/s ≈ 1 / step time.

Wall-clock stages (`stages.py` on `cells/denoise_staged.c` = c99's denoise with timers, otherwise the published
binding), median of 5 warm steps. First run at load 2.7–3.2 (11:45); a second at load 4.5 (13:13) gave 776 ms on
1 thread and **464 ms on 4** (gemms 484 → 330 ms, head 99 → 37, swiglu 72 → 34, attention 70 → 40):

| stage | 1 thread | 4 threads | 8 threads |
|---|---|---|---|
| q\|k\|v gemm | 99.8 ms | 106.6 | 104.8 |
| o gemm | 46.4 | 57.9 | 79.9 |
| gate\|up gemm | 154.6 | 166.4 | 156.2 |
| down gemm | 65.0 | 78.4 | 111.5 |
| **linear gemms (AMX)** | **366 (60 %)** | **409 (78 %)** | **452 (83 %)** |
| attention (scores, softmax, values) | 49.0 | 31.7 | 36.9 |
| vocab head (64 columns) | 78.0 | 35.3 | 34.2 |
| swiglu | 58.0 | 23.1 | 23.5 |
| q/k norm, rope, v transpose | 38.8 | 14.9 | 16.7 |
| rmsnorm ×2 | 20.8 | 8.9 | 7.8 |
| **step** | **609 ms** | **521 ms** | **545 ms** |

Single-thread cell profile (`ilk profile proto/dllm.ilk L291`, DLLM_THREADS=1, load 5): gemm 64.3 %, vocab_top1
13.0 %, swiglu 9.4 %, softmax 4.2 %, rmsnorm 2.8 %, rope_heads (c99) 2.2 %, qknorm 2.1 %, transpose 1.5 %, the rest
< 0.5 %. Driver overhead 0.1 %. At L = 128 the head is 29 % (it does not shrink with L).

What this says:

1. **The linear gemms barely scale with threads.** The P-cluster has one AMX unit: 366 ms on 1 thread, 409 on 4,
   452 on 8 in the first run; 484 → 330 ms (1.47×) in the second, so the answer depends on what else uses the
   P-cluster's AMX at the time. Threads mostly speed the NEON work (head transpose, swiglu, norms, attention).
   8 threads is slower than 4: the gemm tasks that land on E-cores use the E-cluster's slower AMX and finish last.
   **4 threads, today's default (min(4, CPUs)), is gold's fastest setting** (the user asked for the fastest default;
   on gold that is 4, not 8). Pinning the 4 threads to the P-cores changed nothing measurable.
2. **The AMX gemm runs at 0.55–0.81 TFLOP/s in the model** (268 GFLOP in 330–484 ms). `gemm_peak.c` (same binding,
   no model, one P-core) reaches **1.16–1.36 TFLOP/s** on cache-resident blocks (256×256×1024, 64×64×1024; load 2.5,
   `gemm_peak.txt` beside the harness). As one call over all of J, dllm's shapes stream 4–25 MB of weight panels
   and fall to 0.37–0.53 TFLOP/s (denoise cuts J into 128-feature tasks, which helps). That gap (≈ 1.7× against the
   in-model rate) is the largest implementation-only lever on gold's CPU.
3. Per step there is ≈ 300 GFLOP: linear 268, attention 21, head 0.3–20 (n = 1–64 masked columns). Weight traffic
   is 1.76 GB per step (fp32), 26 ms at 68 GB/s, so a full-row step is compute-bound by ≈ 10×.
4. Host/device traffic and idle time: none on the CPU path (one call per step, no copies; the driver is 0.1 %). The
   head's NEON transpose of E is ≈ 45 of its 75 ms single-threaded (aarch64_amx/README).

GPU tiers (from `lane/dllm-gpu`'s READMEs, not re-measured here): tosh GTX 1080 vulkan **12.2 tok/s** on the
256-token chat-dfs generation (82 ms/step, ≈ 3.7 TFLOP/s); cake M4 metal **7.5 tok/s** (133 ms/step,
≈ 2.3 TFLOP/s). agx on gold passes check (ledger 11:50) but has no recorded timing yet.

## 2. Ceilings (estimates)

Per 256-token generation: 256 steps × ≈ 300 GFLOP = 77 TFLOP (fp32), plus 256 × 1.76 GB of weight reads. Same
assumptions as [`perf-matrix-2026-12-06.md`](perf-matrix-2026-12-06.md) (peaks marked *assumed* there); "demonstrated" means measured here.

| host · unit | peak used | step floor (300 GFLOP) | tok/s ceiling | best today | today / ceiling |
|---|---|---|---|---|---|
| gold · AMX (P-cluster, one unit) | 1.25 TFLOP/s demonstrated (1.5–1.64 *assumed* theoretical) | 0.24 s (0.18–0.20) | **4.2** (5–5.5) | 2.25 | 54 % |
| gold · agx GPU (8-core) | 2.6 TFLOP/s *assumed* | 0.115 s | 8.7 (≈ 6 at 70 %) | not timed | — |
| gold · AMX + agx together | ≈ 3.9 | 0.08 s | ≈ 13 (≈ 9 at 70 %) | — | — |
| gold · ANE (fp16, a contract change) | ≈ 11 TOPS fp16 *assumed* | 0.03 s | ≈ 36 (dispatch-bound far below) | — | — |
| tosh · GTX 1080 | 8.9 TFLOP/s (rated boost) | 0.034 s | **29** (≈ 20 at 70 %) | 12.2 | 42 % |
| tosh · CPU (4C AVX2) | 563 GFLOP/s | 0.53 s | 1.9 | ≈ 0.8 (loaded) | — |
| cake · M4 GPU | 4.26 TFLOP/s | 0.07 s | **14** | 7.5 | 53 % |
| cake · AMX/SME | ≈ 2 TFLOP/s *assumed* | 0.15 s | 6.7 | — | — |
| cake · ANE (fp16) | ≈ 19 TFLOP/s *assumed* | 0.016 s | ≈ 60 | — | — |

Memory never binds a full-row step on any host (26 ms on gold, 5.5 ms on the 1080). It starts to bind once a step
computes only the block's 64 columns (the cache ideas below): 56 GFLOP against the same 1.76 GB of weights, which is
≈ 45 ms of AMX against 26 ms of DRAM on gold.

**So "maximize" has two regimes.** Keeping the contract (one full bidirectional pass per committed token), the most
any host can do is its compute ceiling: ≈ 2× on gold's CPU, ≈ 4× with the GPU added, ≈ 2.4× on the 1080. Beyond that,
only changing the work per token (caching, several commits per step, fewer steps) moves the number, and every such
idea found here is a contract or model change.

## 3. Coronagraph (Standard, isolated lanes)

Run: `log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/`. Four surveyors (canon, fringe, neighbors,
glare incl. the local canon) catalogued 77 stars; the task's masked stars (kernel tuning, threading, quantization, KV
caching, speculative decoding, batching, the dllm paper's tricks) are all in it. 16 slices, then S17 (input
dependence) and S18 (commit selection) added by spectroscopy. Round 1: 5 observers (Fish-water Flip, Empty Cell,
Distant Organ, Wrong Medium, Rory's Six), one test-bed host/engine each; spot survey of three regions the satellites
revealed; round 2: Binary Star, Narrowband, Role Reversal (with embers). 140 glimpses; every lane is one model
lineage (Opus 5.5).

Finder chart (by darkness, not value):

| # | candidate | kind | what is left after prototypes |
|---|---|---|---|
| 1 | Stack A: `[MASK]` rows are (token, position) functions at layer 0 | EXACT | true only at layer 0 (from layer 1 every row hears every commit): ≈ 1 % of a step |
| 2 | Pre-printed Forms: prompt-independent activation prior for mask rows | CONTRACT | unmeasured; same family as the dual cache, which is measured below |
| 3 | Stack B: reader-paced generation | CONTRACT (metric) | does not raise tokens/s; redefines "done" |
| 4 | Horizon Constant: certified skip of the head at positions that cannot win the commit ranking | EXACT | **dead**: states move ‖Δh‖ ≈ 4.5–7.9 per step, so 27 of 8064 head rows (0.3 %) are certifiably skippable |
| 5 | Stack C: margin certificates license cheaper compute | EXACT\* | unlikely to fire (transformer Lipschitz bounds are loose) |

What the mask taught: draft-then-verify is an attractor; "exact" glimpses kept forgetting that low-confidence
remasking ranks *positions* by max probability (the whole partition function), not just a per-position argmax;
"a second engine is idle" is false on gold (one AMX); mask rows are not context-free above layer 0. Classic
large-vocabulary NLP and 2000s GPGPU folklore were invisible to the first catalog. The round-2 spectroscopist's own
verdict: nothing that survived two rounds is larger than the bright stars.

## 4. Prototype timings (gold)

Harnesses: `proto/bench/dllm_toks/` — `build.sh` (ilk's profile-lens unity build with prototype cells swapped in),
`gen_proto.py` (timed generations, README sampler, canvases dumped to `out/`), `ab.py` (interleaved A/B in one
process; `--cpu` times the thread's CPU clock), `hz.py`, `trace.py` + `analyze.py`, `decode.py`, `gemm_peak.c`,
and `run_batch{1..4}.sh` (each run through the gold slot). Every prototype ran with 4 threads on the published CPU
binding unless stated.

**A · Dual K/V cache (CONTRACT).** `cells/denoise_cache.c`: a full step at every block start (and every R steps),
keeping every layer's rotated K and transposed V; between, only the current block's 64 columns run the encoder
against the cached keys and values of the rest. Self-check: refreshing every step reproduces the golden tokens
100 % (prose-short), so the partial pass is column-exact.

| 256-token chat-dfs, batch 4 (quiet window, back to back) | wall | tok/s | speedup |
|---|---|---|---|
| exact (shipped path) | 113.7 s | 2.25 | 1 |
| dual cache, full pass every 8 steps | 48.9 s | 5.23 | **2.3×** |
| dual cache, full pass at block start only | 35.8 s | **7.15** | **3.2×** |

Interleaved step costs (`ab.py --cpu`, one thread): a cached step is **0.30×** a full step at L = 291 and 0.49× at
L = 163 (the head's 64 columns do not shrink); a refresh step is 1.19–1.31× (full pass plus the block's pass, which
a real implementation would fold). Quality: at 128 tokens, R = 8 keeps chat-math identical to golden and chat-dfs
at 95 % (two lines differ: `visited = []` / `dfs(graph, start)`, a wrong program); block-start-only keeps 59–70 %.
At 256 tokens both cached answers diverge from the exact one by token 13, yet decode to correct, arguably better
DFS code (an iterative stack version; the exact 256-token answer is commented-out pseudo-code). Exact-token
agreement is therefore the wrong yardstick for this contract; it needs a quality rule.

**B · k tokens per step (CONTRACT).** k = 2 (steps = 64 for 128 tokens), exact numerics, batch 1 (same load, back
to back with exact): 2.0× (chat-dfs 101.8 vs 204.1 s), 1.9× (chat-math), 2.1× (prose-short). Quality drops visibly:
the DFS answer becomes commented pseudo-code; chat-math gains doubled words ("in that that time", "in that0
hours") and diverges at token 15. k = 2 on top of the dual cache was 3.4–15 tok/s at 128 tokens in batch 1 (load
swung during it), with the same quality loss.

**C · Exact trims (EXACT).** Bit-identical on all 8 golden rows (top, conf, zl, lse), checked in `ab.py`:
- last-layer liveness pruning (`cells/denoise_ll.c`: the last layer's queries, Wo and MLP only at the head's
  columns): expected ≈ 2.3 % of a step; measured 0.6–1.6 % (thread CPU time, interleaved);
- one-division swiglu (`cells/swiglu_sel.c`: select the numerator, then divide once; same IEEE quotient): measured
  −0.3 to +1.5 %: the divides are not swiglu's bottleneck;
- together, interleaved wall time at L = 163 and 4 threads: 4.4 % faster; thread CPU time: 0.6 %. Below the noise
  of a shared gold. Not worth a task of their own.

**D · Horizon Constant (EXACT).** `hz.py` with Lmax = max‖e_v‖ = 1.39: between steps a masked position's final
state moves ‖Δh‖ median 7.9 (prose-short) and 4.5 (chat-math), i.e. 12–22 nats of slack in the bound. 0 of 4032
and 27 of 4032 head rows are certifiably skippable. The candidate is dead; cheaper reference states would need
‖Δh‖ < 0.1 to matter.

**E · Speculative "runner-up" commit (EXACT, analysis only).** From full traces of all 8 golden generations
(`trace.py` on tosh's x86_64_v3 tier, which reproduced every golden generation; `analyze.py`): step t commits
exactly step t − 1's runner-up (position and token) 62 % of the time (chat 56–62 %). A second engine could run the
speculative next step concurrently and keep it on a hit, bit-for-bit valid. But at a full-row step both engines are
compute-bound, so splitting each step across them (task-dllm-cpu-gpu-split) beats speculating with them. Also from
the traces: a committed token was already its position's argmax a median of 9 steps before it committed (chat:
3–6), and only 0.8–2.9 positions per step reach conf ≥ 0.9 on the chat prompts — the room a threshold sampler has.

## 5. Ranked shortlist (expected speedup per unit of effort)

### Implementation-only (golden tokens unchanged)

| rank | idea | expected | effort | evidence | task |
|---|---|---|---|---|---|
| 1 | **Time agx on gold and route generations to the faster engine** (agx passes check) | ≈ 2× over the CPU if agx reaches 40–55 % of its peak, like vulkan and metal | small | ceilings; tosh/cake GPU numbers | `task-dllm-gold-gpu-route` |
| 2 | **AMX gemm toward its demonstrated 1.2–1.36 TFLOP/s** (0.55–0.81 in the model) | up to ≈ 1.4× a step (gemm is 70–78 %) | medium (assembly) | `gemm_peak.c`, stages | `task-dllm-amx-gemm-peak` |
| 3 | **AMX and agx on one step at once** | ≈ 1.4–1.6× over the faster alone | high | ceilings | `task-dllm-cpu-gpu-split` |
| 4 | Threads | none left on gold: 4 (the default) is fastest | — | stages | — |
| 5 | Last-layer pruning, one-division swiglu | ≤ 2 %, below gold's noise | small | C | folded into the AMX task as optional |
| 6 | Stack A (layer-0 mask rows once) | ≈ 1 % | small | arithmetic | — |
| 7 | Horizon Constant; runner-up speculation | 0.3 %; inferior to splitting | — | D, E | — |

### Contract changes (on the 2026-12-06 needs-attention list for the intent holder)

| rank | idea | measured | task |
|---|---|---|---|
| 1 | **Dual K/V cache** | **2.3× (R = 8) to 3.2× (block start)** on the 256-token generation; good text, not golden tokens | `task-dllm-dual-cache` |
| 2 | **Several commits per step** (fixed k; a confidence threshold untested) | k = 2: 2.0×, visibly worse text | `task-dllm-parallel-commit` |
| 3 | Stop after the `<|im_end|>` block | 0 on these prompts (answers end at tokens 205–210 of 256); only for generous `max_new` | `task-dllm-parallel-commit` |
| 4 | fp16 / ANE tiers | up to the ANE's ceiling; dispatch-bound in practice (Mayaz) | — (existing ANE tasks) |
| 5 | Pre-transposed embedding for the AMX head (+0.6 GB) | ≈ 4 % | — (cpu-tiers follow-up) |

Dual cache × k commits multiply; the dual cache is the one to decide first.

### Model changes (out of scope for ILK; recorded)

BD3LM's exact block cache (`task-dllm-bd3lm`, already queued: the exact, trained version of the dual cache's win),
step distillation (SDTT, Di[M]O, Duo few-step), int8/int4 weights.

## 6. Follow-up tasks created

- `task-dllm-amx-gemm-peak` (implementation-only, ready)
- `task-dllm-gold-gpu-route` (implementation-only, after `task-dllm-gpu-tiers`)
- `task-dllm-cpu-gpu-split` (implementation-only, after the two above)
- `task-dllm-dual-cache` (contract; waits on needs-attention 2026-12-06)
- `task-dllm-parallel-commit` (contract; waits on needs-attention 2026-12-06)

Needs-attention 2026-12-06: the two contract choices, and an FYI that 4 threads is already gold's fastest default.
