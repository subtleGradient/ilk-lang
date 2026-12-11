# amtflow: where the wall time goes, and what was done about it

Measured 2026-12-11 on tosh (i7-7700K, 4 cores / 8 threads, AVX2; GTX 1080) and cake (M4 mini, 4P + 6E cores, GPU, Neural Engine). Both hosts were running the campaign (and, on tosh, other agents' jobs: load 4–9 on 8 threads) while this was measured, so absolute numbers are noisy by up to 1.5×; every before/after pair below was taken in the same session on the same host. Tools: [bench/prof.py](../bench/prof.py) (kernel breakdown), [idle.py](idle.py), [../../amtline/bench.py](../../amtline/bench.py), [../../amtline/scale.py](../../amtline/scale.py). Task and coordination: [README.md](README.md).

## 1. The profile

| workload | host | step or run cost | where the time goes | verdict |
|---|---|---|---|---|
| 1D radial shell run (`Line`, numpy), N = 800 | tosh | 1280 µs/step; 668 runs = **12.7 core-hours** (receipts `0b-runs.jsonl`) | 472 Python calls per step, about 15 numpy operations per 800-element array; 0.3 Gflop/s achieved, a scalar C floor of 100 µs | **hot spot, ported** (§2) |
| same | cake | 465 µs/step | same | ported |
| same, 8 processes | tosh / cake | 3365 / 11236 steps/s summed | scales with cores; nothing batched | batched in §2 |
| 3D spectral step `Flow.step`, N = 128, B = 1 | tosh GTX 1080 | 26 ms (≈ 80 Mpoint-steps/s, flat over N and B) | cuFFT 8.2 ms (31 %), elementwise 12.6 ms (48 %), pad/slice copies 5.0 ms (19 %). 36 FFTs; the FFT alone, run in isolation, is 14.7 ms: 56 % of the step | FFT-bound within 1.8× of the ideal; **no cheap win** |
| same | cake MPS | 59–113 ms (112 ms while the campaign's own job held the GPU); the FFT alone is 65 % of wall | MPS's FFT, at about 2 ms per 128³ transform | no cheap win |
| M3e step `Elastic.step`, N = 64 | tosh | 36 ms (GPU idle 10 %) | elementwise 21.9 ms (**67 %**, 518 launches), FFT 6.7 ms, copies 4.0 ms | fusable point formulas, but Triton does not support the GTX 1080 (compute capability 6.1): **blocked on tosh** |
| same | cake MPS | 250 ms (N = 64), 772 ms (N = 96) | the point formulas are 25 ms of a stage (≈ 100 ms of the step); the rest is about 216 FFTs a step | **fused, ×1.31 / ×1.77** (§3) |
| the spectral campaign runs, whole | tosh | GPU busy 9–100 %, **mean about 25 %** over 20 s samples; GPU job N = 192 M3e | the GPU waits for the host: `float(...max())` reads and the diagnostics each step | policy, for the loop (§5) |
| the whole host, before | tosh / cake | CPU **86 % / 90–97 % idle** with the campaign running; Neural Engine idle by construction | one GPU job per host and nothing else | §5 |

Port nothing that is not a measured hot spot: the 3D spectral step is within 1.8× of what any implementation could do on this card (FFT 56 % of wall, cuFFT near its memory roofline), and a hand-written FFT to chase the rest was judged not worth it. The radial code was 100 times away from its floor.

## 2. What was ported: amtline.ilk, `lrun`

[proto/amtline.ilk](../../amtline.ilk/spec.ilk) holds whole runs of `Line` (all seven laws K T S Q I Y N, free and driven walls, spin/curv/fixed holds, both convected rates, the three face rules, line/ring/trefoil swirl profiles, the death rules and the records of `look()`). One call runs B runs, four at a time as the lanes of a SIMD group. The oracle is the live float64 [cavity/radial.py](../cavity/radial.py): a change to it makes every cell's evidence stale. Parameters are float32 (the ILK array type) and everything inside is binary64.

- **Tiers:** `c99` (the base, GNU vector types, runs on every CPU; clang on cake gets NEON from it) and `x86_64_v3` (the same body compiled for AVX2, 256-bit lanes). On cake the c99 cell is the aarch64 tier: a separate aarch64 file would be the same source under the same compiler, so none was written.
- **Same bits everywhere:** every operation is IEEE (add, sub, mul, div, sqrt, compare, bit moves), no contraction, and log, exp and expm1 are written in the cell (libm's differ in the last bit between glibc and macOS, and the grid is built from them). `amtline/identity.py` hashes the records of 15 real jobs in different batch compositions: **tosh c99 = tosh x86_64_v3 = cake arm64, sha256 `fbc35f91…`**. A run's bits do not depend on its batch mates or on the host: the recipe-replay rule holds across machines, which numpy's `exp` and `log` (SIMD dispatch differs by CPU) do not give. For the noise-sensitive corners (see below) that is the difference between a replayable result and a coin toss.
- **Evidence** (`ilk check`): 40 random cases per tier over every mode, N in {40, 64}, B in {1…8}, death paths included, abs 1e-12 rel 1e-9 against `Line`: **PASS c99 and x86_64_v3 on tosh, PASS c99 on cake**. The random cases are short by design: past a few hundred steps any rounding is amplified past any tolerance in the ill-conditioned corners of the parameter space (measured: `amtline/evprobe.py`; of 70 random draws, 32 moved the numpy series by more than 1e-6 when a0 changed by one float32 ulp, so no tolerance on them could mean anything). The long runs are checked on the real jobs: `amtline/compare.py`, T = 20 tau0: **21 of 22 jobs agree to 5e-9 or better** (most to 1e-12…1e-14), including a 33 594-step run, with identical step counts, record counts and death times; the 22nd, `vs-stream_rt.Q.line.N800.min`, is a Q-law, min-face-rule run that numpy itself moves by 8e-2 when its parameters are rounded to float32, so no implementation could agree with another on it.
- **The float32 recipe:** the parameters are rounded to float32 once, and the rounded values are the run's recipe (`lines.recipe`). This moved the physics by 1e-7 … 1e-6 on the 21 well-conditioned jobs (column `recipe` of `compare.py`).

| | tosh (AVX2, one process) | tosh (8 processes, loaded) | cake (one process) | cake (10 processes) | numpy, same host |
|---|---|---|---|---|---|
| law K, N = 800 | **67 µs/run-step** (c99: 95) | 52.7 k run-steps/s | **27 µs** | **160 k run-steps/s** | 1280 µs (tosh), 465 µs (cake); 3.4 k / 11.2 k run-steps/s over 8 processes |
| law N (viscous), N = 800 | 102 µs | | 48 µs | | 910 µs / ? |

Speed-up on one core: **19× on tosh, 17× on cake**; over all the cores, about 15× on tosh (contended) and 14× on cake. Scaling over processes is cache-bound: the working set of a four-lane group at N = 800 is about 1.1 MB, above L2. The next 2–3× is loop fusion (one sweep per RK stage), not more lanes; it was not done because the sweep is already minutes, not hours.

**The sweep that justified it**, all 668 runs of [cavity/rung0b.py](../cavity/rung0b.py) replayed natively: see §4.

## 3. M3e on the Metal GPU: fused point formulas

`torch.compile` fuses `ve.local_rate` and `ve.stress` (real-valued point formulas, a few hundred kernels each) into one Metal kernel: **25.0 ms → 1.07 ms (×23)** on cake's M4 at N = 64, relative difference 7.6e-8 (float32 reassociation). End to end on the M3e step, with the loop's own job holding the GPU: **N = 64: 250 → 191 ms (×1.31), N = 96: 772 → 437 ms (×1.77)**, state difference after 6–8 steps 4e-9…8e-9. What remains is about 216 FFTs a step. [fused.py](fused.py) does it behind the same interface (`fused.install()`, returns `compiled:mps`, or `eager: <why>` on tosh: the GTX 1080 is compute capability 6.1 and Triton wants 7.0). It touches no pinned file: m3e.py's owner adds two lines (`if os.environ.get("AMTFLOW_FUSE"): import fused; fused.install()`), and the run's provenance should record the string it returns. `torch.compile` on the plain 3D solver gains nothing on MPS ("Torchinductor does not support code generation for complex operators"): measured ×1.10 at N = 64 and ×0.76 at N = 128.

## 4. Rung 0b, natively

RUNG0B

## 5. The NPU, and the idle picture

[NPU.md](NPU.md) has the measurement and the verdict. In short: nothing we run maps onto the Neural Engine at an accuracy the evidence accepts, and nothing that does map is faster than the path it would replace. Gold's Neural Engine was not touched.

IDLE
