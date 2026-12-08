<!-- claude-agent/opus#high · audit · ses_dac26ee73ffexpAfAtTVgrXzLt · 144 s -->

**Audit of the synthesis (side B, opus)**

I checked these files: `nuclear/anytime/benchmark.py`, `models.py`, `radius.py`, `test_radius.py`, `demo.py` and `BENCHMARK.md`. I grepped `gold_gpu.c`, `gold_batch.py`, `tosh_radius.py` and `cake_radius.py`. From `validation.json` I read only the winner, platform and backend lines and the timing fields. I did not open `dev.csv`, `cake_dev_oof.csv`, `final-dev.json` or any label-bearing content.

### What holds up

- **Decision replay matches the code.** `benchmark.py:96-100,124-131` implements the rule as the synthesis states it. An entrant must beat both `baseline` and `neighbor` on strict pooled RMSE, must not have worse MAE, and must win a strict majority of folds. Without such an entrant, `neighbor` wins if it beats `baseline`, and otherwise `baseline` wins. Entrants with chart errors are excluded. The rule can be replayed from the per-fold aggregates in `validation.json` without reading labels. That is a good, cheap step.
- **The final marker is real.** `race()` refuses to run when `final-dev.json` exists (`benchmark.py:104-105`). Git history shows `final-dev.json` was committed in 180f33b, after the freeze in 67dc1bb. Treating the assessment as consumed is correct.
- **Checkpoint leakage concern: correct, and understated.** I grepped the winner: `"winner": "gold"`. `models.fit("gold")` stores `z`, `n` and `delta = r − 0.94·∛A` (`models.py:40-41`), so `winner.npz` reconstructs the dev labels exactly. Its mode of 600 is appropriate. "Keep state in the evaluator; export only the grid" is the right rule.
- **Host facts are correct.** The gold GLES cap is `train<=2048` (`gold_gpu.c:46`). Gold uses `0.94*(z+n)**(1/3)` (`gold_batch.py:22`). Tosh imports `radius.baseline` (`tosh_radius.py:15`), and `models.tosh` uses it too. There are 13 names in `models.NAMES`, and 21,830 × 4 B = 87,320 B.

### Objections, ranked

**1. The primary combined race has a foregone result (serious; it weakens the "falsifiable race" the question asks for).**
`validation.json` records the gold winner's full-chart inference at **2,412.8 ms** on gold. The other entrants range from 0.19 ms (`trend`) to 0.35 ms (`cake64`) to 117 ms (`neighbor`). The synthesis's comparator is "the fastest direct CPU candidate attaining winner RMSE within 10⁻⁵ fm". Only `gold` itself can meet that. So the race is a resident array lookup against a 2.4 s recompute, and the ≥2× threshold will be passed by roughly three to four orders of magnitude.

The lookup already exists: `winner.npz` stores `grid` (`benchmark.py:134-137`), and `predict_winner` already serves it for in-rectangle queries (`benchmark.py:157-162`). Tonight's "combined win" therefore re-measures a cache that has already been built. It is not falsifiable in practice.

**Fix:** state the expected ratio in advance, and say plainly that this is the amortization result. Make the informative race the **time-to-accuracy frontier** across all 13 entrants. Plot each entrant's existing pooled OOF RMSE against its measured direct full-chart time and against its lookup time, and label it "selection-optimistic". The real question for the demo is whether `cake64`/`trend`/`shell` at about 0.2–2 ms get most of gold's gain at roughly 1/7000 of the cost. The synthesis's matched-accuracy clause excludes exactly that comparison.

**2. No unbiased accuracy number survives (serious omission; not misconduct).**
The synthesis drops my nested-selection score. Its reason, the final marker, is weak: the entrant set was frozen and committed (67dc1bb) before the final assessment, so nested CV is not "retrospective construction". The point is moot anyway, because the one-shot fold −1 assessment of the frozen gold checkpoint already exists. As written, the demo shows only the selected-on-these-blocks score and calls it optimistic. That leaves the question's "supported by out-of-sample benchmarks" unmet.

