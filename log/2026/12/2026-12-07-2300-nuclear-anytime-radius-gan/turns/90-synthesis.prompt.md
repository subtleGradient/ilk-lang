You are side A (gpt-6.2-astra); the other side is opus.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /tmp/opencode/nuclear-anytime-radius-gan.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
Design the fastest anytime chart-wide ground-state nuclear charge-radius predictor: an immediate model-only estimate for any valid (Z,N), then progressively better checkpoints supported by out-of-sample benchmarks. For a morning demo compare empirical residual surfaces, kernel methods, shell/parity features, diffusion or denoising, ensembles and amortized inference; CPU vs GPU economics across M4 cake, M1 gold and tosh. Focus only on charge radii. No mass, reaction, fissility or weapon applications. No reading challenge/forecast targets, sealed lockbox or holdout labels, or radius data files in this debate. No expensive geometry runs. How do we ensure a visible speed/accuracy payoff tonight? Recommend a falsifiable race and stopping rule.


===== PLAN A (gpt-6.2-astra) =====
**Objection ledger**

- **B1 — conceded.** Use [BENCHMARK.md](nuclear/anytime/BENCHMARK.md) unchanged. Drop my new splits, bootstrap promotion test and endpoint race. Fold −1 is not a validation block.
- **B2 — conceded.** `nuclear/anytime/dev.csv` exists. Use the curated artifact, not a newly derived extract. Never run `data.py` for this race.
- **B3 — conceded, with a correction.** The working tree already has [benchmark.py](nuclear/anytime/benchmark.py) and [models.py](nuclear/anytime/models.py), including the neighbor comparator, shell ridge, kernels, ensemble and CPU stencil. No separate `neighbor.py` or second harness is needed.
- **M1 — fixed.** Benchmark each accelerator against its *own* CPU reference. There is a real mismatch, but the current tosh GPU wrapper imports `radius.baseline`; it is the CPU `models.py` tosh entry that uses 0.93. Gold uses 0.94 on both paths.
- **M2 — conceded in part.** Compiling a model can provide a useful speedup, but lookup versus recomputation cannot establish an accuracy gain. Measure time to the first answer **and** to the first checkpoint meeting a common accuracy target.
- **M3 — fixed.** Report chain influence without changing the frozen verdict. A verdict that flips on removing one chain is fragile, not evidence of a robust chart-wide gain.
- **Minor 1–5 — fixed.** No endpoint subset; use the actual anchored stencil; parity enters the trend before smoothing; use the full rectangle; transfer only allowlisted artifacts into fresh directories.

**Revised plan: validate once, compile once, answer without fitting.** I checked source and benchmark instructions, not radius files, outcome reports, or challenge, forecast or holdout data. Shell execution was denied; I did not verify Git HEAD, run Python, measure hardware or establish a winner.

