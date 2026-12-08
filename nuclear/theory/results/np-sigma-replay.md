# Neutron–proton total cross section: M03 replay, archived

**Verdict: archive. This is not a replacement for ENDF.** The finite-range M03 interaction at
upstream `d2bda8d` passes the physics screen on Daub (EXFOR 14356002). Its edge over
ENDF/B-VII.1 there is narrow, it sits high on 47/49 rows, and it reverses under a −0.35% shift of
the data. On Clement (EXFOR 10173003) it fails the ≤3% median screen and loses clearly to ENDF.
Mesh and resolution checks change neither conclusion. Both experiments had already been inspected
in the [Astra review](../../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md)
(§2), so this is a replay, not a preregistered test. Nothing was retuned.

Task: [.tasks/task-nuclear-calc-np-archive.md](../../../.tasks/task-nuclear-calc-np-archive.md).
Machine: [np_sigma.py](../machines/np_sigma.py). Per-row output:
[np-sigma-replay.csv](np-sigma-replay.csv). All numbers below:
[np-sigma-replay-metrics.json](np-sigma-replay-metrics.json).

## What was computed

| Piece | Source | Status |
|---|---|---|
| Interaction bank, A = 2 radial operators (pocket kinetic term, coupled ³S₁–³D₁, ¹S₀) | M03 = `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` L118–135, 274–304, 336–356 at `d2bda8d` (sha256 `6cdebff4…`; byte-identical at `01ada1f`; the machine checks the hash) | upstream, used unchanged |
| Positive-energy solution of those finite-difference operators with the outermost mesh value fixed; match at the last two mesh points to Riccati–Bessel ĵ_l, kr·y_l; triplet K = −BA⁻¹, symmetrised, eigenphases δ₁, δ₂ | extends M03 L336–356 / 407–422 | **ours** |
| σ = πk⁻²[sin²δ_s + 3(sin²δ₁ + sin²δ₂)]; E_cm = E_lab·M_p/(M_p+M_n), non-relativistic k as in M03 L408–409 | FINAL.md §2 | **ours** |
| Gaussian resolution folding | widths from the EXFOR entries (below) | **ours** |
| Zero-range control: a_s = a_np, a_t = ħ/√(2μ\|E_d\|) | FINAL.md §2 | control |

P waves are omitted. [91-audit.md](../../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/91-audit.md)
estimated the diagonal P-wave term and ENDF's capture contribution at < 10⁻⁴ b each at the
endpoints. I did not redo that estimate. The triplet K-matrix is symmetric to ≤ 3×10⁻¹⁰
(relative) on every mesh.

## Reference data

All three files sit in [`nuclear/cards/data/reference/`](../../cards/data/reference/), with source
URLs, fetch date and sha256 recorded in each header.

| File | Content |
|---|---|
| [np-sigma-daub-14356002.csv](../../cards/data/reference/np-sigma-daub-14356002.csv) | Daub et al., PR C 87, 014005 (2013); EXFOR 14356002 (entry 2015-04-14); 49 rows, 155–635 keV; ERR-T is total uncertainty; EN-RSL 5–8 keV |
| [np-sigma-clement-10173003.csv](../../cards/data/reference/np-sigma-clement-10173003.csv) | Clement et al., NP A 183, 51 (1972); EXFOR 10173003 (rev. 2005-09-26); the 56 rows at 501.10–634.20 keV; ERR-S is **statistical only**; EN-RSL 0.2 ns/m |
| [np-sigma-endf-b71-h1-mf3-mt1.csv](../../cards/data/reference/np-sigma-endf-b71-h1-mf3-mt1.csv) | ENDF/B-VII.1 `n-001_H_001.endf`, MAT 125, rev. 532 (2011-12-05), MF3/MT1 points 80–900 keV, lin-lin (INT=2) |

The ENDF file was extracted from the NNDC ENDF/B-VII.1 neutron zip with HTTP range requests. Its
evaluation notes say several total cross-section measurements entered the R-matrix analysis.
Clement predates the evaluation, so neither experiment is out-of-fit for ENDF.

## Calibration replay (no predictive credit)

