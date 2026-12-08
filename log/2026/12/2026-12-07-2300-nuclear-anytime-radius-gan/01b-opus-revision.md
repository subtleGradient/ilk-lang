<!-- claude-agent/opus#high · revise · ses_dac29eed5ffec8eEUlcRa2OLp8 · 124 s -->

**Ledger**

| # | Objection | Response |
|---|---|---|
| B1 | The 908-row census is not authorized training data | **Conceded and fixed.** The only label source is the curated [nuclear/anytime/dev.csv](nuclear/anytime/dev.csv), and only rows with fold ≥ 0. [BENCHMARK.md](nuclear/anytime/BENCHMARK.md) requires this. `benchmark.read_rows()` at nuclear/anytime/benchmark.py:23 parses `r_fm` only for the requested side. We do not rerun the curator [data.py](nuclear/anytime/data.py), and nothing reads the census, lockbox, holdout or manifest. Fold −1 stays closed tonight, and `final` is not run. I did not open dev.csv. A line count gives 648 lines including the header, and [cake_radius.md](nuclear/anytime/cake_radius.md) states 546 nonnegative-fold rows. So roughly 101 reserved rows; that figure is inferred, not checked. |
| B2 | Beating the zero-fit sphere is not enough | **Conceded. The fix already exists in the repo.** Every entrant must beat both `baseline` and `neighbor` from [models.py](nuclear/anytime/models.py), plus the two-coefficient `trend`. Shell/parity features get credit only if `shell` beats `trend`. The `compact` scale is already refit inside each outer training block (models.py:32–39). The demo heatmaps now separate the predicted correction from the observed out-of-fold error, and cells with no label are blank. |
| B3 | EDGE is used both to select and as evidence | **Conceded.** Promotion uses the five common chain-blocked folds and the existing `beats()` rule. The headline score becomes a **nested** score: the whole selection procedure runs inside each outer training block. EDGE is dropped as a gate. Chain-blocked folds already hold out whole elements, so they are harder than EDGE. Distance-to-support strata take EDGE's place as descriptive evidence. |
| B4 | The speed claim is not measured, and the GPU rule cannot be falsified | **Conceded.** The speed claim now means the cold time to the first published chart and the cumulative time to each stage, plus an interrupt test. For hardware, each GPU runner is compared with its own NumPy port on the same host and the same synthetic inputs. models.py already contains bit-for-bit-intended ports `cake*`, `tosh` and `gold`. Repeat counts are now capped by a time budget. |
| B5 | The stopping rules are wrong | **Conceded.** I drop the permutation alarm, the uncertainty-floor stop, the "30% or bug" rule, and R3's accuracy gate. Leakage is now tested by label-invariance and canary tests. Uncertainty gets its own track. A failure stops one branch, not the whole race. |
| Minor | Edge cases | **Fixed.** The `features()` shell term at models.py:17 is p·q/(1+p+q), which is already 0 when both distances are 0, so it is finite. Unsupported cells fall back to the stage's trend; `_smooth` already shrinks them to 0. Cross-machine agreement uses a tolerance, not bytes. The display grid is Z = 1..118, N = 0..184. That grid is for display and makes no claim that the isotope exists. |

**Disclosure.** While checking the attack I read the committed [cake_radius.md](nuclear/anytime/cake_radius.md). It contains aggregate inner-fold RMSE figures for the four diffusion passes and for interpolation. These are not labels, but they mean the "pass 64" choice was made after looking at those folds. My plan uses no such figure as a threshold. It treats every handwritten constant (cake passes, 0.93/0.94, the kernel widths 4/8 and 2/4) as possibly tuned on development data. Only the nested score below adjusts for choosing *among* the entrants; it does not adjust for constants a person tuned. [benchmark.py](nuclear/anytime/benchmark.py), [models.py](nuclear/anytime/models.py) and [demo.py](nuclear/anytime/demo.py) are **untracked** work in progress. I build on them but do not claim them.

---

# Revised plan: an anytime charge-radius race on infrastructure that already exists

## Decision

Don't build a new race. The repo already has most of what is needed:

