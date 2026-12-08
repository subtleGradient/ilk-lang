# Faster free α-centre search on Binyamin's M05

Binyamin: the free-shape search over your M05 α centres is now more than 10× faster. It lands in the same minima
in all but one benchmarked start (a ²⁸Si start that now ends lower; see
[the exception](#one-start-ends-somewhere-else-si-seed-1)). On tosh, the machine that recorded most of our v2 runs,
the newest version is 28× faster on 6–8 α using its GPU. The energy is yours
([Module 05](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
`03af72a`). The gradient, the quadrature frame and the search schedule are ours.

**Provenance: OURS (optimizer and numerics) on UPSTREAM-EXACT `E_LOCV4`.** Accepted fits and their finer-grid
checks are evaluated in double by [m05core](../../proto/m05core.ilk/README.md). Only exposed counts were run
(4–8 α). No measured value was read and nothing is fitted. The frozen
[v2 search](../theory/machines/alpha_shape_gen.py) is unchanged.

## Interface (stable)

The [v3 search rule](../theory/results/alpha-shape-gen-search-rule-v3.md) and its
[driver](../theory/machines/alpha_shape_gen_v3.py) depend on these names. Their meaning does not change; anything
new gets a new name.

| name | contract |
|---|---|
| `fastsearch.setup()` | loads the sha-checked M05 and installs the m05core kernel |
| `fastsearch_run.LADDER` | `(10, 14, 20, 28, 40, 48, 56)` |
| `fastsearch_run.run_start(count, seed, mode, engine, write)` | one start; `write(**row)` gets JSONL rows shaped like `alpha_shape_gen.py`'s; returns the accepted record (with `points`, `double_max_gradient`) or `None` |
| `--mode` | `grad`: v2's optimizer, exact-gradient numerics. `warm`: also carries the inverse Hessian between grids (v3). `fast`: also long-axis frame and unequal orders (not in v3) |
| `--engine cpu` | reverse-mode gradient in double ([fastsearch_adj.c](fastsearch_adj.c)) |
| `--engine gpu` | FP32 central differences, h = 0.02 fm ([fastsearch_gpu.py](fastsearch_gpu.py), byte-identical to `96dd072`) |
| `--engine auto` | `cpu` or `gpu` by the fixed table `engine_for` |
| `--engine gpu-adj` | **new**, FP32 reverse mode ([fastsearch_gpu_adj.py](fastsearch_gpu_adj.py)). Not part of v3: adopting it there needs a rule amendment |

Each fit row records the engine it used. Accepted energies, the finer-grid energy and the certificate gradient are
CPU double for every engine. No file here changes `proto/m05core.ilk/`; the bindings only import it.

**Syncs ship uncommitted files.** `tools/ilk-remote` sends the working tree. Do in-progress work on these files in
a separate worktree. (An uncommitted edit of `fastsearch_gpu.py` sat in the shared tree on the night of
2026-12-08, from about 01:10 to 08:23. It was then reverted.)

## GPU reverse mode (`gpu-adj`)

[fastsearch_gpu_adj.h](fastsearch_gpu_adj.h) differentiates the
[batched energy kernel](gpu_proj.md) by hand, one body for CUDA and Metal. One forward and one backward pass
replace 6(Nα−1)+1 energies. [fastsearch_records.py](fastsearch_records.py) rebuilds the kernel's per-configuration
input for many nearby shapes at once (agrees with upstream `prep_su4_cfg` to 3e-16 relative), which chains the
gradient to the centres. On cake, [fastsearch_metal.m](fastsearch_metal.m) is a long-lived server, so Metal no
longer starts a process per call.

**Fidelity**, 26 cases: v2 seed starts of 4–8 α and v2 best shapes of 4, 5, 6 and 8 α, grids 10³ to 20³. Receipts:
[tosh FP32](fastsearch_gpu_check_tosh.json), [tosh FP64](fastsearch_gpu_check_tosh_fp64.json),
[cake FP32](fastsearch_gpu_check_cake.json).

| max error | tosh FP32 | cake FP32 | tosh FP64 |
|---|---|---|---|
| energy vs m05core (MeV) | 7.6e-4 | 7.8e-4 | 7.2e-4 |
| gradient vs CPU adjoint (MeV/fm) | 1.7e-3 | 1.7e-3 | 1.7e-3 |
| directional derivative vs central differences of m05core (MeV/fm) | 7.2e-4 | 7.1e-4 | 7.2e-4 |

FP64 is no closer than FP32, so rounding is not what limits it. The likely cause is the tabulated potentials
(not isolated). For comparison, GPU central differences are within 6e-3 MeV/fm. The search tolerance is 0.05.

**One gradient**, seconds, while other jobs shared both machines:

| Nα, grid | tosh `gpu-adj` | tosh `gpu` | tosh `cpu`, 3 threads | cake `gpu-adj` | cake `cpu`, 2 threads |
|---|---|---|---|---|---|
| 6, 10³ | 0.057 | 0.18 | 0.23 | 0.013 | 0.19 |
| 7, 10³ | 0.15 | 0.54 | 0.41 | 0.022 | 0.38 |
| 8, 10³ | 0.20 | 0.75 | 0.52 | 0.040 | 0.55 |
| 8, 20³ | 0.95 | — | 4.5 | 0.21 | 4.2 |

## Benchmark with ²⁸Si, `gpu-adj` against v3's engines

²⁴Mg, ²⁸Si and ³²S, seeds 0–7, `warm` mode. Each start ran under `gpu-adj` and then under the engine v3 uses on
that host, back to back, one start at a time. The v3 panels were running on both machines throughout.

| host, engine, kernel threads | ²⁴Mg wall (s) | ²⁸Si wall (s) | ³²S wall (s) | total | vs v2 receipts | same minimum |
|---|---|---|---|---|---|---|
| v2 receipts | 3,033 | 4,178 | 12,182 | 19,393 | 1 | — |
| tosh `gpu-adj`, 3 | 149 | 225 | 308 | 682 | **28.4×** | 23/24 |
| tosh `gpu`, 3 | 224 | 435 | 662 | 1,322 | 14.7× | 23/24 |
| cake `gpu-adj`, 2 | 70 | 160 | 272 | 502 | 38.6× (mostly other host) | 23/24 |
| cake `auto`, 2 | 147 | 387 | 672 | 1,207 | 16.1× (mostly other host) | 23/24 |

- **Paired gain of `gpu-adj`:** 1.9× on tosh and 2.4× on cake. By count (tosh): 1.5× at 6 α, 1.9× at 7, 2.2× at 8.
- **Not 10×, as we had guessed.** The gradient got several times cheaper, but each start also computes CPU double
  energies at every grid, the finer-grid check and the certificate. On tosh, optimization levels (which include one
  of those energies each) are now 325 s of 682 s.
- **Matched starts:** all 24 accepted by every engine, |ΔE| ≤ 0.0007 MeV where the minimum matches, certificate
  gradient ≤ 0.049 MeV/fm.
- **²⁸Si receipts** are from two hosts: seeds 0–3 on tosh (one shared file; per-start time taken from its rows),
  seeds 4–7 on cake with 6 threads.

### One start ends somewhere else: ²⁸Si seed 1

The v2 receipt ends at −240.9851 MeV. All four rows above end at −241.1739 MeV, 0.189 MeV lower, which is the
minimum v2's seed 5 found. [Diagnosis](fastsearch_basin_7_1.json) with the exact CPU gradient
([script](fastsearch_basin.py)):

- `grad` mode (fresh Hessian at every grid, as v2) reproduces v2: −240.9850.
- `warm` mode goes elsewhere: at 14³ it takes 37 iterations instead of 8 and leaves the valley.
- v2's point is stationary to within tolerance (max gradient 0.016 MeV/fm on 28³ and 40³).

So **carrying the Hessian can change which minimum a start reaches.** The cause is `warm`, not the gradient engine.
v3 uses `warm`, so its starts need not match v2's one for one. The confirmed ²⁸Si best (−245.4223) is not affected.

## Earlier benchmark against the v2 receipts (²⁴Mg, ³²S)

Sixteen starts: ²⁴Mg and ³²S, v2 seeds 0–7. The reference is the wall time in each
[recorded v2 receipt](../theory/results/alpha-shape-gen-v2-replay.md) (tosh, 3 threads, 15,215 s summed).
Every variant keeps v2's starts, BFGS tolerance, grid ladder and acceptance thresholds unless stated.

| variant | host, resources | summed wall (s) | speedup | median per start | accepted, within 0.01 MeV | max \|ΔE\| (MeV) |
|---|---|---|---|---|---|---|
| v2 receipts | tosh, 3 threads | 15,215 | 1 | 1 | — | — |
| adjoint gradient only | tosh, 3 threads, load ≈14 | 2,533 | 6.0× | 5.1× | 16/16 | 0.0004 |
| GPU gradient | tosh, GTX 1080 + 3 threads | 957 | 15.9× | 15.4× | 16/16 | 0.0006 |
| GPU gradient + carried Hessian | tosh, GTX 1080 + 3 threads | 814 | **18.7×** | 19.2× | 16/16 | 0.0005 |
| adjoint + carried Hessian + long-axis grids | cake, 4 threads | 701 | 21.7× (other host) | 18.0× | 16/16 | 0.0006 |
| adjoint/Metal chosen per level + carried Hessian | cake, M4 GPU + 4 threads | 470 | 32.3× (other host) | 28.2× | 16/16 | 0.0005 |

The cake rows compare a faster machine with tosh receipts. The like-for-like cake measurement is this one, where
the frozen v2 script and the adjoint-only version ran back to back on cake under the same load:

| start | v2 on cake (s) | adjoint only (s) | speedup |
|---|---|---|---|
| ²⁴Mg seed 5 | 103.2 | 11.3 | 9.1× |
| ²⁴Mg seed 1 | 107.6 | 13.2 | 8.2× |
| ³²S seed 2 | 428.7 | 45.8 | 9.4× |
| ³²S seed 7 | 1,624.2 | 108.9 | 14.9× |
| total | 2,263.7 | 179.2 | **12.6×** |

On tosh the adjoint alone fell short of 10× (6.0×), with the machine oversubscribed during our run and the load
during the receipts unrecorded. The GPU variants clear 10× on tosh itself.

"Same minima" means more than energy: over the table's runs the radius differs by at most 0.0007 fm, and the
sorted centre–centre distances by at most 0.027 fm. That includes the starts that end in the higher ³²S basin
(−279.642 MeV), which stay in it.

## Many starts at once

32 starts (4, 5, 6 and 8 α, seeds 0–7), carried Hessian. Their receipts sum to 16,107 s, run one at a time.

| host | at once | batch wall (s) | throughput | accepted, within 0.01 MeV | max \|ΔE\| (MeV) | max double gradient |
|---|---|---|---|---|---|---|
| tosh, GTX 1080, 1 kernel thread each | 3 | 910 | 17.7× | 32/32 | 0.0009 | 0.047 |
| cake, 1 kernel thread each | 4 | 487 | 33× | 32/32 | 0.0009 | 0.050 |

- **Certificate.** Each accepted fit now also gets its exact gradient in double on its own grid. All are within
  v2's tolerance of 0.05 MeV/fm, including the fits found with FP32 gradients.
- **Winners.** The lowest energy per count is within 0.0002 MeV of the v2 checkpoint's best.
- **Concurrency adds little.** Batch throughput (17.7× and 33×) is about the same as the one-at-a-time speedups
  above (18.7× and 32.3×, on the 16 larger starts only), since the starts share the same GPU and cores. We did not
  run the same 32 starts one at a time.

## Gradient: adjoint against GPU finite differences

[fastsearch_adj.c](fastsearch_adj.c) is a hand-written reverse-mode derivative of the m05core projection.
Python chains it through `prep_su4_cfg` by finite differences, which is cheap.

- **Fidelity** ([tosh](fastsearch_gradcheck_tosh.json), [cake](fastsearch_gradcheck_cake.json)): the energy matches
  m05core to 6e-11 MeV. The gradient matches central differences to 3.5e-6 MeV/fm, on gradients of 4–13 MeV/fm.
- **Cost:** 1.2–2.0 energy evaluations (leaving out each receipt's first, warm-up case), against v2's 3(Nα−1)+1 (16 for ²⁴Mg, 22 for ³²S).

The GPU gradient is central differences at h = 0.02 fm through the
[batched FP32 energy kernels](gpu_proj.md). One full gradient, in seconds
([tosh](fastsearch_gpu_compare_tosh.json), [cake](fastsearch_gpu_compare_cake.json)):

| Nα, grid | tosh: CPU adjoint, 3 threads | tosh: GTX 1080 | cake: CPU adjoint, 4 threads | cake: M4 GPU |
|---|---|---|---|---|
| 6, 10³ | 0.46 | **0.09** | **0.11** | 0.33 |
| 6, 14³ | 1.05 | **0.18** | **0.34** | 0.39 |
| 8, 10³ | 1.12 | **0.25** | **0.43** | 0.49 |
| 8, 14³ | 2.81 | **0.50** | 1.10 | **0.76** |
| 8, 20³ | 8.36 | **1.30** | 2.99 | **1.27** |

- GPU against the adjoint: energy within 3.1e-4 MeV, gradient within 0.0083 MeV/fm.
- Both hosts were loaded by other CPU jobs.
- The Metal host of `gpu` starts a process and compiles the kernel on every call. `gpu-adj` does not: it keeps
  one server.
- **Transpose pairing.** For a diagonal state, rotations R and Rᵀ contribute equally. The GPU driver evaluates
  one of each pair with the summed weight, which halves the work.

## The five ideas, measured

| idea | result |
|---|---|
| 1. Evaluate finite-difference points concurrently | **Not worth it on CPU.** Kernel threads already scale (³²S, 10³ on cake: 876, 427, 233 ms at 1, 2, 4 threads). On the GPU, batching the points is what the GPU gradient does. |
| 2. Analytic or cheaper gradients | **The main win.** Adjoint 12.6× paired on cake; GPU differences 15.9× on tosh. |
| 3. Coarse to fine | Long axis on z, then unequal Euler orders (7,14,9), (9,14,16) before 20³. Same basins, 16/16. 701 s on cake; not run against carried Hessian alone on CPU, so its own share is unmeasured. |
| 4. Fewer evaluations in the optimizer | Carrying the inverse Hessian between grids: 957 → 814 s on tosh GPU (15%). L-BFGS was not tried. |
| 5. Many starts in parallel | Works, and every start is independent. See the table above. |

We also skip v2's finer-grid energy at levels where the rule cannot accept anyway. This applies to the batch runs
and later, not to the earlier ²⁴Mg/³²S table.

### Quadrature frame

Error of `E_LOCV4` against 32³, on the two v2 best shapes, in MeV
([receipt](fastsearch_quadrature.json)):

| orders | ²⁴Mg random frame | ²⁴Mg long axis on z | ³²S random frame | ³²S long axis on z |
|---|---|---|---|---|
| 10³ | 2.16 | 0.62 | 4.74 | 2.04 |
| (7,14,9) | 0.18 | 0.05 | 0.15 | 0.26 |
| 14³ | 0.18 | 0.026 | 1.62 | 0.63 |
| (9,14,16) | 0.45 | 0.0007 | 0.048 | 0.018 |
| 20³ | 0.0013 | 0.0001 | 0.23 | 0.019 |

Both choices usually help, but not at every point: ³²S at (7,14,9) is better in the random frame. Unequal α and γ
orders resolve α+γ more finely near β = 0 than equal orders of the same size, which is why 10³ is so poor. For
your fixed-grid tables, an elongated core is more accurate with its long axis on z at no extra cost.

## Limits

- Only 4–8 α benchmarked. 9, 10, 13 and 14 α are untested here, for `gpu-adj` included.
- Eight seeds per count. Same minimum on these does not guarantee it on every start (see ²⁸Si seed 1).
- `gpu-adj` has not been run to a v3 pooled checkpoint, and is not preregistered.
- Timings are on shared, loaded machines. Treat single ratios as ±50%.
- The pooled fine-grid checks of the frozen rule (`alpha_shape_gen_pool.py`) were not rerun on these endpoints,
  and these run files are not in its input format for a frozen checkpoint.
- The GPU path is FP32 and has only been tried on shapes this search visits. The double certificate is the guard.

## Reproduce

Code: [gradient library binding](fastsearch.py), [adjoint kernel](fastsearch_adj.c),
[GPU gradient](fastsearch_gpu.py), [search driver](fastsearch_run.py), [report](fastsearch_report.py),
[gradient check](fastsearch_check.py), [quadrature check](fastsearch_quadrature.py). Raw runs are in
`fastsearch_runs/`.

```sh
R=nuclear/anytime
# tosh, GPU gradient, all sixteen starts (about 15 min)
tools/ilk-remote tosh --lane fastsearch --detach -- $R/fastsearch_gpu.sh 3 NAME --mode warm --engine gpu --counts 6,8
# cake, 32 starts, 4 at once
tools/ilk-remote cake --lane fastsearch --detach -- $R/fastsearch_gpu.sh 1 NAME --mode warm --engine auto --counts 4,5,6,8 --jobs 4
python3 $R/fastsearch_report.py --summary $R/fastsearch_runs/NAME*.jsonl
```

Gradient check and paired benchmark of `gpu-adj`:

```sh
tools/ilk-remote tosh --lane fastsearch -- $R/gpu_proj_run.sh $R/fastsearch_gpu_check.py cuda $R/OUT.json
tools/ilk-remote tosh --lane fastsearch --detach -- $R/fastsearch_bench.sh 3 TAG "gpu-adj gpu" "6 7 8" "0 1 2 3 4 5 6 7"
```

tosh needs the NVRTC venv described in [gpu_proj.md](gpu_proj.md). `--engine cpu` needs no GPU.

## Next

1. Cut the CPU double work per start, which now dominates: for example, run the intermediate-grid energies on the
   GPU and keep double for the accepted fit, its finer check and the certificate. That changes how acceptance is
   computed, so it needs a rule amendment.
2. Report `gpu-adj` timings at 10–14 α, where the gradient is a larger share and the gain should be larger.
3. Batch several starts into one GPU call.