| Mesh (points / r_max) | E_d (MeV) | a_np (fm) | σ(155 keV) (b) |
|---|---:|---:|---:|
| 960 / 24 fm (M03's own grid) | **−2.224570** | **−23.7400** | **11.0748** |
| 1920 / 24 | −2.222981 | −23.6946 | 11.0613 |
| 1920 / 48 | −2.224826 | −23.7400 | 11.0748 |
| 3840 / 48 | −2.223240 | −23.6946 | 11.0613 |
| 7680 / 48 | −2.222732 | −23.6802 | 11.0570 |
| Richardson limit, observed order | −2.22249 (p = 1.64) | −23.6736 (p = 1.66) | 11.0550 (p = 1.66) |

- M03's own `run_a2_scattering_capture_and_pwave`, called unchanged, gives E_d = −2.224570 MeV
  and a_np = −23.7400 fm. My independent operator build reproduces both on the same grid. The
  singlet positive-energy path agrees with a_np through k cot δ → −1/a (−23.73999 fm at
  E_lab = 10⁻⁷ MeV).
- **Our observation:** the published calibration values hold on M03's 960/24 grid only. In the
  continuum limit of the same operator they move by +2.08 keV and +0.066 fm. The bank appears to
  be tuned to that discretization. This is a numerical property of the replay, not a physics test.
  It does not change any score at the precision quoted below.
- The 155 keV point repeats the debate within the mesh band. FINAL.md gives 11.0748 → 11.0636 b;
  the earlier grid was described only as "approximately" half the spacing and twice the radius.
  Against Daub's 10.78(12) b the prediction is +2.46σ on M03's grid, +2.34σ on 3840/48 and +2.29σ
  at the continuum estimate.

## Mesh sensitivity across both rosters (105 rows)

| Comparison | Max \|Δσ/σ\| over roster |
|---|---:|
| 960/24 vs 3840/48 (the planned check) | **0.122%** |
| 24 → 48 fm at fixed spacing (1920/24 vs 3840/48) | 1.2×10⁻⁵ % |
| 3840/48 vs 7680/48 | 0.039% |
| 960/24 vs Richardson continuum estimate | **0.179%** |
| 3840/48 vs Richardson continuum estimate | 0.056% |

**Passes the < 0.2% gate**, with little margin when measured against the continuum estimate rather
than the refined mesh. The outer radius does not matter; the mesh spacing does. The observed
convergence order is 1.66–1.67 on every row, below the nominal 2 of a central-difference
operator. I did not investigate the cause. Scores below use the 3840/48 mesh as "point"; the
Richardson column is also scored.

## Resolution folding

Gaussian kernel, ±4σ. The M03 curve was computed exactly on a 2.5 keV grid and folded through a
cubic spline; at the roster energies the spline differs from the exact values by at most
5×10⁻⁸ %. ENDF was folded through its lin-lin interpolant.

- Daub: EN-RSL 5–8 keV per row. The EXFOR entry does not say whether that is a FWHM or a σ, so
  both readings were run.
- Clement: 0.2 ns/m over the 250 m path gives a width of 1.96–2.80 keV at these energies (my
  conversion, dE = m_nγ³β²·v·(0.2 ns/m)). Both readings were run here too.

| | Max change of σ from folding: M03 (FWHM / σ reading) | ENDF (FWHM) |
|---|---:|---:|
| Daub | 0.0040% / 0.022% | 0.0024% |
| Clement | 0.00013% / 0.00073% | 0.0034% |

Folding is negligible. The cross section is smooth on keV scales, and no score moves by more than
0.007 percentage points.

## Scores (no floated normalization)

Median absolute relative error; rows within two quoted errors; rows where the prediction is high.

| Daub 14356002, 49 rows | Median | ≤ 2 err | High | Mean signed |
|---|---:|---:|---:|---:|
| M03 point, 3840/48 | **1.661%** | 45 | 47 | +1.77% |
| M03 point, 960/24 (M03 grid) | 1.683% | 44 | 47 | +1.83% |
| M03 Richardson | 1.651% | 45 | 47 | — |
| M03 folded (FWHM / σ) | 1.663% / 1.668% | 45 / 45 | 47 | +1.77% |
| ENDF/B-VII.1 point (folded identical to 0.001) | **1.730%** | 43 | 8 | −1.53% |
| Zero-range control | 9.409% | 0 | 0 | −8.92% |
| *Data −0.35% (sample-mass systematic), sensitivity only:* M03 / ENDF | 2.019% / 1.466% | 41 / 46 | | |

| Clement 10173003, 56 rows (statistical errors only) | Median | ≤ 2 err | High | Mean signed |
|---|---:|---:|---:|---:|
| M03 point, 3840/48 | **3.079%** | 35 | 50 | +2.82% |
| M03 point, 960/24 | 3.074% | 34 | 50 | +2.84% |
| M03 Richardson | 3.081% | 36 | 50 | — |
| M03 folded (FWHM / σ) | 3.079% / 3.079% | 35 / 35 | 50 | +2.82% |
| ENDF/B-VII.1 point (folded identical) | **1.255%** | 49 | 16 | −1.36% |
| Zero-range control | 10.181% | 0 | 0 | −10.54% |

These repeat the debate and audit point scores. M03 Daub 1.665% → 1.661%, the 0.004-point gap
being within the mesh band. M03 Clement 3.078%, ENDF 1.730% / 1.255%, the 45/43 and 35/49 counts,
zero-range 9.41% and the shifted 2.02% / 1.47% all reproduce.

## Verdict, against the plan's gates

1. **Mesh < 0.2% across both rosters:** pass (0.122% planned comparison; 0.179% against the
   continuum estimate).
2. **Resolution folding:** done. Effect ≤ 0.022% and no score changes. Point scores are kept above.
3. **Physics screen on Daub** (≤ 3% median, ≥ 33/49 within two errors, better than zero-range):
   pass, with 1.66%, 45/49 and 9.41% for the control.
4. **Practical comparison with ENDF:** fail. M03 beats ENDF on Daub by 0.07 percentage points of
   median error. That edge rests on a 1.8% average overshoot and reverses under a −0.35% data
   shift. On Clement, M03 is 3.08% against ENDF's 1.26%, and 35 rows against 49 fall within two
   statistical errors. "Not a replacement for ENDF unless both experiments say otherwise": they do
   not.

Archive the finite-range M03 result as a working, cheap calculator for n–p σ_tot at 0.15–0.65 MeV
at roughly 2–3% accuracy, systematically high. ENDF/B-VII.1 remains the reference. No retuning:
neither experiment is unseen, and the debate, the audit and this replay have all inspected the Daub rows.

## Open

- P waves and relativistic kinematics are not included in the replay. P waves were estimated
  at < 10⁻⁴ b in the audit, not here. The effect of non-relativistic k was not quantified.
- The observed convergence order of 1.67 is unexplained.
- The calibration values move by +2.1 keV and +0.07 fm in the continuum limit. If M03's A = 2
  numbers are cited elsewhere as "reproduced", the grid should be cited with them.
- A genuinely unseen test would need a roster neither the debate nor ENDF's evaluators inspected,
  or a different observable (for example n–p analysing power or differential σ). Neither is
  funded by this archive.

## Runs

| Run | Host | Wall | CPU | Peak RSS | Note |
|---|---|---:|---:|---:|---|
| 1 | gold (local, without gold-slot) | 416 s | 416 s | 1.87 GiB | first version; eigenvectors computed needlessly in the E_d solve |
| 2 | tosh | — | 916 s | — | completed, but ssh dropped before the fetch; output discarded |
| 3 | cake | 421 s | 406 s | 2.45 GiB | run 1 plus Richardson (p = 2); `--fetch` did not land (cause not diagnosed; its output was cut by `head`) |
| 4 | cake | 362 s | 369 s | 2.45 GiB | observed-order Richardson, spline folding; same eigenvector waste; fetch did not land |
| **5 (archived)** | **cake** | **2.2 s** | **4.0 s** | **151 MiB** | `eig_banded(..., eigvals_only=True)`; E_d identical to all printed digits |

Total ≈ 2,110 CPU-seconds (35 CPU-minutes), **over the 30 CPU-minute cap**. The overrun came from
computing an unneeded eigenvector at 15,360 unknowns and from repeating runs after lost fetches.
The archived calculation itself costs 4 CPU-seconds. Run 1 also ran on gold for about 7 minutes,
outside `tools/gold-slot`.

Reproduce: `uv run --no-project --with numpy --with scipy python3 nuclear/theory/machines/np_sigma.py`
(or `tools/ilk-remote cake -- ilk-python nuclear/theory/machines/np_sigma.py`).
