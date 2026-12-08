# A compiled kernel for the M05 Stage 2 O(3) projection

Task: [fast M05 kernel](../../../.tasks/task-nuclear-m05-fast-kernel.md). Package:
[m05core](../../../proto/m05core.ilk/README.md). Reference: upstream `03af72a`,
[trefoil_05_supernucleon_periodic_ladder.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
sha256 `f49585c1…94ff`, imported unmodified. Context: the [final-M05 audit](m05-final-audit.md).

The physics is Binyamin's. The C is ours: the same sums, arranged differently. **Everything below is fidelity,
speed and numerical convergence. Nothing here is a prediction or a test against measurement.** No nucleus outside
M05's nine cores was computed.

## Summary

- **Fidelity.** The C kernel agrees with the Python to better than 5e-12 relative on all nine cores at (6,6,6)
  and (16,16,16), and on two bra ≠ ket (GCM) pairs. The representative counts are identical.
- **Speed**, all nine cores at N = 48, on loaded hosts:

  | host | Python | C, 1 thread | C, all CPUs | peak memory, Python → C |
  |---|---|---|---|---|
  | cake (M4) | 1224 s | 45.8 s (27×) | 9.4 s (130×) | 3.4 GB → 170 MB |
  | tosh (i7-7700K) | 4107 s | 118 s (35×) | 37.1 s (111×) | 2.5 GB → 158 MB |

- **Converged.** All nine at N = 48 agree with the audit's numbers. The run takes about 10 s on cake and 38 s on
  tosh.
- **Drop-in.** With the kernel installed, the upstream `main()` prints the author's output exactly.

## Where the Python spends its time

Line-level profile of the unmodified function on cake ([raw](m05-fast-kernel-work/profile-cake.txt),
[script](m05-fast-kernel-work/profile.py)). The task guessed the determinants and the Hamiltonian kernel. It is
mostly one line of the Hamiltonian kernel.

| case | `k_all5 +=` (L877) | exchange contractions `ex_sub` (L889–899) | dedup key and SVD (L728–740) |
|---|---|---|---|
| ¹⁶O, N = 16 | 14% | < 6% | 49% |
| ²⁸Si, N = 6 | 72% | 8% | < 4% |
| ⁴⁰Ca, N = 6 | 75% | 15% | < 4% |
| ⁵⁶Ni, N = 6 | 66% | 28% | < 4% |

- **L877** builds a (quadruples × N_α² × 5) array in five passes. For ⁵⁶Ni that is about 38,000 × 196 × 5 doubles
  (300 MB) per rotation.
- **`ex_sub`** forms the full (quadruples × N_α²)(N_α² × N_α²) product and then reads one entry per row from each
  of four columns.

## Fidelity

`ilk check proto/m05core.ilk`, evidence keys `m05core:*` in [ledger.json](../../../proto/ledger.json). The
tolerance is 1e-9 relative on each of the four accumulators (norm, H_C3, H_LOCV4, r²). The reference is the
upstream function, called in the same process.

| cell | host | cases | result | max relative difference |
|---|---|---|---|---|
| `proj` c99 | cake (M4, NumPy on Accelerate) | 20 | PASS | 4.7e-12 |
| `proj` c99 | tosh (i7-7700K) | 20 | PASS | 1.5e-12 |
| `proj` x86_64_v3 (AVX2) | tosh | 20 | PASS | 1.4e-12 |
| `vexp` (the kernel's exp) | both | 16 | PASS | within 4.5e-16 relative |
| `svd` (det and singular values) | both | 12 | PASS | within 1e-10 relative |

The 20 `proj` cases are the nine printed winners on (6,6,6) and (16,16,16), plus ¹⁶O and ²⁸Si bra ≠ ket pairs.
The N = 32 and N = 48 timing runs below also compare against Python; the largest difference there is 1.3e-12.

- **Threads.** One thread and all threads give bit-identical results, on both hosts, in every timed case.
- **Between hosts the last digits differ, in Python as much as in C.** cake and tosh disagree by up to 9.5e-10
  relative on the two energy accumulators (about 5e-7 MeV). The Python at N = 32 shows the same differences as
  the C (⁴⁰Ca: 4.3e-10 both). The norm and r², which do not use the engine bank, agree to 4e-14. This is
  consistent with the bank's fits being sensitive to the BLAS; we have not traced it further. The 1e-9 fidelity
  figure is same-host, C against Python.
- **Not checked:** gold. It is not a target for this kernel.

## Speed

[`bench.py`](m05-fast-kernel-work/bench.py) `speed`: one process per run, one run each, timing only the projection
call (not engine setup or grid construction). Cores are the nine printed winners at their printed scales. Raw:
[`speed-cake.json`](m05-fast-kernel-work/speed-cake.json),
[`speed-tosh.json`](m05-fast-kernel-work/speed-tosh.json).

**Both hosts were shared with other workers' jobs, with load averages at or above the CPU count.** The "all CPUs"
columns are therefore pessimistic. The one-thread columns are the steadier comparison.

Python's BLAS setting differs by host:

- **cake:** default settings (Accelerate). CPU time is within a few percent of wall time, so it ran on about one
  core.
- **tosh:** `OPENBLAS_NUM_THREADS=1`. With the default, OpenBLAS threads competed on the loaded host and made
  Python far slower, for example ²⁸Si at N = 32 took 387 s wall and 923 s CPU. We stopped that run after seven
  cores ([`speed-tosh-pydefault.json`](m05-fast-kernel-work/speed-tosh-pydefault.json)) and do not use it as the
  baseline, because it would flatter the C.

<!-- tables:speed -->

#### cake, N = 32

| core | reps | Python wall s | Python CPU s | C 1 thread s | C all CPUs s | Py / C1 | Py / Call | peak MiB Py / C | max rel diff |
|---|---|---|---|---|---|---|---|---|---|
| 16O | 656 | 1.03 | 1.72 | 0.07 | 0.02 | 15× | 43× | 180 / 110 | 2.4e-13 |
| 20Ne | 8059 | 14.5 | 15.1 | 0.85 | 0.18 | 17× | 80× | 224 / 111 | 1.1e-13 |
| 24Mg | 993 | 4.98 | 5.21 | 0.29 | 0.08 | 17× | 63× | 275 / 110 | 2.4e-13 |
| 28Si | 1769 | 19.0 | 19.3 | 1.09 | 0.24 | 17× | 81× | 334 / 110 | 2.1e-13 |
| 32S | 600 | 13.7 | 14.5 | 0.79 | 0.18 | 17× | 76× | 418 / 110 | 1.6e-13 |
| 36Ar | 2201 | 103 | 103 | 4.42 | 0.92 | 23× | 111× | 505 / 110 | 1.4e-13 |
| 40Ca | 186 | 23.7 | 24.4 | 1.03 | 0.22 | 23× | 105× | 612 / 111 | 1.9e-13 |
| 52Fe | 553 | 334 | 345 | 7.82 | 1.65 | 43× | 202× | 1175 / 115 | 2.3e-13 |
| 56Ni | 90 | 80.0 | 83.9 | 2.33 | 0.46 | 34× | 175× | 1494 / 123 | 1.3e-12 |
| **all nine** | | **593** | 612 | **18.7** | **3.96** | **32×** | **150×** | | |

1-minute load before the runs: 13–34.

#### cake, N = 48

| core | reps | Python wall s | Python CPU s | C 1 thread s | C all CPUs s | Py / C1 | Py / Call | peak MiB Py / C | max rel diff |
|---|---|---|---|---|---|---|---|---|---|
| 16O | 2040 | 3.38 | 3.38 | 0.25 | 0.07 | 13× | 50× | 381 / 162 | 2.5e-13 |
| 20Ne | 3249 | 8.02 | 8.02 | 0.58 | 0.13 | 14× | 61× | 511 / 159 | 9.5e-14 |
| 24Mg | 3279 | 18.0 | 18.0 | 0.95 | 0.21 | 19× | 87× | 675 / 160 | 2.3e-13 |
| 28Si | 5371 | 56.3 | 56.3 | 3.43 | 0.69 | 16× | 82× | 864 / 159 | 1.1e-13 |
| 32S | 1886 | 44.9 | 44.9 | 2.53 | 0.52 | 18× | 86× | 1093 / 159 | 1.8e-13 |
| 36Ar | 921 | 45.3 | 45.3 | 2.85 | 0.58 | 16× | 78× | 1365 / 160 | 8.5e-14 |
| 40Ca | 520 | 68.9 | 68.9 | 3.25 | 0.61 | 21× | 113× | 1679 / 162 | 2.7e-13 |
| 52Fe | 1768 | 805 | 833 | 25.5 | 5.27 | 32× | 153× | 2870 / 163 | 2.9e-13 |
| 56Ni | 269 | 174 | 182 | 6.51 | 1.37 | 27× | 127× | 3409 / 170 | 7.4e-13 |
| **all nine** | | **1224** | 1260 | **45.8** | **9.44** | **27×** | **130×** | | |

1-minute load before the runs: 11–32.

#### tosh, N = 32

| core | reps | Python wall s | Python CPU s | C 1 thread s | C all CPUs s | Py / C1 | Py / Call | peak MiB Py / C | max rel diff |
|---|---|---|---|---|---|---|---|---|---|
| 16O | 656 | 3.29 | 3.23 | 0.17 | 0.08 | 19× | 42× | 159 / 102 | 3.5e-14 |
| 20Ne | 8059 | 39.7 | 39.4 | 2.47 | 0.76 | 16× | 52× | 194 / 103 | 6.6e-14 |
| 24Mg | 993 | 14.7 | 14.5 | 0.83 | 0.30 | 18× | 50× | 248 / 102 | 4.1e-14 |
| 28Si | 1769 | 57.8 | 57.2 | 2.63 | 0.69 | 22× | 83× | 301 / 101 | 6.2e-14 |
| 32S | 600 | 43.6 | 43.2 | 1.80 | 0.68 | 24× | 64× | 331 / 102 | 2.0e-13 |
| 36Ar | 2201 | 304 | 302 | 11.7 | 3.95 | 26× | 77× | 392 / 103 | 1.2e-13 |
| 40Ca | 186 | 56.6 | 55.9 | 2.65 | 0.90 | 21× | 63× | 460 / 102 | 3.3e-13 |
| 52Fe | 553 | 779 | 771 | 20.2 | 6.62 | 39× | 118× | 937 / 105 | 5.2e-14 |
| 56Ni | 90 | 199 | 198 | 5.44 | 1.88 | 37× | 106× | 1255 / 105 | 4.7e-13 |
| **all nine** | | **1498** | 1484 | **47.9** | **15.8** | **31×** | **95×** | | |

1-minute load before the runs: 9–17.

#### tosh, N = 48

| core | reps | Python wall s | Python CPU s | C 1 thread s | C all CPUs s | Py / C1 | Py / Call | peak MiB Py / C | max rel diff |
|---|---|---|---|---|---|---|---|---|---|
| 16O | 2040 | 10.1 | 10.0 | 0.56 | 0.14 | 18× | 73× | 362 / 155 | 7.7e-14 |
| 20Ne | 3249 | 19.8 | 19.6 | 1.61 | 0.61 | 12× | 32× | 447 / 155 | 7.8e-14 |
| 24Mg | 3279 | 49.0 | 48.5 | 2.76 | 0.98 | 18× | 50× | 582 / 155 | 2.2e-14 |
| 28Si | 5371 | 179 | 177 | 8.19 | 1.98 | 22× | 90× | 740 / 155 | 2.1e-13 |
| 32S | 1886 | 141 | 140 | 6.09 | 1.96 | 23× | 72× | 922 / 155 | 1.9e-13 |
| 36Ar | 921 | 141 | 139 | 7.71 | 2.54 | 18× | 56× | 1129 / 156 | 9.5e-14 |
| 40Ca | 520 | 161 | 159 | 8.12 | 2.62 | 20× | 62× | 1374 / 156 | 2.2e-13 |
| 52Fe | 1768 | 2732 | 2700 | 66.2 | 21.0 | 41× | 130× | 2210 / 157 | 1.2e-13 |
| 56Ni | 269 | 674 | 666 | 17.0 | 5.36 | 40× | 126× | 2536 / 158 | 3.2e-13 |
| **all nine** | | **4107** | 4059 | **118** | **37.1** | **35×** | **111×** | | |

1-minute load before the runs: 8–15.

<!-- /tables -->

**The AVX2 tier is 1.4× faster than the base tier** on tosh, one thread, N = 32: ²⁸Si 3.8 → 2.7 s, ⁵⁶Ni 7.5 → 5.5 s,
two runs each ([`tier-tosh.txt`](m05-fast-kernel-work/tier-tosh.txt)). The tosh C timings above use it.

## Gas (operation counts)

Dominant terms only, derived from the C kernel's own counters (rows, centres, lanes). Nothing was instrumented in
Python, and the rotation screen is excluded from both. The formulas are `gas()` in
[`report.py`](m05-fast-kernel-work/report.py).

<!-- tables:gas -->

| core | quadruple rows | centres | exp Python | exp C | MAC Python | MAC C | MAC ratio |
|---|---|---|---|---|---|---|---|
| 16O | 5.22e+05 | 2.04e+05 | 5.69e+07 | 2.82e+07 | 9.46e+08 | 2.14e+08 | 4× |
| 20Ne | 2.03e+06 | 7.31e+05 | 3.13e+08 | 1.52e+08 | 7.22e+09 | 1.03e+09 | 7× |
| 24Mg | 4.25e+06 | 1.45e+06 | 8.88e+08 | 3.44e+08 | 2.79e+10 | 2.24e+09 | 12× |
| 28Si | 1.29e+07 | 4.21e+06 | 3.53e+09 | 1.42e+09 | 1.47e+11 | 8.66e+09 | 17× |
| 32S | 7.73e+06 | 2.44e+06 | 2.7e+09 | 9.24e+08 | 1.44e+11 | 5.49e+09 | 26× |
| 36Ar | 6.04e+06 | 1.87e+06 | 2.62e+09 | 9.47e+08 | 1.75e+11 | 5.4e+09 | 32× |
| 40Ca | 5.2e+06 | 1.57e+06 | 2.75e+09 | 8.78e+08 | 2.25e+11 | 4.93e+09 | 46× |
| 52Fe | 5.05e+07 | 1.46e+07 | 4.41e+10 | 1.42e+10 | 6.04e+12 | 7.54e+10 | 80× |
| 56Ni | 1.03e+07 | 2.96e+06 | 1.04e+10 | 3.08e+09 | 1.65e+12 | 1.63e+10 | 101× |

<!-- /tables -->

The measured speedup is smaller than the multiply-add ratio at large N_α. After the rearrangement the C cost is
mostly `exp`, and that count falls by only about 3×.

## Converged runs

All nine cores with the C kernel on `euler_grid_o3(48,48,48)` (221,184 rotations), with N = 40 beside it. Two
sets: the printed winners, and the audit's variational winners (scale minimised,
[audit §3](m05-final-audit.md)). Energies in MeV, radii in fm. tosh ran N = 48 only.

<!-- tables:converged -->

#### Converged, printed winners, cake

| core | architecture | s fm | E_C3 | E_LOCV4 | r_E | E_LOCV4 N48 − N40 | wall s N=48 |
|---|---|---|---|---|---|---|---|
| 16O | T_d Tetrahedron | 1.60 | -130.950 | -132.430 | 2.5584 | +0.0000 | 0.06 |
| 20Ne | C_3v Stretched Pin (4a+a) | 1.70 | -155.459 | -156.515 | 3.0211 | +0.0000 | 0.14 |
| 24Mg | D_2h Prolate Bitetrahedron | 1.98 | -184.638 | -187.057 | 2.9524 | +0.0000 | 0.21 |
| 28Si | D_5h Pentagonal Bipyramid | 2.35 | -209.502 | -211.134 | 3.2309 | +0.0000 | 0.69 |
| 32S | D_2d Bisdisphenoid | 2.05 | -265.949 | -270.982 | 3.1263 | +0.0000 | 0.53 |
| 36Ar | D_3h Tricapped Prism | 2.18 | -301.176 | -305.039 | 3.3367 | +0.0000 | 0.58 |
| 40Ca | D_4d Bicapped Antiprism | 2.32 | -330.619 | -336.323 | 3.3798 | +0.0000 | 0.64 |
| 52Fe | I_h Icosahedral 1a+12a | 2.55 | -471.221 | -479.274 | 3.6615 | -0.0022 | 5.31 |
| 56Ni | O_h FCC Cage (6a+8a) | 2.68 | -498.008 | -510.292 | 3.7389 | -0.0502 | 1.39 |

All nine at N = 48: 9.6 s wall, 67.9 s CPU.

#### Converged, variational winners, cake

| core | architecture | s fm | E_C3 | E_LOCV4 | r_E | E_LOCV4 N48 − N40 | wall s N=48 |
|---|---|---|---|---|---|---|---|
| 16O | T_d Tetrahedron | 1.60 | -130.950 | -132.430 | 2.5584 | +0.0000 | 0.07 |
| 20Ne | C_3v Stretched Pin (4a+a) | 1.45 | -159.681 | -161.815 | 2.8223 | +0.0000 | 0.14 |
| 24Mg | D_2h Prolate Bitetrahedron | 1.90 | -184.435 | -187.311 | 2.9069 | -0.0000 | 0.20 |
| 28Si | C_3v Capped Octahedron | 2.10 | -224.448 | -228.805 | 3.0228 | -0.0000 | 2.15 |
| 32S | D_2d Bisdisphenoid | 1.90 | -265.565 | -272.503 | 3.0337 | -0.0000 | 0.52 |
| 36Ar | D_3h Tricapped Prism | 1.78 | -313.796 | -323.975 | 3.0552 | -0.0000 | 0.60 |
| 40Ca | D_4d Bicapped Antiprism | 2.07 | -331.999 | -341.992 | 3.2135 | +0.0000 | 0.62 |
| 52Fe | I_h Icosahedral 1a+12a | 2.20 | -482.019 | -500.620 | 3.4034 | -0.0003 | 6.75 |
| 56Ni | O_h FCC Cage (6a+8a) | 2.38 | -502.514 | -525.967 | 3.5161 | -0.0105 | 1.43 |

All nine at N = 48: 12.5 s wall, 90.4 s CPU.

#### Converged, printed winners, tosh

| core | architecture | s fm | E_C3 | E_LOCV4 | r_E | E_LOCV4 N48 − N40 | wall s N=48 |
|---|---|---|---|---|---|---|---|
| 16O | T_d Tetrahedron | 1.60 | -130.950 | -132.430 | 2.5584 | — | 0.25 |
| 20Ne | C_3v Stretched Pin (4a+a) | 1.70 | -155.459 | -156.515 | 3.0211 | — | 0.53 |
| 24Mg | D_2h Prolate Bitetrahedron | 1.98 | -184.638 | -187.057 | 2.9524 | — | 0.91 |
| 28Si | D_5h Pentagonal Bipyramid | 2.35 | -209.502 | -211.134 | 3.2309 | — | 2.75 |
| 32S | D_2d Bisdisphenoid | 2.05 | -265.949 | -270.982 | 3.1263 | — | 2.11 |
| 36Ar | D_3h Tricapped Prism | 2.18 | -301.176 | -305.039 | 3.3367 | — | 2.53 |
| 40Ca | D_4d Bicapped Antiprism | 2.32 | -330.619 | -336.323 | 3.3798 | — | 2.68 |
| 52Fe | I_h Icosahedral 1a+12a | 2.55 | -471.221 | -479.274 | 3.6615 | — | 20.4 |
| 56Ni | O_h FCC Cage (6a+8a) | 2.68 | -498.008 | -510.292 | 3.7389 | — | 5.52 |

All nine at N = 48: 37.7 s wall, 115.1 s CPU.

#### Converged, variational winners, tosh

| core | architecture | s fm | E_C3 | E_LOCV4 | r_E | E_LOCV4 N48 − N40 | wall s N=48 |
|---|---|---|---|---|---|---|---|
| 16O | T_d Tetrahedron | 1.60 | -130.950 | -132.430 | 2.5584 | — | 0.20 |
| 20Ne | C_3v Stretched Pin (4a+a) | 1.45 | -159.681 | -161.815 | 2.8223 | — | 0.58 |
| 24Mg | D_2h Prolate Bitetrahedron | 1.90 | -184.435 | -187.311 | 2.9069 | — | 0.94 |
| 28Si | C_3v Capped Octahedron | 2.10 | -224.448 | -228.805 | 3.0228 | — | 7.46 |
| 32S | D_2d Bisdisphenoid | 1.90 | -265.565 | -272.503 | 3.0337 | — | 2.08 |
| 36Ar | D_3h Tricapped Prism | 1.78 | -313.796 | -323.975 | 3.0552 | — | 2.11 |
| 40Ca | D_4d Bicapped Antiprism | 2.07 | -331.999 | -341.992 | 3.2135 | — | 2.81 |
| 52Fe | I_h Icosahedral 1a+12a | 2.20 | -482.019 | -500.620 | 3.4034 | — | 27.3 |
| 56Ni | O_h FCC Cage (6a+8a) | 2.38 | -502.514 | -525.967 | 3.5161 | — | 7.03 |

All nine at N = 48: 50.5 s wall, 152.1 s CPU.

cake vs tosh over 18 converged runs: max relative difference 9.5e-10

<!-- /tables -->

- **Agreement with the audit.** E_LOCV4 matches the audit's Python values (on its N = 32–48 grids) to within
  0.015 MeV, for example ⁵²Fe −479.274 against −479.27 and ⁵⁶Ni −510.292 against −510.29.
- **Convergence.** N = 40 → 48 changes E_LOCV4 by ≤ 0.002 MeV except for ⁵⁶Ni (0.05 MeV printed, 0.01
  variational). ⁵⁶Ni is the one core where a still finer grid might show in the second decimal.

## Drop-in replay of `main()`

`python3 proto/m05core.ilk/m05core.py replay` runs the upstream `main()` with only `su4_proj_alphasq` replaced.
The printout equals `trefoil_05_Output.txt` except for the elapsed-time line (the author's capture also ends with an
exit-code line)
([`replay-cake.txt`](m05-fast-kernel-work/replay-cake.txt)).

| cake, `main()` | wall s |
|---|---|
| upstream Python (two runs, load 36–40) | 52.3, 51.3 |
| with the kernel (load 40–49) | 54.3, 46.0, 16.7 |

- The kernel takes **0.8 s** of the run (99 calls) in both runs that timed it. The 54.3 s run did not time it,
  and its file was overwritten by the 46.0 s run.
- The rest of `main()` is other upstream code. Its wall time varied from 16 to 54 s under changing load, so we
  claim no ratio for the whole program. The 16.7 s run had `VECLIB_MAXIMUM_THREADS=1`
  ([`replay-1blas-cake.txt`](m05-fast-kernel-work/replay-1blas-cake.txt)).
- The `main()` grids are small ((6,6,6) and below), so the projection is not its cost on a fast machine. The
  kernel matters for converged grids.

## Hosts, wall time, memory

<!-- tables:hosts -->

| run | host | wall s | peak RSS MiB |
|---|---|---|---|
| Python, N = 32, 9 cores | cake | 593.2 | 1494 |
| Python, N = 48, 9 cores | cake | 1224.1 | 3409 |
| C, 1 thread, N = 32, 9 cores | cake | 18.7 | 120 |
| C, 1 thread, N = 48, 9 cores | cake | 45.8 | 166 |
| C, all CPUs, N = 32, 9 cores | cake | 4.0 | 123 |
| C, all CPUs, N = 48, 9 cores | cake | 9.4 | 170 |
| converged runs, 36 projections | cake | 38.3 | 166 |
| Python, N = 32, 9 cores | tosh | 1498.4 | 1255 |
| Python, N = 48, 9 cores | tosh | 4107.4 | 2536 |
| C, 1 thread, N = 32, 9 cores | tosh | 47.9 | 105 |
| C, 1 thread, N = 48, 9 cores | tosh | 118.3 | 158 |
| C, all CPUs, N = 32, 9 cores | tosh | 15.8 | 105 |
| C, all CPUs, N = 48, 9 cores | tosh | 37.1 | 158 |
| converged runs, 18 projections | tosh | 88.1 | 157 |

cake: macOS-27.0.1-arm64-arm-64bit-Mach-O, 10 CPUs, Python 3.14.10, NumPy 2.5.4, SciPy 1.18.1, Apple clang version 21.0.0 (clang-2100.3.34.2).

tosh: Linux-7.3.6-11-omarchy-x86_64-with-glibc2.44, 8 CPUs, Python 3.12.16, NumPy 2.5.5, SciPy 1.18.1, cc (GCC) 16.2.1 20260810.

<!-- /tables -->

## For Binyamin

1. **A drop-in is available.** Copy the folder `proto/m05core.ilk/` beside the script, then add before the call to
   `main()`:

   ```python
   sys.path.insert(0, "m05core.ilk")
   import m05core
   m05core.install(sys.modules[__name__])
   ```

   It needs gcc or clang and compiles itself on first use. Linux and macOS are tested; Windows is not, and MSVC
   will not build it. At N = 48 all nine printed cores take about 10 s on an M4 mini instead of about 20 minutes.
2. **Converged defaults are now cheap.** The audit's suggestion (N ≥ 40, and minimise the scale) costs seconds per
   energy evaluation with the kernel (at most 7 s at N = 48 on cake in the runs above).
3. **Two Python-only changes would help without any C.** We have not timed either.
   - In `ex_sub`, compute only the four entries per row that are read, not `km_sub @ m_ex_mat`.
   - The pocket matrix depends on (i,j,k,l) only through the centre of {i,j} and {k,l}, so rows that share a
     centre can share it. This cuts the L877 work by about 3.5× at N_α = 14.

## Limits

- Fidelity to the Python is not physical accuracy. A faster kernel does not change anything the audit found
  about the cores.
- Only `su4_proj_alphasq` is ported. `prep_su4_cfg`, the engine and Stages 3–4 are still the Python.
- The kernel matches the 03af72a function. If upstream changes `su4_proj_alphasq`, the golden check will fail on
  the new file hash, and the C must be updated by hand.
