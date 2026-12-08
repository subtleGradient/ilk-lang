You are side A (gpt-6.2-astra); the other side is opus.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /tmp/opencode/nuclear-anytime-radius-gan.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
Design the fastest anytime chart-wide ground-state nuclear charge-radius predictor: an immediate model-only estimate for any valid (Z,N), then progressively better checkpoints supported by out-of-sample benchmarks. For a morning demo compare empirical residual surfaces, kernel methods, shell/parity features, diffusion or denoising, ensembles and amortized inference; CPU vs GPU economics across M4 cake, M1 gold and tosh. Focus only on charge radii. No mass, reaction, fissility or weapon applications. No reading challenge/forecast targets, sealed lockbox or holdout labels, or radius data files in this debate. No expensive geometry runs. How do we ensure a visible speed/accuracy payoff tonight? Recommend a falsifiable race and stopping rule.


===== YOUR PLAN =====
**Race the models offline; serve the winner without a solver.** My bet is that a smooth empirical radius law plus a short-range correction wins on accuracy, and that compiling its predictions into a small array wins on latency. Those are two separate bets. If the array wins, serve the best certified prediction immediately; don't make the audience wait through artificial “refinement” steps.

**Contract and cheapest first step (first 20 minutes).** Input: integer \(Z\ge1,N\ge0\); output: model-estimated ground-state RMS charge radius in fm, model revision, checkpoint, and support flag. A coordinate is not evidence that a bound ground state exists. Reject invalid inputs; don't convert the neutron's signed mean-square radius into an RMS. Start with the repository comparator, \(R_0=1.2\sqrt{3/5}\,(Z+N)^{1/3}\) fm ([compare.py, line 145](nuclear/atlas/charge-radii/compare.py#L145)). It requires neither weights nor a data service. Mark its accuracy uncertified until scored. Implement `predict(Z,N,budget)` and the timer first, using **synthetic** coordinates and a made-up smooth surface with a missing chain. Test units, deterministic replay, positivity, immediate fallback with a missing model file, and that altering hidden synthetic answers cannot change predictions. This gets a working demo before fitting anything.

**Data firewall.** I inspected code and host instructions, not radius data, target lists, or holdout labels. For implementation, require a custodian-supplied, overlap-cleared **development-only** extract. No model worker gets the parent data tree, challenge identities, forecast files, existing sealed splits, or evaluation-derived features. The [census code](nuclear/atlas/charge-radii/census.py#L38-L55) distinguishes evaluated RMS, preliminary values and signed mean-square values: admit only unique evaluated ground-state RMS in fm. Never import the census product wholesale as training data. Freeze source revision, filtering, group definitions, feature recipes, candidate grid, budgets and evaluator hash before scores. If no approved extract arrives, run the synthetic latency demo and report **accuracy unknown**.

**A small, bounded accuracy race.** Implement a new `nuclear/anytime-radius/{race,bench}.py` (proposed paths). Fit only on training partitions, with equal weight per identity for the main score. All predictors receive only \(Z,N\) at inference.

| Entry | What is tested |
|---|---|
| R0, fitted law, empirical surface | Compare the unfitted law to least squares on \(1,A^{1/3}\), then ridge on residual features \(I=(N-Z)/A,\ I A^{1/3}, A^{-1/3}\) and a low-order smooth spline in chart coordinates. Freeze degrees of freedom; place knots and standardize on training only. |
| Local and shell corrections | Cheap control: distance-weighted training residual mean. Challenger: anisotropic Matérn kernel ridge on surface residuals, with lengths in \((Z,N)\) from \(\{(2,2),(2,6),(6,6)\}\), two fixed regularizers. Compare with/without parity indicators and distances to fixed shell closures \(2,8,20,28,50,82,126\) in the trend. Residual correction shrinks toward zero far from support. |
| Denoising | On a count-coordinate lattice, minimize squared mismatch **only at training nodes** plus a nearest-neighbor squared-difference penalty on the residual field and a positive zero-shrinkage penalty. Score snapshots after 1, 4 and 16 Jacobi sweeps from zero. This tests deterministic diffusion cheaply; no generative sampling or neural training tonight. |
| Ensemble and amortization | Try one fixed 50:50 blend of kernel and denoiser; keep it only if it beats both constituents under the gate below. Compile every contender's **predictions**, never measurements, for the same public count grid. Outside the grid use its analytic predictor where supported, otherwise the certified trend or R0 with extrapolation flagged. |

Fit residuals against the trend fitted **inside the same fold**. Compare identical prediction sets; never drop hard cases. Log any nonfinite/nonpositive result as a model failure. The array is a deployment optimization, not a new accuracy checkpoint: even the [census assertion](nuclear/atlas/charge-radii/census.py#L57) of 3,558 chart entries would imply only 14,232 bytes of float32 values before indexing and metadata. Test compiled versus direct predictions to \(10^{-5}\) fm on every compiled coordinate, separately for each fold's artifact. Don't use an all-development fit to demonstrate held-out accuracy.

**What counts as better.** On approved development data, have a separate evaluator run nested grouped cross-validation: (1) omit whole isotope chains, with five outer folds balanced by identity counts without radius values; (2) strip the two highest-\(N\) identities from each chain of length at least five, then predict outward. In (2) also omit shorter-chain answers from scoring and disclose coverage. Inner splits mimic the respective outer task; all tuning, including candidate selection, is internal. Report random missing-point interpolation separately, never as evidence of extrapolation. Score RMSE and MAE in fm, chain-macro MAE, counts and errors by distance to training support, parity and light/heavy region. No promise of monotonic improvement for one nucleus. If showing uncertainty, use inner out-of-fold absolute-error quantiles by support distance, with outer empirical coverage; mark unsupported tails uncalibrated.

Predeclare one promotion test for the **inner-selected policy** versus the fitted law: at least 5% lower whole-chain RMSE, a paired chain-bootstrap 95% interval for the RMSE improvement excluding zero, and no more than 2% worse endpoint RMSE. Use the same rule versus the preceding promoted checkpoint for a further accuracy claim; otherwise keep the cheaper one. Publish all fixed-entry scores as comparisons, not post-hoc winners. If too few independent chains for a credible interval, call the comparison inconclusive. This tests prediction among measured chart regions, not accuracy everywhere on the chart.

**Clock and machines.** Use tosh CPU for fitting and grouped scoring, cake M4 CPU in parallel for portability and timing. Run in isolated, allowlisted deployment directories: the [remote SOP](tools/README.md#L56-L65) says the wrapper normally syncs the *whole tracked tree*, so use a sanitized staging worktree and fresh named lane, not a full-tree sync into the model worker. Benchmark identical artifacts with one CPU thread first: cold process-to-first-result, resident randomized scalar p50/p95, full-grid wall time, fit/compile seconds, RSS and artifact bytes. Include load, allocation, host/device copies and synchronization; separately time resident batch work. Compare lookup against direct **same-model** execution, not against geometry. Try one batch accelerator path only if already available (Metal on cake or compatible CUDA on tosh's GTX 1080); no driver installation. Measure the batch size at which it beats vectorized CPU, or report none. On gold's M1 Air run only a short final CPU demo through `tools/gold-slot`; no assumed Metal parity with macOS cake.

**Stop at 90 minutes:** 20 for contract/firewall, 45 for the CPU race, 15 for compilation/timing, 10 for replay. Skip accelerator work before cutting verification. Show two plots: blocked error versus checkpoint, and end-to-end latency versus batch size. Call speed visibly better only for ≥2× lower measured resident p95 or full-chart wall time at matched accuracy, naming which workload won and showing cold cost alongside. If neither threshold passes, ship the immediate baseline and the negative result. The schedule guarantees an inspectable predictor and a comparison, not a fabricated gain.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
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