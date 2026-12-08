# M05 radius without the Hamiltonian: column `rproj`

Compiled `(n_acc, r_acc, σ_m)` of Binyamin's Stage 2 projection
([Module 05](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
upstream `03af72a`). The model and formulas are his; the arrangement of the arithmetic is ours. Everything here is
fidelity and speed. No measured value was read. Code and use:
[m05core README](../../../proto/m05core.ilk/README.md).

## Fidelity

`ilk check proto/m05core.ilk` passes all columns on tosh (`c99`, `x86_64_v3`) and cake (`c99`). `rproj`'s golden set
has 33 projections: the nine winners on (6,6,6) and (16,16,16), two bra≠ket pairs, off-scale (0.6×, 1.4×),
identity and qualifier grids, and a far pair that takes the SVD fallback.

| comparison (max relative difference, 33 cases) | value |
|---|---|
| default (all rotations) vs the same formulas in NumPy over all rotations | 9.0e-15 |
| `dedup=True` vs upstream `su4_proj_alphasq` | 1.1e-14 |
| default vs upstream, `n_acc` and `r_acc` | **1.8e-8** |
| default vs upstream, the ratio `r_acc / n_acc` | **2.2e-9** |

**The ≤ 1e-12 target is met against upstream only with `dedup=True`.** Upstream keys rotation classes on four sums
rounded to 7 decimals. In three golden cases (²⁰Ne and ²⁸Si on (16,16,16), ²⁸Si at 0.6× on (6,6,6)) that merges
rotations that are not equivalent. The default sums every rotation, as `amt_radius.py` already did. On (6,6,6) at
his picked scales the two agree to 7e-15 or better; his (6,5,6) grid is not in the golden set.

- The `c99` and `x86_64_v3` builds give identical bits in the default mode (35 cases on tosh, including both
  (32,32,32) runs). Results do not depend on the thread count.
- Through [amt_check.py](../../anytime/amt_check.py), which now uses the kernel, 13 replay and off-scale radii
  differ from upstream by at most 5.8e-15 fm (tosh) and 4.4e-15 fm (cake).

## Timings

Milliseconds, 1 thread / 3 threads, best of up to 7 repeats. Winners at his picked scale, `OURS` numerics.
"NumPy radius" is `scale_common.radius_point_ms` with BLAS pinned to 1 thread. "Full energy kernel" is column
`proj` (energy and radius). Ratios use 1 thread and the fastest tier. Configuration preparation
(`prep_su4_cfg`, NumPy) is **not** included: 3.3 ms for ⁴⁰Ca and 7.7 ms for ⁵⁶Ni on tosh.
It dominated every tier up to (6,6,6) until `rprep` (below). On these two cores T2 (his final grid) is (6,6,6).

### tosh (i7-7700K, load ≈ 12 on 8 CPUs)

| core | tier | rotations | NumPy radius | full energy kernel | `rproj` c99 | `rproj` x86_64_v3 | `rproj` dedup | vs NumPy | vs full |
|---|---|---|---|---|---|---|---|---|---|
| ⁴⁰Ca | T0 identity | 1 | 0.18 | 8.11 / 7.90 | 0.038 / 0.036 | 0.038 / 0.038 | 0.045 / 0.045 | 5× | 214× |
| ⁴⁰Ca | T1 qualifier | 48 | 1.39 | 15.7 / 15.7 | 0.093 / 0.089 | 0.067 / 0.070 | 0.28 / 0.29 | 21× | 234× |
| ⁴⁰Ca | (6,6,6) | 432 | 15.6 | 193 / 92.5 | 0.68 / 0.35 | 0.43 / 0.22 | 7.96 / 6.25 | 36× | 446× |
| ⁴⁰Ca | (16,16,16) | 8192 | 228 | 396 / 222 | 12.5 / 9.03 | 7.68 / 4.30 | 126 / 55.0 | 30× | 52× |
| ⁴⁰Ca | (32,32,32) | 65536 | 1814 | 2539 / 1252 | 103 / 43.6 | 62.7 / 29.9 | 1097 / 482 | 29× | 40× |
| ⁵⁶Ni | T0 identity | 1 | 0.20 | 47.0 / 47.1 | 0.051 / 0.050 | 0.052 / 0.052 | 0.071 / 0.071 | 4× | 904× |
| ⁵⁶Ni | T1 qualifier | 48 | 2.01 | 48.0 / 48.0 | 0.20 / 0.20 | 0.14 / 0.13 | 1.06 / 1.06 | 14× | 344× |
| ⁵⁶Ni | (6,6,6) | 432 | 21.5 | 146 / 82.8 | 1.00 / 0.59 | 0.66 / 0.31 | 5.13 / 2.50 | 33× | 221× |
| ⁵⁶Ni | (16,16,16) | 8192 | 403 | 871 / 452 | 19.8 / 11.4 | 12.6 / 9.77 | 122 / 78.5 | 32× | 69× |
| ⁵⁶Ni | (32,32,32) | 65536 | 3321 | 5222 / 2560 | 153 / 70.2 | 96.8 / 55.4 | 931 / 580 | 34× | 54× |

### cake (M4, load ≈ 49 on 10 CPUs, so read these loosely)

| core | tier | rotations | NumPy radius | full energy kernel | `rproj` c99 | `rproj` dedup | vs NumPy | vs full |
|---|---|---|---|---|---|---|---|---|
| ⁴⁰Ca | T0 identity | 1 | 0.058 | 2.95 / 2.98 | 0.033 / 0.032 | 0.036 / 0.036 | 2× | 89× |
| ⁴⁰Ca | T1 qualifier | 48 | 1.02 | 5.91 / 8.02 | 0.072 / 0.072 | 0.20 / 0.19 | 14× | 82× |
| ⁴⁰Ca | (6,6,6) | 432 | 4.76 | 72.5 / 53.9 | 0.53 / 0.53 | 3.59 / 4.60 | 9× | 137× |
| ⁴⁰Ca | (16,16,16) | 8192 | 140 | 286 / 112 | 4.47 / 5.50 | 85.0 / 39.7 | 31× | 64× |
| ⁴⁰Ca | (32,32,32) | 65536 | 1206 | 1864 / 674 | 55.2 / 20.1 | 761 / 293 | 22× | 34× |
| ⁵⁶Ni | T0 identity | 1 | 0.061 | 27.4 / 33.5 | 0.042 / 0.043 | 0.053 / 0.056 | 1× | 647× |
| ⁵⁶Ni | T1 qualifier | 48 | 1.37 | 18.6 / 18.7 | 0.15 / 0.15 | 0.69 / 0.69 | 9× | 122× |
| ⁵⁶Ni | (6,6,6) | 432 | 8.44 | 57.1 / 28.9 | 0.74 / 0.66 | 1.78 / 2.60 | 11× | 77× |
| ⁵⁶Ni | (16,16,16) | 8192 | 259 | 623 / 269 | 5.95 / 4.55 | 67.4 / 35.2 | 43× | 105× |
| ⁵⁶Ni | (32,32,32) | 65536 | 2208 | 3927 / 1431 | 73.0 / 24.6 | 594 / 212 | 30× | 54× |

Raw: [tosh](../../anytime/rproj_bench_tosh.json), [cake](../../anytime/rproj_bench_cake.json), from
[rproj_bench.py](../../anytime/rproj_bench.py).

## Radius-only preparation: column `rprep`

The radius reads four things from `prep_su4_cfg`: the centred points, `c`, and the means of the proton and neutron
pocket eigenvalues. A mean eigenvalue is a trace, so `rprep` sums it directly over the N(N+1)/2 distinct midpoints.
It does no eigendecomposition of the pocket matrices, no 4-index transform and no surface projector. The formulas
are his; this arrangement is ours.

**Agreement with `prep_su4_cfg`** (22 golden configurations, the worst of cake and tosh):

| quantity | max relative difference |
|---|---|
| centred points | 0 |
| `c cᵀ` (normwise) | 2.3e-14 |
| `\|det c\|` | 1.8e-14 |
| mean proton / neutron pocket eigenvalue | 1.5e-14 / 2.6e-14 |
| `r_acc / n_acc` on (6,6,6), from either preparation | 2.7e-15 |
| `n_acc`, `r_acc` themselves | **1.2e-13** |

The last row is above 1e-13 (⁵⁶Ni at 0.6×, on cake). On a diagonal pair both accumulators scale as `det(c)⁸`, which
amplifies the rounding of `det c` on both sides. The factor cancels in the radius. The spec holds it to 5e-13.

- The self-overlap condition number is at most 150 over these and the 297 ladder configurations, so the Python's
  1e-10 eigenvalue floor never acts. Nothing is claimed beyond that.
- `rprep`'s `c` has the Python's `c cᵀ` but not its column basis. A `rprep` configuration is for `rproj` only.

## End to end, per tier

Milliseconds from architecture and scale to `r_E`, through [amt_radius.py](../../anytime/amt_radius.py)'s own
functions: centres, preparation, projection, charge radius. Rotation grids are built once per process and are not
included (up to 0.22 s for (32,32,32) on tosh). Neither is process start: the CLI's first answer took about 0.43 s
on cake, with or without the compiled columns. Across all rows and both hosts the three paths agree to
1.4e-13 fm.

### tosh (`x86_64_v3`, load ≈ 8 on 8 CPUs)

| core | tier | both compiled, 1 thread / 3 | `prep_su4_cfg` + `rproj`, 1 / 3 | all NumPy | gain over NumPy |
|---|---|---|---|---|---|
| ⁴⁰Ca | T0 identity | **0.122** / 0.123 | 2.27 / 2.26 | 2.36 | 19× |
| ⁴⁰Ca | T1 qualifier | **0.145** / 0.144 | 2.42 / 2.42 | 3.11 | 21× |
| ⁴⁰Ca | (6,6,6) | **0.392** / 0.265 | 2.67 / 2.55 | 9.65 | 25× |
| ⁴⁰Ca | (16,16,16) | **5.20** / 2.40 | 6.78 / 4.17 | 148 | 28× |
| ⁴⁰Ca | (32,32,32) | **40.4** / 15.6 | 42.1 / 17.5 | 1159 | 29× |
| ⁵⁶Ni | T0 identity | **0.302** / 0.302 | 5.08 / 5.07 | 5.18 | 17× |
| ⁵⁶Ni | T1 qualifier | **0.360** / 0.359 | 5.17 / 5.14 | 6.35 | 18× |
| ⁵⁶Ni | (6,6,6) | **0.740** / 0.489 | 5.53 / 5.29 | 15.8 | 21× |
| ⁵⁶Ni | (16,16,16) | **8.86** / 3.58 | 13.6 / 8.26 | 227 | 26× |
| ⁵⁶Ni | (32,32,32) | **65.6** / 24.8 | 70.6 / 30.2 | 2222 | 34× |

### cake (`c99`, load ≈ 8 to 22 on 10 CPUs)

| core | tier | both compiled, 1 thread / 3 | `prep_su4_cfg` + `rproj`, 1 / 3 | all NumPy | gain over NumPy |
|---|---|---|---|---|---|
| ⁴⁰Ca | T0 identity | **0.064** / 0.065 | 0.767 / 0.768 | 0.810 | 13× |
| ⁴⁰Ca | T1 qualifier | **0.081** / 0.081 | 0.781 / 0.780 | 1.16 | 14× |
| ⁴⁰Ca | (6,6,6) | **0.291** / 0.173 | 0.991 / 0.873 | 5.12 | 18× |
| ⁴⁰Ca | (16,16,16) | **4.26** / 1.89 | 4.96 / 2.60 | 80.7 | 19× |
| ⁴⁰Ca | (32,32,32) | **34.3** / 13.6 | 35.0 / 14.3 | 661 | 19× |
| ⁵⁶Ni | T0 identity | **0.151** / 0.151 | 2.19 / 2.19 | 2.24 | 15× |
| ⁵⁶Ni | T1 qualifier | **0.200** / 0.200 | 2.24 / 2.24 | 2.83 | 14× |
| ⁵⁶Ni | (6,6,6) | **0.428** / 0.286 | 2.47 / 2.34 | 8.23 | 19× |
| ⁵⁶Ni | (16,16,16) | **5.90** / 2.64 | 7.95 / 4.70 | 123 | 21× |
| ⁵⁶Ni | (32,32,32) | **45.2** / 17.6 | 47.3 / 19.3 | 1225 | 27× |

Single steps, in microseconds:

| host | core | centres | `prep_su4_cfg` | `rprep` | charge radius |
|---|---|---|---|---|---|
| tosh | ⁴⁰Ca | 8 | 2099 | 87 | 0.5 |
| tosh | ⁵⁶Ni | 5 | 5040 | 262 | 0.5 |
| cake | ⁴⁰Ca | 5 | 747 | 45 | 0.2 |
| cake | ⁵⁶Ni | 3 | 2166 | 129 | 0.2 |

Raw: [tosh](../../anytime/rproj_e2e_tosh.json), [cake](../../anytime/rproj_e2e_cake.json), from
[rproj_e2e.py](../../anytime/rproj_e2e.py). Loads differ from the kernel-only tables above, so compare within a
table.

## What follows

- (32,32,32) radius takes tens of milliseconds where the full kernel takes seconds. The GAN proposal's falsifier
  ("drop it if it saves less than 5× over the full kernel") is not triggered at these grids. N = 48 was not timed.
- Up to (6,6,6) a query is now under 1 ms on one thread. At T0 and T1 `rprep` is most of it; its exchange sum
  (N⁴, scalar) and its table are the places to look if that ever matters.
- Batching many configurations per call would remove the per-call Python overhead for searches and sweeps.
