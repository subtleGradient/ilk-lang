You are side A (gpt-6.2-astra); the other side is opus.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /tmp/opencode/nuclear-anytime-radius-gan.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
Design the fastest anytime chart-wide ground-state nuclear charge-radius predictor: an immediate model-only estimate for any valid (Z,N), then progressively better checkpoints supported by out-of-sample benchmarks. For a morning demo compare empirical residual surfaces, kernel methods, shell/parity features, diffusion or denoising, ensembles and amortized inference; CPU vs GPU economics across M4 cake, M1 gold and tosh. Focus only on charge radii. No mass, reaction, fissility or weapon applications. No reading challenge/forecast targets, sealed lockbox or holdout labels, or radius data files in this debate. No expensive geometry runs. How do we ensure a visible speed/accuracy payoff tonight? Recommend a falsifiable race and stopping rule.


===== OTHER SIDE'S PLAN =====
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