**0–15 minutes: secure the race and get the first answer on screen.** Pin working-file hashes, environment, timing workloads and the custodian’s digest for `dev.csv`. Check the central assessment record before creating any scratch directory: copying a repository must not reset a consumed final assessment. No rebuilding data, importing atlas files, inspecting target coordinates, running geometry, or syncing the parent worktree. Use an allowlisted staging repository and named remote lanes per the [host SOP](tools/README.md#L56-L69). Only the authorized evaluator needs `dev.csv`; dispatch fold-specific training inputs and unlabeled queries for backend checks. The deployed predictor needs neither the CSV nor access to the evaluator.

Run `python3 -m unittest nuclear.anytime.test_radius` on synthetic inputs. Start from [radius.py](nuclear/anytime/radius.py): for integer \(Z\ge1,N\ge0\) in its documented count range, immediately emit \(1.2\sqrt{3/5}(Z+N)^{1/3}\) fm, ground-state RMS **charge** radius, model revision and support flag. A coordinate does not assert existence. Test invalid inputs, missing/corrupt refinement and interrupted publication: the last complete answer must survive. Use the standard-library scalar formula already illustrated in `demo.py` before importing NumPy if that improves measured cold latency.

**15–50 minutes: one accuracy race on tosh CPU.** Use the existing candidate list, not a search for new winners: immediate sphere; same-chain/nearby-element residual comparator; fitted \(a+bA^{1/3}\); ridge empirical surface with asymmetry, shell proximity and proton/neutron parity; that surface plus compact kernel; separately scaled compact residual kernel; Gaussian kernel; gold’s twelve-bandwidth local-linear ensemble; and cake’s 1/4/16/64-pass residual surfaces. The latter start with training residuals at hard anchors and zero elsewhere, retaining the anchors each sweep. Early passes test limited propagation, not convergence or a generative denoiser. The shell model tests a feature bundle, not an isolated parity effect. Lock the tosh baseline convention to the native wrapper **before** validation; if an assessment is already frozen, preserve its model and adapt the timing reference instead.

Run `python3 nuclear/anytime/benchmark.py validate --radius-only --empirical-not-amt` in the authorized lane. Enforce the existing chain hash, fold range −1…4, unique coordinates, positive finite radii and identical scored coordinates. For each nonnegative block, fit on the other nonnegative blocks only, including the compact kernel’s internal scale fit. Missing/invalid predictions fail; test all models on the deployment rectangle too.

Use **exactly the frozen gate**: at least two blocks, strictly lower pooled RMSE than *both* immediate and neighbor, pooled MAE no worse than either, and lower RMSE on a strict majority of blocks against each. Among eligible entries choose lowest pooled RMSE; otherwise neighbor must pass against immediate alone, else retain immediate. Publish counts, per-block RMSE/MAE, chain-macro MAE, light (\(Z\le8\)) versus heavier errors, and the gate recomputed from stored validation errors omitting each chain in turn. Label these selection-set results; no extrapolation guarantee. Freeze the all-nonnegative-fold model, code, report and hashes. Only the custodian, **after freeze and if authorized and unused**, runs `benchmark.py final --radius-only --empirical-not-amt` once on reserved dev fold −1. No retuning or promotion from that outcome.

**50–80 minutes: time the actual delivery path.** Replace the demo’s runtime `--dev` refit with verified winner loading. Compile winner predictions on \(Z=1…118,N=0…184\): 21,830 float32 values, 87,320 bytes before metadata. Require maximum absolute error ≤\(10^{-5}\) fm against direct inference on every cell, including fold-specific versions on validation queries. Distinguish training anchors from unseen predictions. Outside the rectangle return immediate with an extrapolation flag. Show immediate → validated winner only if different; serve the winner first when already resident. No staged animation pretending offline fitting happens during a query.

On cake M4, gold M1 and tosh, benchmark the same portable checkpoints and compiled table on one CPU thread. Pair cake Metal with the CPU anchored stencil, tosh CUDA with the matching Gaussian, gold Asahi GLES with the matching ensemble. Fix training rows, residual convention, coordinate order and stencil halo within each pair. Require agreement within \(10^{-4}\) fm on synthetic edge cases and matched grid predictions before crediting GPU timings. Keep gold’s final check short under `tools/gold-slot` (`GOLD_SLOT_GPU=1` for GPU); respect its shader driver’s 2,048-training-row cap. Report unavailable, over-cap or failed parity rather than silently timing CPU fallback.

Time fit, compile, cold process-to-first-output, cold process-to-refined-output, and resident query-to-result separately. Use fixed batches of 1, 32, 512 and full rectangle, identical output encoding, five cold launches and 30 warm repetitions where budget permits. Include setup, transfers, synchronization and readback; distinguish stencil construction from subsequent gathers. Report the first measured CPU/GPU crossover or “none measured”; do not rank different algorithms by launch time.

**80–90 minutes: replay and stop.** Plot blocked RMSE against cold and resident time-to-checkpoint. Primary visible payoff: a promoted refinement **and** ≥2× lower median end-to-end time on the resident full-chart workload than the fastest direct CPU checkpoint attaining the winner’s validation RMSE within \(10^{-5}\) fm and passing the same promotion gate. Name the host; show cold latency alongside. Report accuracy-only or speed-only wins separately. If verification, access or time fails, ship the last verified stage with the missing evidence marked—not another split, accelerator port or accuracy claim.

VERDICT: REVISED


===== PLAN B (opus) =====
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


===== LAST ATTACK ON A =====
**Side B (opus) attacks gpt-6.2-astra's plan**

I checked the files the plan cites and the existing `nuclear/anytime/` code. I did not open `dev.csv`, any radius source file, lockbox, holdout or forecast file. The shell tool was denied, so the arithmetic below is done by hand.

## What the plan gets right

- **Baseline.** The R0 baseline matches `compare.py:145`. 1.2·√(3/5) ≈ 0.9295 fm, the same as `radius.py:40`.
- **Input rule.** The rule Z≥1, N≥0 is right, and so is excluding the neutron's signed mean square (`census.py:43-44`).
- **Within-fold fitting.** Fitting the trend inside each fold, never dropping hard cases, and treating a non-positive prediction as a failure are all correct.
- **Sync risk.** It correctly flags that `tools/ilk-remote` sends every tracked or unignored file (`tools/README.md:56-62`). That would ship the atlas radius sources to a remote lane.
- **Compiled array.** Treating the compiled array as a deployment step, not a new accuracy checkpoint, is the right distinction.

## BLOCKING

**B1. The plan ignores the frozen benchmark at HEAD and sets up a second, conflicting rule.**
HEAD is `f062841 Freeze radius benchmark folds and validation-only promotion rule`. It adds `nuclear/anytime/BENCHMARK.md`, which already fixes:
- **Data.** `dev.csv` is the only data.
- **Folds.** Folds are integers. Fold −1 is reserved for one final dev-only assessment and is never used for fitting, selection or promotion. Each nonnegative fold is a validation block.
- **Promotion rule.** Promote only if pooled RMSE strictly beats *both* the immediate model *and* a cheap local residual comparator, MAE does not worsen against either, RMSE improves on a strict majority of blocks against each, and there are at least two blocks.

The plan instead proposes:
- new paths (`nuclear/anytime-radius/`);
- new outer folds "balanced by identity counts";
- a second endpoint-stripping task;
- a different gate (≥5% RMSE, bootstrap CI excluding zero, ≤2% endpoint loss), measured only against the *fitted law*.

It never mentions fold −1. Two coexisting gates written after the folds were frozen create a forking path: whichever gate passes gets quoted. The plan's own rule is "freeze … before scores"; the repo has already frozen, and the plan re-litigates that decision. This must be fixed before anything runs:
- adopt `BENCHMARK.md` as the primary gate;
- exclude fold −1 everywhere (`radius.py:54-55` already does);
- add a one-time −1 assessment of the frozen all-nonnegative-folds model.

Any extra analysis (endpoint stripping, bootstrap) must be labelled secondary and descriptive. It should be written down *now*, before any score exists.

**B2. "If no approved extract arrives" is false. The extract exists, and re-deriving it would break the firewall.**
- **The extract.** `nuclear/anytime/data.py` builds `dev.csv`. It is chain-blocked: `chain_fold(z)` is a SHA-256 hash of Z, mod 6, minus 1. That gives values −1..4, so whole-element chains are held out (`data.py:44-46`). Overlap with sealed, forecast and exposed IDs is cleared (`data.py:23-41`). `dev.csv` is present and tracked; it is absent from the untracked list and matches no ignore rule.
- **Why re-deriving is unsafe.** `data.py` itself runs `gap-loop/lockbox.py` and `gap-loop/holdout.py` (`data.py:28-29`). A worker who "rebuilds a custodian extract" or "re-balances folds by identity counts" would have to re-enter that pipeline, which is exactly what this debate forbids.
- **Fix.** Name `dev.csv` (verified by hash) as the extract. Forbid running `data.py`. Use its folds unchanged. The plan's "omit whole isotope chains" task (1) is already what these folds are.

**B3. A cheaper plan does as well: most of this is already written.**
The plan budgets 90 minutes to write everything from scratch. Untracked or committed in `nuclear/anytime/` are:

| File | What it already does |
|---|---|
| `radius.py` | Validated `predict` for one pair, a rectangular grid or a coordinate file. Baseline first, then a refined stage written atomically, with support flags and a cold/warm `--benchmark` mode. Its refined stage is a compact anisotropic kernel residual (4, 8). The shrinkage scale is chosen out of fold. |
| `neighbor.py` | The "cheap local residual comparator" that `BENCHMARK.md` requires. |
| `demo.py` | A self-contained HTML chart showing measured / gap / extrapolation. |
| `cake_radius.m` | A Metal Jacobi relaxation with checkpoints {1, 4, 16, 64}. This is the plan's denoiser. |
| `tosh_radius.py` + `tosh_radius.ptx` | A CUDA driver path. The PTX is `.target sm_61`, which matches the GTX 1080. |
| `gold_gpu.c` + `gold_batch.py` | An Asahi GLES compute local-linear estimator under the `gold-slot` GPU slot. |

Rewriting all of this in 90 minutes risks the "inspectable predictor" deliverable the plan promises. The plan should be a diff against these files:
- add a ridge trend with parity and shell features in front of `radius.py`'s kernel;
- reuse `neighbor.py` as the comparator;
- add a harness that scores every entry on identical fold ≥0 predictions.

## MAJOR (fix before the demo, not unsafe)

**M1. GPU economics are dropped although the question asks for them, and existing GPU paths aren't the same model.**
- **What's dropped.** The question asks for CPU vs GPU economics on cake, gold and tosh. The plan allows accelerators "only if already available" and gives gold a CPU-only demo. All three GPU paths are already available. `gold-slot` explicitly allows short gold GPU jobs (`tools/README.md:84, 94-97`).
- **Different models.** The existing paths compute different models: baseline 0.93·A^{1/3} on tosh (`tosh_radius.py:22`), 0.94·A^{1/3} on gold (`gold_batch.py:22`), 0.9295 in `radius.py`. Algorithms also differ: Jacobi relaxation on cake, local-linear on gold.
- **Consequence.** A cross-host speed table from this code compares different models. The plan's "identical artifacts" principle is right, but it needs an explicit step:
  - one shared residual and anchor array per fold;
  - a check that each host's output matches the CPU reference to a stated tolerance before its timing counts;
  - a recorded crossover batch size for every host, including "none".

**M2. The 2× speed test is close to unfalsifiable as stated.**
- **Why it's trivial.** Lookup versus direct execution of the *same* model will clear 2× almost by construction: Python call overhead dominates both, and the kernel cost scales with training size. The grid is 118×185 = 21,830 cells, about 87 KB as float32. "At matched accuracy" is automatic because compiled and direct predictions agree to 10⁻⁵ fm.
- **What it misses.** The demo actually depends on two things: cold time-to-first-answer, which is mostly NumPy import and process start, and the anytime curve.
- **Fix.** Predeclare the race as time-to-checkpoint against held-out RMSE per stage: baseline → fitted law → kernel → denoiser/ensemble, each measured cold and resident on every host. A speed claim then compares *different* checkpoints, with its tolerance fixed in advance.

**M3. Bootstrap and RMSE will be dominated by a few light chains.**
- **The problem.** Light nuclei deviate most from A^{1/3}. Under whole-chain omission, H, He and Li are extrapolated from distant elements. With hash folds by Z, one fold can be heavily light-weighted (fold sizes are not balanced). A 5% RMSE gate or a chain bootstrap can be decided by one or two chains.
- **Fix.** Predeclare per-fold and per-region reporting, already in the plan's breakdown. Also add a rule: if removing any single chain flips the verdict, report it as inconclusive.

## MINOR

1. **Endpoint task.** The endpoint-stripping task needs chains of length ≥5. Hash folds don't control how many of those exist, so coverage could be tiny. Disclose counts before running.
2. **Jacobi checkpoints.** Jacobi from zero spreads information about one cell per sweep. Checkpoints at 1 and 4 sweeps mostly measure under-convergence, not "denoising". The existing Metal stencil (`cake_radius.m:15`) has weights summing to 1, hard anchors and no shrink. That is harmonic interpolation, not the plan's penalized objective. State which one is being scored.
3. **Kernel length.** Kernel lengths of 2 in N will partly average out odd–even staggering. Keep parity in the trend, not only as a kernel option, or the with/without-parity comparison is confounded.
4. **Grid definition.** "Public count grid" is ambiguous: the 3,558-entry list or the 21,830-cell rectangle in `radius.py`. Pick one; `demo.py` assumes the rectangle.
5. **Staging worktree.** A sanitized staging worktree is right, but under `ilk-remote` it needs a commit that removes the atlas and source paths, plus `--lane NAME` (`tools/README.md:63-65`). Budget it inside the 20 minutes, or ship `dev.csv` and code with plain `rsync` to a scratch directory.

VERDICT: BLOCKING


===== LAST ATTACK ON B =====
**BLOCKING 1 — The 908-row census is not the authorized training set.** The [earlier GAN](log/2026/12/2026-12-06-astrapair-gan-radius-wide/FINAL.md) authorized a *fixed, unfitted law* for a descriptive census comparison. It did not authorize fitting to those labels. The [anytime benchmark, lines 3–18](nuclear/anytime/BENCHMARK.md) says to use only curated development data, with fold −1 unavailable for fitting, model selection, or promotion. The [curation code, lines 23–41 and 53–67](nuclear/anytime/data.py) filters eligibility **before** parsing a radius. Hashing the entire census proves which bytes were used, not that the labels were eligible. This also invalidates the assumed training size, EDGE cohort size, and timing workload. Use an independently prepared, hash-pinned **nonnegative-fold-only** export; give the race worker no raw census, reserved labels, or exclusion manifests. Do not run the curator in this debate. If no authorized export is available, run synthetic timing only. I inspected code and protocol, not radius data files or protected labels.

**BLOCKING 2 — The proposed payoff can be won by beating the wrong opponent.** A fitted surface beating a zero-fit sphere does not show it beats inexpensive interpolation. The benchmark explicitly requires a local residual comparator, pooled RMSE and MAE, and per-block wins. There is already a [compact residual smoother and atomic stage publisher](nuclear/anytime/radius.py), not just a proposal to build one. Its scale is chosen using out-of-fold residuals (lines 94–108); scoring that scale on those same residuals would give it tuning credit. Fit the scale *inside* each outer training block. Compare R0, cheap neighbors, and a two-coefficient bulk fit before crediting shell/parity features. Use the same query keys for all candidates; missing predictions are failures. For the heatmap, distinguish **predicted correction** from **observed held-out error**. Blank error cells without eligible labels. Otherwise the stakeholder can reasonably mistake a colored chart for chart-wide validation.

**BLOCKING 3 — EDGE is simultaneously a selector and purported independent evidence.** Taking the better of R2/R2′ on EDGE and bootstrapping that winner on EDGE does not yield a selection-adjusted 95% interval. Inner tuning of λ does not fix outer selection ([Cawley & Talbot, JMLR 2010](https://jmlr.org/papers/v11/cawley10a.html)). EDGE also excludes short chains; on eligible data it could have very few independent chains or none. Preflight counts by key and fold without labels. Use the prescribed common development blocks for promotion; select hyperparameters and sibling models inside outer training blocks if claiming an out-of-sample score for the *selection procedure*. Keep EDGE as a separate, descriptive flank test with counts and distance to nearest training support. If it is empty, say “not assessed.” Do not open fold −1 to settle a tie.

**BLOCKING 4 — The speed claim is neither measured by the proposed plot nor falsifiable by the GPU rule.** If every rung is a warm table read, the user should receive the best already-built table immediately; delaying it manufactures “progress.” What can improve over time is the answer **starting without that table**. Measure cold time to first flushed estimate, cumulative time to each completed chart, fit time, and warm cached single/batch latency separately. Interrupt after the first publication and verify a complete usable snapshot survives. The existing [runner, lines 124–154](nuclear/anytime/radius.py) already provides this test.

A 2-second GPU run beats a 20-second CPU run despite failing the proposed 60-second eligibility gate. Conversely, a fast device kernel can lose once compilation, launch and readback are included. The repo already has [cake Metal diffusion](nuclear/anytime/cake_radius.py) with 1/4/16/64 passes, a [synchronized tosh CUDA runner](nuclear/anytime/tosh_radius.py), and a [gold GPU ensemble runner](nuclear/anytime/gold_batch.py). These are different estimators, not interchangeable hardware benchmarks. Run one bounded synthetic workload with identical inputs, method and CPU reference per device; record synchronized kernel **and** end-to-end times and numerical agreement. Keep statistical comparison of estimators separate. Use `ilk-python` as documented in [tools/ilk-remote](tools/ilk-remote), and `GOLD_SLOT_GPU=1 tools/gold-slot` for any gold GPU smoke run; otherwise mark gold GPU unmeasured. No host performance was verified here. The schedule itself fails near its stated caps: 21 repeats of **one** 60-second fit take 21 minutes; 21 five-minute fits take 105 minutes. Use repeated timings for cheap inference, one capped fit for expensive entrants.

**BLOCKING 5 — The stopping rules can discard a valid result or certify an impossible one.**

- One permutation can improve EDGE by chance; it is not proof of leakage. A stronger fixture changes *only* validation labels and requires identical fitted artifacts and predictions, while the score changes. Use a deterministic canary for forbidden input access.
- Median measurement uncertainty is not a lower bound on a paired **difference in RMSE**. Both predictors are scored against the same reference. Drop that stop. Likewise, failure to gain 30% over R0 is a negative result, not evidence of a software bug.
- R3 cannot pass an accuracy gate requiring a 10% gain with “zero RMSE gain.” A GP posterior mean with the same kernel, trend and matched regularization can equal KRR exactly. Give uncertainty a separate track: compare interval coverage **and width** against a simple interval calibrated on training blocks only.
- Rejecting R1 need not eliminate an independent local smoother or denoiser. Freeze the small entrant set and budgets; stop **a branch** on failure, stop the **race** on leakage, invalid evidence, or the wall clock.

**MINOR — Freeze the edge cases.** Specify zero for the Casten feature when both valence counts vanish, a return-to-trend rule for graph components without training anchors, and numeric tolerance rather than “byte-identical to \(10^{-9}\).” The 3,558 atlas identities are a display domain, not a definition of physically valid inputs.

**What survives:** immediate model-only output, chain-blocked comparisons, train-only tuning, and publication of losses. Tonight’s defensible demo is R0 → cheap neighbor → best qualifying frozen entrant, with the benchmark’s RMSE/MAE/majority-block promotion gate and actual cumulative chart times. Guarantee a responsive first result and an honest comparison—not an accuracy gain. If nothing beats neighbors, serve neighbors and show what the extra compute bought: no demonstrated improvement.

VERDICT: BLOCKING