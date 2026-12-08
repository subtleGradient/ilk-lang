You are side B (opus); the other side is gpt-6.2-astra.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /tmp/opencode/nuclear-anytime-radius-gan.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
Design the fastest anytime chart-wide ground-state nuclear charge-radius predictor: an immediate model-only estimate for any valid (Z,N), then progressively better checkpoints supported by out-of-sample benchmarks. For a morning demo compare empirical residual surfaces, kernel methods, shell/parity features, diffusion or denoising, ensembles and amortized inference; CPU vs GPU economics across M4 cake, M1 gold and tosh. Focus only on charge radii. No mass, reaction, fissility or weapon applications. No reading challenge/forecast targets, sealed lockbox or holdout labels, or radius data files in this debate. No expensive geometry runs. How do we ensure a visible speed/accuracy payoff tonight? Recommend a falsifiable race and stopping rule.


===== YOUR PLAN =====
# Proposal (side B): an anytime charge-radius race

## Decision in one paragraph

Build a five-rung ladder that runs entirely on CPU. Each rung is a closed-form or near-closed-form regressor over (Z,N). Every rung is precomputed into a lookup table over the valid chart, so a query is a table read. A rung is published only if it beats the rung below it on a **frozen extrapolation split** by a pre-stated margin, with a confidence interval from a bootstrap over whole Z-chains. The demo has two parts. One is a Pareto plot: held-out error against fit time and query latency. The other is a set of chart residual maps, one per rung, including any rung that failed. The first gain (rung 0 to rung 1) is close to certain and arrives within minutes. Later rungs have to earn their place in the race. Diffusion models and GPUs are treated as foils whose loss is predicted and then measured; they are not on the main path.

## Assumptions and guardrails

- **Reference set.** Only the frozen Angeli & Marinova 2013 census that the previous radius GAN pinned ([FINAL](log/2026/12/2026-12-06-astrapair-gan-radius-wide/FINAL.md): 908 published rms radii, 3,558 atlas identities, source CSV SHA-256 `683d028d…`). I did **not** open any radius data file for this debate. The counts come from that FINAL.md.
- **Leak boundary.** The race manifest lists exactly one data input: the census CSV, identified by its hash. Post-2013 or post-2020 radius scores, forecast or challenge targets, the lockbox and upstream variants are all excluded. A manifest-hash check at startup enforces this and aborts on any extra input.
- **Valid (Z,N).** The 3,558 atlas identities make up the in-domain table. Any other (Z,N) with Z≥1, N≥0 gets rung 0 plus an `extrapolated` flag. I am not using mass-model drip lines, because that would pull in mass applications.
- **Correlation caveat.** Radii in one isotopic chain usually share an absolute anchor and differ by isotope shifts. That means random K-fold CV leaks: neighbours in a chain carry the anchor. Random CV is therefore reported but **never decides** anything.

## The ladder (each rung is a checkpoint)

| Rung | Model | Fit cost (n≈908) | Query |
|---|---|---|---|
| R0 | Frozen textbook law √(3/5)·1.2·A^{1/3}, zero fitted parameters (the law already pinned) | 0 | ~100 ns formula |
| R1 | Linear least squares for r/A^{1/3} on [1, I, I², 1/A, shell term (distance to the nearest magic Z and N, plus the Casten νpνn/(νp+νn)), odd-Z, odd-N indicators]: about 8 parameters | ≪1 ms | table |
| R2 | Kernel ridge regression (KRR) on R1 residuals with a Gaussian kernel in (Z,N). Length scale and λ are chosen by **inner** CV on the training fold only, using one eigendecomposition per length scale so that every λ is free | ~seconds for the sweep | table |
| R2′ | Graph-Laplacian smoothing of R1 residuals over isotope and isotone neighbours. This is the "denoising" entry: a sparse cousin of KRR and the cheap stand-in for diffusion | ms | table |
| R3 | Gaussian process with the same kernel, plus a bootstrap ensemble of R1+R2 over Z-chains. It supplies σ(Z,N) | ~1 min | table (mean, σ) |

**Amortized inference** here means the table itself: every rung is evaluated once over the 3,558-entry domain, and serving is O(1). A learned amortizer has nothing to add on 908 scalars.

**Diffusion or score models are dropped from tonight's path.** With 908 scalar targets and a strong parametric prior, I expect them to lose to KRR at more than 100× the cost. They may enter only as a capped foil (≤10 min of training on tosh) and only if R2 is already done. They follow the same acceptance rule.

## Out-of-sample protocol (frozen before any fit)

Splits are generated from identity keys only (Z, A, chain membership), never from radius values. They are committed with a hash before scoring.

1. **EDGE (primary).** In each Z-chain with at least 5 published isotopes, hold out the 2 most neutron-rich and the 2 most neutron-poor. Train on the rest. This tests extrapolation along the chain, which is the direction a chart-wide predictor actually has to cover.
2. **LEO (leave-element-out).** 10 folds over Z-chains, assigned to folds by a seeded shuffle. This tests the absolute anchor.
3. **RAND.** Random 10-fold CV. Reported only as the leaky upper bound.

**Metrics:** unweighted RMSE (fm) and nearest-rank P90 of |e|, overall and in the previous GAN's six A-bins. A<16 is reported separately as extrapolation. For R3, report the coverage of the ±1σ interval on EDGE.

## Hardware economics: prediction, then measurement