- the immediate model (`radius.baseline`);
- a staged, atomic publisher (`radius.py --output`);
- 12 frozen entrants with a common blocked race (`benchmark.py validate`, using BENCHMARK.md's promotion rule);
- a progressive estimator that is a real anytime checkpoint sequence: the `cake1/4/16/64` heat-diffusion passes, i.e. harmonic inpainting, which is the repo's denoising/diffusion entry;
- three GPU runners, each with a NumPy port.

Tonight's work is four small additions:

1. one new entrant at most;
2. a nested-selection score;
3. honest staged timing;
4. a matched CPU-vs-GPU timing for each host.

What we can guarantee is a fast first chart and an honest comparison. An accuracy gain is not guaranteed.

## Data boundary (enforced, not promised)

- **Input.** The race process reads only `dev.csv`, with its SHA-256 recorded in the receipt, and only fold ≥ 0 labels. `benchmark.py` already records `inner_rows_sha256`, `cv_rows` and `cv_elements`.
- **Keys-only preflight.** Before scoring, read only the `Z,N,fold` columns and print rows and chains per fold. If there are fewer than 2 nonnegative blocks (`chain_fold` should give 5), abort.
- **Canary tests**, run in tests and not on real labels:
  - (a) A temporary dev file whose fold −1 rows have `r_fm=CANARY`. The race must run and produce outputs identical to a run with those rows removed. This extends the existing check at test_radius.py:33.
  - (b) An `open()` audit, made by monkeypatching `builtins.open` in the test. The race may touch only dev.csv, models.py and radius.py.
- **Label invariance.** Perturb only the labels of validation block k. Every artifact fitted for outer fold k must stay byte-identical; only that block's score changes. If this fails, the whole race is void.

## Entrants (frozen and hashed before scoring)

The entrant set is the existing `models.NAMES` plus at most one new entrant:

- **Floor:** `baseline` (immediate). **Comparators:** `neighbor` and `trend`.
- **Feature test:** `shell` versus `trend`. This answers whether shell/parity features buy anything over a two-coefficient bulk fit.
- **Local residual:** `compact` (scale chosen inside each training block) and `shell_kernel`.
- **Diffusion/denoising:** `cake1`, `cake4`, `cake16`, `cake64`.
- **Kernel and ensemble entrants:** `tosh` (Gaussian kernel) and `gold` (a 12-member ensemble of local linear fits).
- **New, optional:** `shell_krr`, kernel ridge regression on `shell` residuals with a Gaussian kernel in (Z/4, N/8). The length scale (from {1, 2, 4} grid units) and λ (from 10⁻⁴…10⁰) are chosen by inner leave-block-out over the **training blocks only**, using one eigendecomposition per length scale. If it is not written and unit-tested by T+45 min, it is dropped and not added later.
- **Amortization** is the frozen grid table: 118 × 185 = 21,830 cells, so serving is a lookup. No learned amortizer.
- **Score-network diffusion is excluded** from tonight. It has no entrant, no budget and no claim.

## Out-of-sample protocol

1. **Outer evaluation.** The existing five chain-blocked nonnegative folds. Each entrant is fit on four blocks and predicts the fifth, on the same coordinates for every entrant. A missing, nonfinite or nonpositive prediction is a failure (`checked()` at benchmark.py:52). Report pooled RMSE and MAE, per-block RMSE, and the block count.
2. **Nested selection score (the headline).** For each outer block k:
   - run the full selection rule (`beats()` against `baseline` and `neighbor`, then minimum RMSE) over the remaining four blocks, using inner leave-one-block-out;
   - refit the chosen entrant on those four blocks;
   - predict block k.

   The pooled error of this procedure is the honest out-of-sample number. The winner's own outer score is printed beside it and labelled *"selected on these blocks; optimistic"*. Cost: 5 × 4 × 13 fits. All fits are milliseconds except gold's ensemble, so this should take a few seconds (predicted, not measured).
3. **Descriptive strata.** Out-of-fold error binned by scaled distance to the nearest training coordinate, √((ΔZ/4)² + (ΔN/8)²), in the bins {≤1, 1–2, 2–4, >4}, together with A < 16. Bins with fewer than 10 points are shown as counts only. These are evidence about how far each model extrapolates, not gates.
4. **Chain-block bootstrap.** 2,000 resamples of whole chains with a fixed seed, giving intervals on ΔRMSE against `neighbor`. Descriptive only, since there are about five blocks.

## Promotion and stopping rule

**Promotion** is BENCHMARK.md's rule verbatim, as implemented in `beats()`. An entrant is promoted if, against both `baseline` and `neighbor`:

- pooled RMSE is strictly lower;
- MAE is not worse;
- RMSE is lower on a strict majority of blocks (at least 3 of 5).

If no entrant passes, serve `neighbor` if it beats `baseline` by the same rule, and otherwise serve `baseline`. The demo states plainly: *"extra compute bought no demonstrated improvement."*

**Branch stops** (the race continues for the other entrants):

- an entrant fails `checked()` on the 21,830-cell grid;
- an entrant exceeds its fit budget: 10 s per fold on tosh CPU, and 60 s for `shell_krr`'s inner sweep;
- `shell_krr` is not ready by T+45 min.

**Race stops** (no promotion is published):

- the canary, `open()` audit or label-invariance test fails;
- the preflight finds fewer than 2 blocks;
- the wall clock exceeds 30 min on tosh for scoring plus timing;
- anything at all would require reading fold −1.

**Falsifiable predictions, written before the run:**

- **P1.** `neighbor` beats `baseline` under the rule.
- **P2.** At least one entrant beats both. If none does, P2 is false and the demo says so.
- **P3.** The nested selection RMSE is greater than or equal to the winner's own outer RMSE. If it is lower, report it as luck, not as a gain.
- **P4.** `shell` beats `trend` on at most a bare majority of blocks.

A false P1, P2 or P4 is a finding, not a bug.

**Uncertainty is a separate track and optional.** It compares two interval methods on outer blocks:

- a split-conformal interval: the training-block 68th percentile of |inner out-of-fold residual|;
- the `gold` ensemble spread, rescaled on training blocks.

Report coverage and mean width for each. The narrower one is preferred only if its coverage is at least 0.60. Uncertainty never affects accuracy promotion.

## Anytime speed claim (what is actually timed)

These are measured on tosh and cake with `tools/ilk-remote --lane radius-anytime --no-merge HOST -- ilk-python nuclear/anytime/...`, and on gold only through `tools/gold-slot`.

- **T_first.** Cold process start until the first complete baseline chart has been fsynced via `--output` (21,830 rows). This means adding a stage timestamp to `_publish` at nuclear/anytime/radius.py:124.
- **T_stage.** Cumulative time to each later stage: refined (compact), then the frozen winner's grid.
- **Fit time and full-grid inference time, separately.** Fields `fit_ms` and `chart_inference_ms` already exist.
- **Warm latency** for a single query and for a 21,830-cell batch, read from the table.
- **Repeats** = min(21, ⌊30 s ÷ single-run time⌋), at least 1. The count n is reported.
- **Interrupt test.** Start `radius.py --chart --output X --dev dev.csv` and kill it right after the baseline stage appears. X must parse as 21,830 rows, all marked `stage=baseline`, all finite and positive.

**Prediction:** T_first is dominated by Python and NumPy import (on the order of 10² ms; unmeasured), and refinement adds well under 1 s. **Falsifier:** if T_first exceeds 1 s on cake or tosh, the "immediate" claim fails for that host and is reported.

## CPU vs GPU economics (same estimator, same inputs)

One synthetic fixture is shared by all hosts: the invented surface from `cake_radius.dataset("synthetic")`, queried on the full 21,830-cell grid. On each host the GPU runner is compared with **its own** NumPy port from models.py:

| Host | GPU runner | CPU reference |
|---|---|---|
| cake | `cake_radius.predict` (Metal) | `models` `cake64` |
| tosh | `tosh_radius.kernel` (CUDA) | `models` `tosh` |
| gold | `gold_batch.predict` (GLES, run under `GOLD_SLOT_GPU=1 tools/gold-slot`) | `models` `gold` |

For each pair, record:

- the synchronized device kernel time;
- end-to-end time, including launch, transfers and readback;
- one-time compilation, reported separately;
- max |Δprediction| against the CPU port.

Cross-host CPU comparisons use the same NumPy entrant code. Accuracy comparisons between *estimators* stay in the statistical race and are never mixed into the hardware table.

**Prediction:** on all three hosts, the CPU port is at least as fast end to end, compilation excluded. The workload is about 21,830 × ~550 ≈ 1.2 × 10⁷ kernel evaluations or a 64-step stencil on a ~183 × 249 grid, which is too small to repay launch and readback.

**Falsifier:** on some host the GPU's end-to-end time beats the CPU's median with max |Δ| ≤ 10⁻⁴ fm. That bound fits float32 at radii of about 5 fm.

If gold's GPU slot is unavailable, gold is reported as unmeasured. I have not measured any host tonight.

## Demo (replayed on gold from committed tables, with no compute)

1. Cumulative-time ladder: T_first, then T_stage for each stage, then the warm lookup.
2. Accuracy panel: pooled out-of-fold RMSE and MAE for all 12–13 entrants, plus blocks won against `neighbor`, the nested selection score, and the promote/reject table. Losers are shown.
3. Cake anytime curve: passes 1/4/16/64, plotted as out-of-fold RMSE against cumulative device time.
4. Paired maps: the predicted correction (winner minus baseline) over the grid, and the observed out-of-fold error, shown only at nonnegative-fold coordinates and blank elsewhere. The existing coverage map is kept with its caption: "A colored cell does not establish that the nucleus exists."
5. The hardware table from the section above.

## Sequence

1. **(30 min, no real labels touched.)** Write tests for the canary, the `open()` audit, label invariance, the interrupt test, and stage timestamps; then, optionally, `shell_krr` with its nested tuning. Gate: `python3 -m unittest nuclear.anytime.test_radius` passes. Commit the code and record the hash of the entrant list.
2. **tosh:** keys-only preflight, then one `benchmark.py validate --radius-only --empirical-not-amt` run, extended with the nested score and strata. Then the timing script.
3. **cake:** the same command, used for M4 timing and cross-machine agreement. Predictions must agree to |Δ| ≤ 10⁻⁹ fm in float64 paths and ≤ 10⁻⁴ fm in float32 paths, or the BLAS difference is explained. Then the matched Metal timing.
4. **gold:** the matched GPU smoke run inside the slot, then the demo replay.

Fold −1 is not opened at any point. Whether to spend the single final assessment is the user's decision, after the demo.

VERDICT: REVISED
