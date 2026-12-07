# Result: ³H/³He elastic charge form factor — STOP

**Verdict under the [preregistered rule](trinucleon-ff-prereg.md): STOP for both isotopes.** Each
isotope fails C1 (all-row median error below 15% and below the Gaussian and dipole controls) and
C3 (high-q median ≤ 25%). Each passes C2 (mean |ΔF| < 0.05). The screen is not passed, so **⁴He
transfer is not earned** and practical promotion does not apply. The model also loses to the
Argonne comparator on both isotopes.

The prereg was committed in `a739ac9`, after code and inputs in `f8b73e0` and before this run. The
frozen code (`trinucleon_ff.py` sha256 `14eeb34e…`) is unchanged, and the run recorded the same
hash. Upstream pin is `d2bda8d`: M03 V3.3 wavefunctions (pre-LOCV, E = −8.117 / −7.346 MeV) and
M01 free Sachs factors. The operator and the free-nucleon factor inside the nucleus are **our
extensions** (prereg §2).

**Run.** On cake (M4, macOS), `trinucleon_ff.py --phase score` took **23.3 s wall** with
**174 MB peak RSS**; the M03 replay was 21.9 s of that under concurrent load from other lanes. The
scorer is stdlib-plus-M01 and takes about 1 s. Outputs are in
[`score-model.json`](trinucleon-ff-work/score-model.json) and
[`score.json`](trinucleon-ff-work/score.json). The derived card file is
[`trinucleon-ff.json`](../../cards/data/derived/trinucleon-ff.json) (cards `nuc-1-2`, `nuc-2-1`).

## Scores (|F| vs [Collard et al. Table II](../../cards/data/reference/collard1964-table2.csv), ten rows, 1 ≤ q² ≤ 6 fm⁻²)

| Predictor | ³H median \|rel\| | ³H mean \|ΔF\| | ³H high-q median | ³He median \|rel\| | ³He mean \|ΔF\| | ³He high-q median |
|---|---:|---:|---:|---:|---:|---:|
| **Model (primary)** | **23.9%** ✗ | **0.048** ✓ | **28.5%** ✗ | **25.6%** ✗ | **0.043** ✓ | **34.2%** ✗ |
| Gaussian, same slope radius | 38.1% | 0.075 | 48.1% | 45.1% | 0.072 | 58.9% |
| Dipole, same slope radius | **9.8%** | 0.031 | 35.4% | **18.4%** | 0.031 | 47.3% |
| Argonne AV18+UX × Kelly | 2.87% | 0.008 | 5.7% | 4.51% | 0.008 | 11.8% |

C1 fails twice over: the model's median is above 15%, and the dipole control with the model's own
slope radius beats it on both isotopes. The model beats only the Gaussian control. The slope radii
are 1.877 fm (³H) and 2.058 fm (³He).

### Per row (model F, relative error = (F_exp − |F|)/F_exp, pull = (|F| − F_exp)/σ)

| q² | ³H exp | model | rel | pull | Argonne pull | ³He exp | model | rel | pull | Argonne pull |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.0 | 0.622(7) | 0.5727 | 7.9% | −7.0 | −1.0 | 0.567(4) | 0.5159 | 9.0% | −12.8 | −1.7 |
| 1.5 | 0.503(7) | 0.4403 | 12.5% | −9.0 | −1.6 | 0.431(4) | 0.3793 | 12.0% | −12.9 | +0.4 |
| 2.0 | 0.387(7) | 0.3407 | 12.0% | −6.6 | +1.5 | 0.329(4) | 0.2815 | 14.4% | −11.9 | +2.4 |
| 2.5 | 0.312(6) | 0.2648 | 15.1% | −7.9 | +1.9 | 0.258(3) | 0.2102 | 18.5% | −15.9 | +3.4 |
| 3.0 | 0.267(5) | 0.2063 | 22.7% | −12.1 | −0.4 | 0.209(2) | 0.1576 | 24.6% | −25.7 | +2.6 |
| 3.5 | 0.215(4) | 0.1610 | 25.1% | −13.5 | +0.8 | 0.1614(17) | 0.1184 | 26.7% | −25.3 | +6.4 |
| 4.0 | 0.175(4) | 0.1257 | 28.2% | −12.3 | +1.4 | 0.1326(15) | 0.0889 | 32.9% | −29.1 | +4.5 |
| 4.5 | 0.137(3) | 0.0980 | 28.5% | −13.0 | +4.3 | 0.1013(10) | 0.0667 | 34.2% | −34.6 | +11.9 |
| 5.0 | 0.118(4) | 0.0762 | 35.5% | −10.5 | +1.7 | 0.0813(12) | 0.0498 | 38.7% | −26.2 | +9.2 |
| 6.0 | 0.0758(41) | 0.0454 | 40.1% | −7.4 | +2.7 | 0.0548(15) | 0.0273 | 50.3% | −18.4 | +4.7 |

The model is below the data at every row, and the gap grows with q, from 8–9% to 40–50%. The
charge distribution it implies is too extended and too smooth at short range. No pull is below 6.

## Diagnostics (labelled; they cannot rescue the primary miss)

| Diagnostic | ³H median / high-q | ³He median / high-q |
|---|---:|---:|
| M03 proton contraction (q√(1−λ) on the proton point factor; λ = 0.0675 / 0.0590) | 17.6% / 21.1% | 19.0% / 26.2% |
| Contraction extended to neutrons | 16.7% / 19.8% | 18.8% / 25.6% |
| Model point factors × Kelly (nucleon prescription swapped) | 23.9% / 27.3% | 23.9% / 30.2% |
| Argonne densities × M01 free factors | 2.33% / 2.58% | 1.82% / 3.66% |

The density × prescription cross points to the cause. Swapping the nucleon factors barely moves
the model, and the Argonne densities do as well or better with M01's free factors as with Kelly.
**The miss comes from the M03 wavefunctions, not from the nucleon form factors.** M03's own
contraction, even if it were allowed, would still fail C1 on the median, since 17.6% and 19.0%
are both above 15%. The model's point-proton distributions are too wide. Their uncontracted
⟨r²⟩^½ is 1.757 fm for ³H and 1.904 fm for ³He. The AV18+UX file headers give point-proton rms
radii of 1.6131 fm and 1.7719 fm. At q² = 4 the model's point-proton factor for ³H (0.1751) is
already as small as the full measured charge factor (0.175) before the nucleon factor
(G_Ep = 0.61) is applied.

## What this does and does not show

- It **fails** the preregistered untuned-shape screen for the M03 (V3.3, pre-LOCV, `d2bda8d`)
  correlated-Gaussian ground states with the NG laboratory-coordinate operator. Passing C2 alone
  is not a qualified result: the rule requires all three criteria.
- It does **not** test V3.4 or the LOCV-healed A = 3 blocks (−8.287 / −7.419 MeV, per Binyamin on
  [#103](https://github.com/lilalittle/asymmetric-tensor/issues/103)). Those wavefunctions are not
  exported at this pin. A rerun on them would be a new, separately preregistered test of a
  different operator, not a rescore of this one.
- **No operator change follows from this result**, under the prereg and FINAL.md's "do not change
  the operator and rescore". Per the synthesis, the ⁴He transfer (M03 L962–1039) is not earned.
