You are side B (opus); the other side is gpt-6.2-astra.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /tmp/opencode/nuclear-anytime-radius-gan.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
Design the fastest anytime chart-wide ground-state nuclear charge-radius predictor: an immediate model-only estimate for any valid (Z,N), then progressively better checkpoints supported by out-of-sample benchmarks. For a morning demo compare empirical residual surfaces, kernel methods, shell/parity features, diffusion or denoising, ensembles and amortized inference; CPU vs GPU economics across M4 cake, M1 gold and tosh. Focus only on charge radii. No mass, reaction, fissility or weapon applications. No reading challenge/forecast targets, sealed lockbox or holdout labels, or radius data files in this debate. No expensive geometry runs. How do we ensure a visible speed/accuracy payoff tonight? Recommend a falsifiable race and stopping rule.


===== SYNTHESIS =====
**Tonight’s plan: replay the frozen accuracy race and run a new serving-speed race.** Give a cold caller an immediate formula estimate, then a verified refinement if one qualified. Give a warm caller the best verified answer immediately. The measurable payoff is *time to a given accuracy*, not the number of stages animated on screen.

The working directory already contains entries named `validation.json`, `winner.npz`, and **`final-dev.json`**. I checked filenames and source code, not their contents, radius data, or protected targets. [benchmark.py](nuclear/anytime/benchmark.py) refuses validation when that final marker exists. Treat the assessment as consumed: **do not run `validate` or `final`, remove the marker, or create a fresh lane to reset it.** I have not verified a winner or measured a host.

### 0–15 minutes: secure the evidence and ship the first answer

Have the custodian authenticate the frozen validation receipt, checkpoint, source revision, and eligible-row digest against the original run. Do not open final outcomes. Keep checkpoint state in the authorized evaluator: depending on the winner, it can contain training coordinates and residuals. Export only a prediction grid, minimal serving manifest, and authorized aggregate validation evidence. Do not rerun [data.py](nuclear/anytime/data.py), sync the parent worktree, or run geometry. Use fresh allowlisted staging directories and named lanes on cake and tosh; [the remote SOP](tools/README.md) says even ignored-but-tracked files normally sync.

For integer \(1\le Z\le2^{31}-1,\ 0\le N\le2^{31}-1\), return the [radius.py](nuclear/anytime/radius.py) estimate \(1.2\sqrt{3/5}(Z+N)^{1/3}\) fm, explicitly labeled **empirical ground-state RMS charge radius, uniform-sphere estimate**. The scalar path needs no file, fit, NumPy import, or accelerator. Reject invalid counts. The display rectangle is \(Z=1…118,\ N=0…184\); outside it retain the formula with an extrapolation flag. Neither a count pair nor a colored cell establishes that the nucleus exists.

Run `python3 -m unittest nuclear.anytime.test_radius` on synthetic inputs. Add tests for scalar/formula agreement, a reserved-row canary, and changing a synthetic validation block’s labels without changing predictions fitted for that block. Interrupt refinement after the first atomic chart publication: the snapshot must still parse, with all 21,830 estimates finite and positive. A corrupt or absent refinement must not suppress the first answer.

### 15–40 minutes: verify what accuracy was bought

Use the [frozen benchmark](nuclear/anytime/BENCHMARK.md), not a new split. The current [models.py](nuclear/anytime/models.py) names **13** entrants; verify the frozen revision before attributing its results:

| Comparison | What it tests |
|---|---|
| `baseline`, `neighbor`, `interpolation`, `trend` | Immediate sphere, cheap local **residual** comparator, raw-radius interpolation, fitted \(a+bA^{1/3}\) |
| `shell`, `shell_kernel`, `compact` | Ridge surface with asymmetry, shell proximity and parity; smoothing its residuals; compact smoothing with scale estimated inside training folds |
| `tosh`, `gold` | Gaussian residual kernel versus a 12-bandwidth local-linear ensemble |
| `cake1/4/16/64` | Increasing propagation from hard training anchors on a fitted trend; zero initial correction elsewhere. This is harmonic inpainting, not a learned diffusion model. |

Check that the receipt corresponds to the curated development data, original whole-element hash folds, common validation coordinates, and fits using only the other nonnegative blocks. Fold −1 is not a validation block. Check the native-receipt identity and score-agreement requirements in `benchmark.py`; missing provenance is not passing evidence.

