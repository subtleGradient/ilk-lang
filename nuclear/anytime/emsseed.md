# EMS seeds for the M05 α-centre search: one fixed learned landscape

**Verdict under the frozen rule: no demonstrated difference.** On the test counts (8 and 9 α) starts proposed by
Energy Minimization Search reached the confirmed basin 28 times out of 29. Screening the same number of ordinary
seeds, with no model, reached it 25 times out of 32. The rule asked for a lead of 6. The larger and cheaper gain is
the **screen itself**: unscreened v3 starts reached it 3 times out of 8 at each of these counts.

Plan, split and verdict rule: [the task](../../.tasks/task-ems-fit.md), committed at `2dd469d`. Method and scorer were
frozen at `3f6dbba`, before any M05 energy at 8 or 9 α. Method source:
[arXiv:2612.07853](https://arxiv.org/abs/2612.07853). Provenance: OURS (model, seeds, accounting) on M05 `03af72a`
`E_LOCV4`. Exposed counts only; no measured value, forecast target, holdout or lockbox card was read. Later upstream
revisions of M05 change the energy, so nothing here carries over to them.

## Results

Each arm spends 128 M05 energies at Euler order 10 to pick its starts. Every start then runs the unchanged v3 search
and the frozen fine check, on cake, four at a time, arms interleaved.

| α | role | arm | hits | median starting energy (MeV) | wall per hit (s) |
|---:|---|---|---:|---:|---:|
| 7 | development | EMS | 13/16 | −237.74 | 99 |
| 7 | development | screen | 11/16 | −227.82 | 135 |
| 8 | **test** | EMS | 16/16 | −268.43 | 186 |
| 8 | **test** | screen | 16/16 | −264.42 | 190 |
| 9 | **test** | EMS | 12/13 | −323.08 | 529 |
| 9 | **test** | screen | 9/16 | −296.49 | 674 |

Unscreened v3 starts, from the [v3 replay](../theory/results/alpha-shape-gen-v3-replay.md): 5/8, 3/8 and 3/8.
Neither arm found a basin below a confirmed one. "Wall per hit" includes the screen but not EMS training and sampling,
which took 9 to 14 minutes per count on tosh's GTX 1080 while other jobs shared it.

## How to read the 9 α row

- **The plan was not met exactly.** It asked for 16 starts per arm. At 9 α only 13 of EMS's 128 proposals differed by
  more than 0.15 fm, so it ran 13. The scorer's verdict compares hit counts, as frozen.
- **Four of the misses are near misses.** EMS start 11 and screen starts 4, 8 and 15 end within 0.0102 MeV of the best
  and fail the strict same-shape or 0.01 MeV test. Counting them by energy gives 13/13 against 12/16: the screen's
  four real misses all fall in the basin 20.56 MeV higher, which no EMS start reached.
- **So there is a hint, not a result.** Pooled over 8 and 9 α, Fisher's one-sided p is 0.037 on strict hits and 0.069
  by energy. Both are computed after the fact, and both assume independent starts. EMS's starts come from one
  trained model with one seed and resemble each other, so the real evidence is weaker than either number.
- **8 α could not separate the arms.** Both hit every time.

## Against the earlier diffusion seeds

`diffseed.py` trained a landscape for each of 16 noise levels and lost to the screen (its report is
`nuclear/anytime/diffseed.md` at `b1858c9` on `lane/nuclear`). EMS uses one landscape and did not lose. That does not
isolate the cause: the model here is also a neural network rather than a linear fit, it discards 4,096 draws down to
128 by its own energy, and it was not run beside `diffseed` at equal starts.

## What development showed (6 and 7 α)

- **Without noise the search collapses.** In the first run, 4,096 random starts at 6 α ended in 2 distinct shapes.
  The target λ(1−γ)(ε−x) equals λ(y−x), so a perfect fit is λ(y − E[x | y]): a denoiser that is not told the noise
  level. Its few resting points are averaged shapes. Langevin noise (the paper's Eq. 7) at 0.3 restored variety.
- **Aligning each shape to its noise made training loss much smaller and proposals worse.** At 7 α the best median
  starting energy over all 128 proposals was −234.3 MeV with it and −239.6 MeV with the paper's plain pairing.
  Alignment was dropped. The aligned model had half the training steps (its loss had levelled off), so this is not a
  clean comparison.

## If the α-shape search resumes

Adopt the no-model screen first; it needs a new rule version, since v3 and v4 fix their starts. Two limits apply to
EMS seeds whatever their hit rate: agreement between starts of one model is weaker confirmation than agreement between
independent seed families, and the frozen rule requires two families. A fair retry would use 10 α or more, at least
three training seeds, and the screen as its control.

## Reproduce

Run from a detached worktree with `git checkout 86e671b -- repos/asymmetric-tensor` (never commit that).
[`emsseed.py`](emsseed.py) `sample` needs PyTorch (2.7.1+cu126 on tosh); `screen` and `batch` run on cake with
`ilk-python` and the receipt `alpha-shape-gen-fast-cake-v3.json`. [`emsseed_report.py`](emsseed_report.py) scores
[`emsseed_runs/`](emsseed_runs/), which holds the proposals, starts, searches and endpoints for 7–9 α. The weights are
not committed; GPU training is not bit-reproducible, so a rerun gives different proposals.