**Amendment:** let the **user or custodian** decide whether to display `final-dev.json`'s aggregate fields, which are `n`, `rmse`, `mae`, `p90` and `elements`. Do this only after checking that its `checkpoint_sha256` and `validation_sha256` match the current `winner.npz` and `validation.json`. If they decline, the demo must say "no independent accuracy estimate shown". Debaters still don't read it.

**3. The scalar-path claim is false for the cited code (moderate; easy fix).**
The synthesis says the `radius.py` scalar path needs "no NumPy import". In fact `radius.py:24` imports NumPy at module load, and `_coordinates` and `baseline` are NumPy functions. Only `demo.first_draft` has a stdlib fallback (`demo.py:28-35`). Cold first-scalar timing will include the NumPy import unless a stdlib entry point is added, for example a 10-line `radius_scalar.py`. Either add it, or measure and report the import cost honestly.

**4. The sink and encoding are not fixed for the speed race (moderate).**
"Identical output encoding and sink" is required, but the format is left open. With CSV text, about 21,830 rows of Python formatting take tens of milliseconds. That swamps every sub-millisecond entrant and would erase differences on the frontier in objection 1. Predeclare one binary float32 buffer written to `/dev/null` for the speed numbers, and report CSV publication as a separate stage.

**5. The demo still mixes in off-scope material (moderate, scope).**
`demo.py` prints the M05/AMT fixed-geometry block first (`demo.py:214-243, 296-297`). Its "Δ measured" column compares theory against dev labels. `BENCHMARK.md` says artifacts are "empirical charge radii only, never AMT predictions". The question asks to focus only on charge radii, with no geometry work. The synthesis tells the demo to stop reading and refitting `dev.csv` (`demo.py:295,304-316`) but says nothing about this panel or the dev-coverage figure, which also needs `dev.csv`. Add: drop `physics_report` and the coverage-from-labels panel from tonight's demo, or source coverage from the coordinate list in the serving manifest only.

**6. The GPU branch has no stated prediction (minor to moderate).**
"Report the first batch where the GPU wins / none measured" is descriptive. My revision predicted that the CPU port is at least as fast end-to-end on all three hosts, with compilation excluded. The workload is about 1.2×10⁷ kernel evaluations, or a 64-step stencil on roughly 183×249 cells, and I falsified the prediction only for a GPU win at max |Δ| ≤ 10⁻⁴ fm. Keep a stated prediction so the hardware branch is a test, not an anecdote.

There is also one hardware question that bears on the winner. Gold's GLES ensemble is the only accelerator that implements the selected estimator, so it is the one GPU path that could compete with direct CPU winner inference. It still loses to lookup. Saying so explicitly would head off a misleading "GPU speedup" slide.

**7. Minor points.**
- "One thread" needs the environment pinned (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `VECLIB_MAXIMUM_THREADS=1`) and the setting recorded.
- The ≤10⁻⁵ fm export check must compare against `models.predict(name, state, …)`. Comparing against `predict_winner`, which returns the stored grid, would be circular.
- The float32 export error is about 3×10⁻⁷ fm at roughly 5 fm, so it is fine.

### Was my side represented fairly?

Mostly, yes. The synthesis corrected my count of 12 entrants to 13, kept the canary, label-invariance and interrupt tests, kept the same-estimator GPU pairing and the 10⁻⁴ fm parity bound, and kept the cold ≤1 s falsifier. It dropped:
- the nested-selection score (see objection 2);
- predictions P1–P4 and the GPU prediction (see objection 6);
- the `open()` audit;
- my cake anytime curve, OOF RMSE against cumulative time, which it reduced to "show stencil passes".

It deferred `shell_krr` and the uncertainty track, which is acceptable: both were optional in my plan. None of this is misrepresented, but objections 1 and 2 restore what matters from my plan.

### Net assessment

The plan is honest, runs on the available hosts, respects the data boundary, and its stopping rule is clear. Its headline speed payoff is predetermined, and its accuracy payoff currently has no unbiased number. Both are fixable within the 90 minutes without new entrants, new splits or label access by debaters:
1. Add the frontier plot.
2. Add the user-gated display of the hash-bound aggregate from `final-dev.json`.
3. Fix the scalar claim and the sink.
4. Strip the M05 panel.

None of these needs a redesign.

VERDICT: NO-BLOCKING-OBJECTIONS