Recompute the **decision from aggregate metrics**, without reselecting methods: at least two blocks; strictly lower pooled RMSE than both sphere and neighbor; pooled MAE no worse than either; lower RMSE on a strict majority of blocks against each. Among chart-valid qualifiers take lowest pooled RMSE. Otherwise retain neighbor only if it passes against sphere alone; else sphere. Missing, nonpositive or nonfinite predictions are failures, not removable cases. A disagreement with the frozen decision stops the refinement claim; it does not authorize a replacement winner.

Show pooled RMSE/MAE in fm, per-block counts and errors, including losers. Compare `shell` with `trend` as a **feature bundle**, not proof of a parity effect. These are blocked out-of-fold predictions, but the winning model was selected on those blocks. Do not present its score as an independent test or chart-wide error bound. Show a full-grid *predicted correction* map; show observed out-of-fold errors only where authorized evidence exists, blank elsewhere. Omit that map rather than reconstruct labels.

### 40–80 minutes: measure delivery, not just kernels

In the evaluator, verify the checkpoint with `load_winner()`. Export its grid as 21,830 float32 values (87,320 bytes before metadata); require maximum absolute deviation from direct frozen inference ≤\(10^{-5}\) fm on **every** cell. Hash the export and bind dimensions, index order `[Z-1,N]`, units, stage, and source identity in its manifest. Replace the demo’s runtime data read/refit with this verified artifact. Publish the baseline then the refinement atomically when loading cold; if verified and resident, return the refinement first. Compilation is a speed improvement, never a second accuracy gain.

On tosh and M4 cake, time cold process start to first flushed scalar, first complete chart, and first complete qualifying refinement. Separately time resident batches of 1, 32, 512, and the full rectangle. Use identical coordinates, output encoding and sink; report fit, grid construction, load/verification, inference, and publication separately. Compare CPU paths on one thread. Target five cold launches and 30 warm repetitions per workload, capped at 30 seconds per case; report actual counts and medians. Label process-cold separately from disk-cache-cold.

For accelerator economics, use **one shared synthetic training fixture**, identical queries, and a same-host CPU implementation of the **same estimator**:

- **M4 cake:** Metal anchored stencil versus CPU stencil, with identical halo, passes, and output checkpoints. Separate surface construction from gathering predictions.
- **tosh:** CUDA Gaussian versus CPU Gaussian. Current sources use `radius.baseline` on both paths; verify the pinned revisions rather than changing coefficients.
- **M1 gold:** Asahi GLES ensemble versus CPU ensemble, both with the 0.94 trend. Respect the 2,048-training-row cap. Run every model job under `tools/gold-slot`, with `GOLD_SLOT_GPU=1` for the short GPU check.

Require maximum paired disagreement ≤\(10^{-4}\) fm before crediting GPU timing. Record build cost, synchronized dispatch, and end-to-end wall time including transfers and readback. Report the first tested batch where the GPU wins, “none measured,” or “unmeasured.” Different estimators on different hosts do not establish a hardware speedup.

### 80–90 minutes: demo and stop

Predeclare **cake, resident full-chart delivery** as the primary speed workload. A combined win requires a frozen refinement that passed its accuracy gate **and** ≥2× lower median end-to-end delivery time than the fastest verified direct CPU candidate passing the same applicable gate and attaining winner RMSE within \(10^{-5}\) fm. Time direct comparators only with authorized frozen inputs; if only the winner is available, report *lookup versus direct winner*, not fastest-at-matched-accuracy. Report cold latency alongside: the “immediate chart” target fails on a host if median cold first-chart publication exceeds one second.

At 90 minutes stop. Report accuracy-only, speed-only, combined, or neither. Failed backend parity loses that timing branch; failed evidence integrity means formula-only service and synthetic timing. No new entrant, split, or final-label access to rescue a negative result.

### Open disagreements

- **Another assessment or nested selection:** neither tonight. The final marker changes the decision: preserve the original experiment and label selection optimism rather than retrospectively constructing a headline score.
- **More methods or more checkpoints:** favor measured delivery. Defer kernel ridge, interval calibration, and learned denoising. Show all existing stencil passes as a comparison, not as promises that waiting longer improves a prediction.

VERDICT: SYNTHESIS