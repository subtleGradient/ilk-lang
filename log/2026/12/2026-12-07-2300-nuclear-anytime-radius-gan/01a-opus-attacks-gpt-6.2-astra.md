<!-- claude-agent/opus#high · attack · ses_dac2b9b05ffeJunBnhhzwI5ey6 · 110 s -->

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
HEAD is `f062841 Freeze radius benchmark folds and validation-only promotion rule`. It adds [`nuclear/anytime/BENCHMARK.md`](../../../../nuclear/anytime/BENCHMARK.md), which already fixes:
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