Arithmetic (`python3 -c`): one Cholesky at n=908 is about 2.5×10⁸ flop. A naive sweep of 50 length scales × 10 folds × 200 bootstraps is 10⁵ solves, or 2.5×10¹³ flop:

- roughly 250 s at 100 GFLOP/s fp64 CPU
- roughly 90 s on a GTX 1080 at fp64 (fp64 runs at 1/32 rate on Pascal)
- roughly 3 s on the same card at fp32. fp32 is risky on ill-conditioned kernel matrices.

The eigendecomposition trick removes λ from the sweep and cuts this by more than 10×. The cost then lands in the seconds-to-tens-of-seconds range on any of the three CPUs. **Prediction: CPU wins every rung tonight on all three machines, because GPU launch and transfer overhead dominates at n<10³.**

**Falsifier:** a GPU wins only if a rung's CPU fit on tosh exceeds 60 s **and** the GPU run is faster end to end, transfer included, with max |Δprediction| < 1×10⁻⁴ fm against the CPU result.

Timing setup:

- tosh (i7-7700K/GTX 1080) and cake (M4 mini, NumPy on Accelerate): median of 21 runs each, with fit time and per-query latency reported separately.
- gold: demo replay only, through `tools/gold-slot`.

I have not measured any of these machines' FLOP rates tonight. The rates above are order-of-magnitude assumptions.

## The race and the stopping rule

Run the rungs in order R0 → R1 → R2/R2′ → R3.

**Acceptance.** Rung k is accepted over the current champion only if all of these hold:

1. **ΔRMSE_EDGE < 0**, with a 95% CI from a bootstrap that resamples whole Z-chains (2,000 resamples, fixed seed) lying entirely below zero.
2. **|ΔRMSE_EDGE| ≥ max(0.003 fm, 10% of the champion's EDGE RMSE).**
3. **LEO RMSE is not worse** by more than 0.003 fm.
4. **The fit fits its budget:** ≤60 s on tosh CPU for R1/R2, ≤5 min for R3.
5. **For R3 only:** ±1σ EDGE coverage falls in [0.55, 0.80].

R2 and R2′ compete for the same slot. The one with the better EDGE RMSE goes forward, and both are reported.

**Stop** at the first of:

- (a) a rejected rung. No re-tuning after seeing held-out error, and no swapping features.
- (b) a total race wall-clock over 30 min on tosh.
- (c) an accepted gain that is smaller than the median quoted reference uncertainty of the EDGE hold-out set, computed at run time. Below that we would be fitting the anchors' noise.
- (d) a **leak alarm**: a control where R1 residuals are permuted across identities inside the training fold, after which R2 still gains on EDGE. That means the pipeline is leaking, and every rung from R2 up is void.

**Honest outcomes that still give a visible payoff:**

- R2 wins on RAND but loses on EDGE or LEO. The demo shows "kernel residuals interpolate but don't extrapolate". That is a finding, not a failure.
- R3 is accepted on calibration with zero RMSE gain. It goes in the demo as an uncertainty map, not as an accuracy claim.

## Tonight's sequence (cheapest first step first)

1. **Write the code (~30 min, no real data touched).** Proposed files:
   - `nuclear/atlas/charge-radii/anytime/race.py`: NumPy only, all rungs, splits, bootstrap, timing, a JSONL ledger.
   - `splits.py`: works from keys only.
   - `fixtures/`: a synthetic census generated from a known R1-form law plus Gaussian noise plus a smooth residual bump, with chain-shared anchor offsets.

   **Gate:** on the fixture, R1 recovers its parameters within 2σ, R2 recovers the bump and gains on EDGE, the permuted-residual control shows no gain, and the shared-anchor fixture makes RAND visibly more optimistic than LEO. Commit the code, the fixture results and the split hash.
2. **Freeze on tosh.** `tools/ilk-remote --lane radius-anytime --no-merge tosh -- python3 nuclear/atlas/charge-radii/anytime/race.py --verify-manifest --dry`. This checks the census hash and the split hash. Archive the receipt before scoring.
3. **One scoring run on tosh**, then the same command on cake for M4 timing. Predictions must be byte-identical across machines to 1×10⁻⁹ fm after float formatting, or the difference is explained by BLAS. A GPU foil runs only if falsifier condition 1 triggers.
4. **Demo artifacts:** Pareto plot (EDGE RMSE against fit seconds, and against query ns), one residual heatmap per rung over the chart, R3 σ map, and an accept/reject table with CIs. Replay on gold from the committed tables. No heavy compute on gold.

## What would falsify the plan itself

- **R1 fails to cut R0's EDGE RMSE by at least 30%.** I expect R0 to miss by roughly 0.1–0.3 fm in places: from memory, ⁴⁰Ca comes out around −0.3 fm, which matches the previous GAN's choice of a 0.30 fm tolerance. If R1 does not cut that by 30%, the feature or fit pipeline is wrong and the race halts for a bug hunt, not for tuning.
- **The fixture gate fails.** The real run does not happen.
- **CPU timing exceeds 60 s for R2 on tosh.** The economics prediction is wrong, the GPU foil becomes mandatory, and that is reported.
- **Unverified priors.** From memory: refined parametric formulas reach about 0.02–0.05 fm, and KRR or Bayesian NN corrections reach about 0.015 fm under random CV in the literature. Web search failed (HTTP 402), so I could not check these. They are **not** targets and are not used in any decision. If our RAND numbers land far outside that range, distrust the pipeline first.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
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