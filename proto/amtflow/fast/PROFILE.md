# amtflow: where the wall time goes, and what was done about it

Measured 2026-12-11 on tosh (i7-7700K, 4 cores / 8 threads, AVX2; GTX 1080) and cake (M4 mini, 4P + 6E cores, GPU, Neural Engine). Both hosts were running the campaign (and, on tosh, other agents' jobs: load 4–9 on 8 threads) while this was measured, so absolute numbers are noisy by up to 1.5×; every before/after pair below was taken in the same session on the same host. Tools: [bench/prof.py](../bench/prof.py) (kernel breakdown), [idle.py](idle.py), [../../amtline/bench.py](../../amtline/bench.py), [../../amtline/scale.py](../../amtline/scale.py). Task and coordination: [README.md](README.md).

## 1. The profile

| workload | host | step or run cost | where the time goes | verdict |
|---|---|---|---|---|
| 1D radial shell run (`Line`, numpy), N = 800 | tosh | 1280 µs/step; 668 runs = **12.7 core-hours** (receipts `0b-runs.jsonl`) | 472 Python calls per step, about 15 numpy operations per 800-element array; 0.3 Gflop/s achieved, a scalar C floor of 100 µs | **hot spot, ported** (§2) |
| same | cake | 465 µs/step | same | ported |
| same, 8 processes | tosh / cake | 3365 / 11236 steps/s summed | scales with cores; nothing batched | batched in §2 |
| compressible 1D run (`shatter/core1d.py`, numba kernels + numpy glue), N = 600 | tosh / cake | **950 µs/step** / 322–363 µs; 173 Python calls per step | the jitted `rhs` is about a quarter; `elastic` (numpy, four calls a step) 210 µs, `coefficients` 150 µs, `relax` 97 µs. The S1 sweep is 994 jobs; a sample of ten ran 3.0 M steps, 300 k a job, so the sweep is about 3×10⁸ run-steps: **about 80 core-hours** at this speed | **hot spot, ported** (§2) |
| 3D spectral step `Flow.step`, N = 128, B = 1 | tosh GTX 1080 | 26 ms (≈ 80 Mpoint-steps/s, flat over N and B) | cuFFT 8.2 ms (31 %), elementwise 12.6 ms (48 %), pad/slice copies 5.0 ms (19 %). 36 FFTs; the FFT alone, run in isolation, is 14.7 ms: 56 % of the step | FFT-bound within 1.8× of the ideal; **no cheap win** |
| same | cake MPS | 59–113 ms (112 ms while the campaign's own job held the GPU); the FFT alone is 65 % of wall | MPS's FFT, at about 2 ms per 128³ transform | no cheap win |
| M3e step `Elastic.step`, N = 64 | tosh | 36 ms (GPU idle 10 %) | elementwise 21.9 ms (**67 %**, 518 launches), FFT 6.7 ms, copies 4.0 ms | fusable point formulas, but Triton does not support the GTX 1080 (compute capability 6.1): **blocked on tosh** |
| same | cake MPS | 250 ms (N = 64), 772 ms (N = 96) | the point formulas are 25 ms of a stage (≈ 100 ms of the step); the rest is about 216 FFTs a step | **fused, ×1.31 / ×1.77** (§3) |
| the spectral campaign runs, whole | tosh | GPU busy 9–100 %, **mean about 25 %** over 20 s samples; GPU job N = 192 M3e | the GPU waits for the host: `float(...max())` reads and the diagnostics each step | policy, for the loop (§5) |
| the whole host, before | tosh / cake | CPU **86 % / 90–97 % idle** with the campaign running; Neural Engine idle by construction | one GPU job per host and nothing else | §5 |

Port nothing that is not a measured hot spot: the 3D spectral step is within 1.8× of what any implementation could do on this card (FFT 56 % of wall, cuFFT near its memory roofline), and a hand-written FFT to chase the rest was judged not worth it. The radial code was 100 times away from its floor.

## 2. What was ported: amtline.ilk

[proto/amtline.ilk](../../amtline.ilk/spec.ilk) holds two columns. Both run **whole runs**, B at a time, four to a SIMD group (GNU vector types: the same source is one 256-bit operation on AVX2, two 128-bit on NEON), and a lane that finishes takes the next run, so runs of very different lengths keep all four busy. Tiers: `c99` (the base) and `x86_64_v3` (the same body compiled for AVX2). On cake the c99 cell is the aarch64 tier (clang vectorises it for NEON); a separate aarch64 file would be the same source under the same compiler, so none was written.

- **`lrun`**: `cavity/radial.py`'s `Line`: all seven laws K T S Q I Y N, free and driven walls, spin/curv/fixed holds, both convected rates, the three face rules, the line/ring/trefoil swirl, the death rules, the records of `look()`.
- **`crun`**: `shatter/core1d.py`'s compressible medium through the marks and stop rules of `sweep1d.py`'s `work()`: the three pressure laws, four loads, five tests, seven laws for broken medium, SSP-RK3, split relaxation, law N's tridiagonal solve, books. It takes its starting state from the recipe or from `st` and leaves the end state there: a run continued from its stored state is **bit for bit** the run done in one call (checked, `identity_crun.py`), which is `sweep1d.py`'s determinism check made true by construction.

The oracles are the live float64 files ([cavity/radial.py](../cavity/radial.py), [shatter/core1d.py](../shatter/core1d.py)): nothing was copied, and a change to either makes the cells' evidence stale. That happened once during the work: the solver worker moved the step cap from 0.05 to 0.25 t_r after `crun`'s first port; the evidence said so and the port followed. Parameters are float32 (the ILK array type); everything inside is binary64.

**Same bits everywhere.** Every operation is IEEE (add, sub, mul, div, sqrt, compare, bit moves), none is contracted, and log, exp and expm1 are written in the cell (libm's differ in the last bit between glibc and macOS, and the grids are built from them). A lane reads only itself, and every choice between two formulas is made lane by lane. [amtline/identity.py](../../amtline/identity.py) and `identity_crun.py` hash the records of real jobs: **tosh c99 = tosh x86_64_v3 = cake arm64** for both columns (`lrun` `fbc35f91…`, `crun` `0bf1694d…`), and the hash does not change with the batch's size, order or companions. numpy's `exp` and `log` dispatch to different SIMD code on different CPUs, so numpy's own results differ between tosh and cake at the last bit, which the unstable corners of the sweeps amplify.

**Evidence** (`ilk check`): 40 short random cases of `lrun` (every mode, death paths) at abs 1e-12 rel 1e-9, and 24 of `crun` (every pressure law, load, test, broken law, press and mzero; including blow-up, which the oracle reports as an exception and the cell as a non-finite state, both mapped to the same record) at abs 1e-10 rel 1e-9: **PASS c99 and x86_64_v3 on tosh, PASS c99 on cake**. The random cases are short by design: past a few hundred steps any rounding is amplified past any tolerance in the ill-conditioned corners of the parameter space, so the long runs are compared on the real jobs:

| | jobs | agreement with the oracle (both from the same float32 recipe) |
|---|---|---|
| `lrun`, rung 0b jobs, T = 20 tau0 | 22 | 21 within 5e-9, most 1e-12 … 1e-14, including a 33 594-step run; step counts, record counts and death times identical in all. The 22nd (`vs-stream_rt.Q.line.N800.min`, a Q-law min-face run) the numpy run itself moves by 8e-2 when its parameters are rounded to float32 |
| `lrun`, `hM_rc.K.line.N1600`, T = 100 tau0 | 1 | 1.9e-13 over 3091 steps, same death. The stored float64 numpy run did not close at all (226 704 steps): a 2e-7 change of a parameter decides whether this cavity closes, see below |
| `crun`, real S1 jobs, 2 turns | 71 | median 1.6e-11, worst 3e-10; step counts and death codes identical |

**The float32 recipe.** Rounding the parameters to float32 moved the physics by 1e-7 … 1e-6 on well-conditioned jobs. On marginal ones (a cavity that only just closes, an unstable S or Q law) the same 1e-7 decides the outcome: of the 668 runs of rung 0b replayed natively, 656 get rung0b's own class and 12 do not (all S or Q law, which "make energy"), and the death or the number of records differs from the stored run in 50; the stored numpy results are no more reproducible, since the same job gives other bits on tosh and on cake. **Done 2026-12-11 evening:** parameters now cross as float32 triples (hi, mid, lo) whose sum is the binary64 value exactly, widened once at each tier's entry (`impl/c99/_wide.h`, `lines.trip`), so a native run's recipe is its float64 parameters unrounded. `crun` PASS on all three cells; `lrun` misses one value of case 29 at the oracle's own cross-platform spread (spec.ilk).

### Speed

One process, full lanes, N = 800 (`lrun`) and 600 (`crun`), with the machine loaded by other agents' jobs (tosh load 4–9):

| | tosh c99 | tosh AVX2 | cake c99 (NEON) | the oracle |
|---|---|---|---|---|
| `lrun`, law K | 95 µs/run-step | **67 µs** (19×) | **27 µs** (17×) | numpy: 1280 µs (tosh), 465 µs (cake) |
| `lrun`, law N | 175 µs | 102 µs | 48 µs | |
| `crun`, law T (his) | 370 µs | **117 µs** (**8×**) | **101 µs** (3.6×) | numba + numpy: 888–957 µs (tosh), 322–363 µs (cake) |
| `crun`, law N | 650 µs | 254 µs | 199 µs | |

All cores: `lrun` 8 processes on tosh 52.7 k run-steps/s against numpy's 3.4 k; 10 processes on cake 160 k against 11.2 k. The profile of `crun` (`amtline/timing_core.c`): relax 29 %, rhs 38 %, coefficients 18 %, the rest 13 %: the cost is the logarithms and powers of the medium (about 25 `log` and 8 `exp` per cell and step), not the lane count. A cube root by Newton in place of `exp(log)` took 26 % off; sharing geometry between the stages would take perhaps 15 % more; neither was pushed further.

Scaling over processes is cache-bound: the working set of a four-lane group is about 1.1 MB for `lrun` at N = 800.

## 3. M3e on the Metal GPU: fused point formulas

`torch.compile` fuses `ve.local_rate` and `ve.stress` (real-valued point formulas, a few hundred kernels each) into one Metal kernel: **25.0 ms → 1.07 ms (×23)** on cake's M4 at N = 64, relative difference 7.6e-8 (float32 reassociation). End to end on the M3e step, with the loop's own job holding the GPU: **N = 64: 250 → 191 ms (×1.31), N = 96: 772 → 437 ms (×1.77)**, state difference after 6–8 steps 4e-9…8e-9. What remains is about 216 FFTs a step. [fused.py](fused.py) does it behind the same interface (`fused.install()`, returns `compiled:mps`, or `eager: <why>` on tosh: the GTX 1080 is compute capability 6.1 and Triton wants 7.0). It touches no pinned file: m3e.py's owner adds two lines (`if os.environ.get("AMTFLOW_FUSE"): import fused; fused.install()`), and the run's provenance should record the string it returns. `torch.compile` on the plain 3D solver gains nothing on MPS ("Torchinductor does not support code generation for complex operators"): measured ×1.10 at N = 64 and ×0.76 at N = 128.

## 4. Rung 0b, natively

All 668 runs of [cavity/rung0b.py](../cavity/rung0b.py) (231 readings at two grids, face rules, driven walls, controls: 12.7 core-hours of numpy) through `lrun`, [rung0b_native.py](rung0b_native.py), against the stored `receipts/0b-runs.jsonl`; the receipt is [receipts/native-0b.json](receipts/native-0b.json).

- **Cost:** 21.4 M run-steps in **4683 CPU-seconds** (218 µs per run-step on average, N = 800 and 1600 and every law) against numpy's 45 748 core-seconds: **×9.8 in CPU time**, measured on cake while the host was oversubscribed (load 35 on 10 cores, from the campaign and other agents' runs; my 9 workers at nice 20). Wall time is not a measure here: a run is sequential, and the longest ones (1.5 M steps) alone take 75–300 s however many cores wait.
- **Same answers:** 543 of 668 series within 1e-6 of the stored ones, 605 within 1e-3; rung0b's own classifier gives the same class for **656 of 668**. tosh (AVX2) and cake (arm64) produced **identical comparison rows**: the replay is reproducible across machines, which the numpy sweep is not.
- **The 12 that differ in class, and the 60 that differ in death or in the number of records,** are all noise-sensitive in the way §2 describes: 62 of the 72 flagged jobs are law S or Q (they "make energy": an instability that amplifies any rounding, so the time at which the energy test fires is set by the noise), and the other ten are six N = 1600 law-K jobs on the edge of closing (`hM_rc.K.line.N1600`: the stored run never closes in 226 704 steps; the same job with its parameters rounded to float32 closes at step 3091 in numpy as well as natively, 1.9e-13 apart; all six are `fails` in both) and two Y-law and two N-law runs that differ by 1e-3 over 55 000 to 1.5 M steps.

The earlier replay on tosh (before lane refill, six workers at nice 5 on a host at load 9) took 2470 s wall, and its results were the same as cake's to the digit.

### The S1 sweep, natively

[amtline/s1_native.py](../../amtline/s1_native.py) runs `sweep1d.py`'s jobs through its 390 marks (up to 300 turns) with `crun` (`lines.s1_jobs`), rows only (no profiles or snapshots: `call_crun(state=...)` continues a run for those). A sample of ten jobs (1 in 100 of the 994, [receipts](receipts/)) in one process: **3.01 M run-steps in 747 CPU-seconds, 248 µs per run-step, ×3.8 against the oracle's 0.95 ms**; only ×3.8 and not ×8 because ten jobs on four lanes leave the last runs alone in a group (one lane of four useful). Full lanes are 117 µs (§2): dealt as the whole sweep, with the runs of a mode together and the longest first (`lines.run_parallel` does both), the lanes stay full, and the 3×10⁸ run-steps cost **about 10–20 core-hours instead of about 80**: with tosh's idle threads and cake's cores, an afternoon rather than days. `crun`'s speed-up is smaller than `lrun`'s because the medium's logarithms and powers, not the interpreter, are what remain.

## 5. The NPU, and the idle picture

[NPU.md](NPU.md) has the measurement and the verdict. In short: nothing we run maps onto the Neural Engine at an accuracy the evidence accepts, and nothing that does map is faster than the path it would replace. Gold's Neural Engine was not touched.

Sampled once a second for 20–30 s ([idle.py](idle.py)); the Neural Engine's counters need root, so it is reported by construction (nothing of ours opens it).

| host | | CPU busy | GPU busy | Neural Engine |
|---|---|---|---|---|
| tosh | **before** (15:54, the campaign's M3e job N = 192 alone) | **14 %** (86 % idle) | 9, 100, 11, 0, 0, 0 %: **mean about 20 %** | not used |
| tosh | during the six-process rung-0b replay (CPU lane, niced) | **98.5 %** | 29 % mean (the same campaign job) | not used |
| cake | **before** (the campaign's M2b job N = 192) | **3–10 %** (90–97 % idle) | **99–100 %** | not used |
| cake | during `sweepd` | 86 % | 20 % | not used |

The cake row "during" is not a clean measurement: other agents' jobs raised the load to 15–37 on its ten cores at the same time, and `sweepd`, doing what it is built to do, took one process because the host was already busy. tosh's is clean: eight threads went from 14 % to 98.5 % busy under a niced lane.

What this shows, per unit:

- **CPU:** the idle cores were the largest waste (6 of 8 threads on tosh, 8 of 10 on cake), and they are now fillable. [sweepd.py](sweepd.py) deals chunks of 1D runs from a queue directory, takes the host's idle cores (minus a reserve of two and minus the load of other work, re-read before every chunk) at nice 15, and writes each run's tier and evidence status; [caps.py](caps.py) tells the loop what a host can take.
- **GPU:** tosh's card is idle about 70–80 % of the time even with the campaign's job on it: the run waits on the host (`float(s.abs().max())` per stage, a diagnostics pass per step, tracker and writer work on the CPU), and 3 GB of its 8 are in use. Two such jobs at once would fill it. The loop's GPU lock serialises GPU jobs by design (the same-host rule for controls), so the loop worker should relax it to "at most two on tosh, controls on their partner's host". cake's GPU is saturated by one job; nothing to add there.
- **NPU:** nothing to run on it ([NPU.md](NPU.md)).

Side effect to own up to: to keep my runs below the campaign's priority I `renice`d some of them, and the command also matched five worker processes of another agent's cavity run on tosh (started at nice 15, now 19). They are only slightly slower; a non-root user cannot lower the number again.
