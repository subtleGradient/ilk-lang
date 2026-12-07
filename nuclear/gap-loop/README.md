# Gap loop: calculate the zoo, find gaps, fix, recalculate

The user's proposal (2026-12-07): compute everything we can for the card zoo, measure the gaps,
guess causes, make the smallest code fix that closes them, find the theory change that implies
that fix, then recalculate everything. Repeat. The rules below keep it from turning into curve
fitting.

## Rules

1. **Frozen split.** [`holdout.py`](holdout.py) puts about 20% of cards in the holdout, keyed on
   card ID. Its rule was committed before any loop fix. Fixes are chosen by looking at **dev**
   cards only. Look at the holdout only at a lap's end, once per lap, with the lap's fixes already
   committed. Earlier models (block-bond, cluster-rotor and others) saw residuals for every card,
   so the holdout guards against *future* tuning only. Post-2020 measurements and never-computed
   observables are a stronger test.
2. **Second observable.** A fix aimed at one observable (say masses) must be checked on another it
   wasn't aimed at (radii, separation energies, levels, moments). A fix that helps only its target
   is a fit.
3. **Baseline gap, not zero.** Report each gap beside a conventional model's gap on the same
   cards (liquid drop, the published tables in `cards/data/models/`). If the conventional model
   misses by just as much, the gap is a measurement or scope problem, not a theory clue.
4. **Price every fix.** Record how many free numbers each fix adds, and whether it touches the
   published theory, a gap-fill of ours, or only numerics (box size, mesh, basis). Numerical fixes
   come first and cost nothing. They aren't physics.
5. **Theory lift.** Before recalculating, write the code fix as a change to an equation, with its
   motivation from the continuum picture and its limits (low density, high density, A → 1). Label
   it ours. If the only motivation is "it closes the gap", record it as fitted.
6. **Ledger.** Each lap commits: gaps before (dev), the hypotheses, the fix, its price, gaps after
   (dev), then the holdout and second-observable scores in a separate later commit.

## The goal: prediction on unseen samples

The user's framing (2026-12-07): treat this like training a model, where theory and code changes
are the weights. The goal is predictive value on unseen samples, not a good-looking fit. In
model-training terms:

| Training | Here |
|---|---|
| training set | **dev** cards ([`holdout.py`](holdout.py) says dev and [`lockbox.py`](lockbox.py) does not list them) |
| validation set (once per lap) | **holdout**: random ~20%. Tests *interpolation* only. |
| test set, opened rarely | **lockbox**: 726 cards at the measured edges (2 most n-rich and 2 most p-rich measured nuclides per Z, plus all post-2020 cards). Tests *extrapolation*. Open at most once every three laps, and log every opening here. List sha256 prefix `60332998bfeaf87b` at commit time. |
| deployment | **forecasts**: committed, timestamped predictions for things not yet measured (nuclides beyond the edge, unplaced levels, gamma branches). Scored when someone measures them. This is the only fully unseen test. |
| weights | theory equations, gap-fill choices, code |
| parameter count / regularization | free numbers each fix adds; prefer the fix with the best validation gain per added number |
| leakage | a fix motivated by a holdout or lockbox card; a measured value used as an input |
| early stopping | stop a line of fixes when validation stops improving, even if dev still does |

The lockbox has the same limitation as the holdout: earlier models already showed residuals there.
It guards only future tuning.

### Lockbox openings

1. 2026-12-07, [odd-spins forecast](../theory/results/odd-spins-prereg.md) (prereg `26d4228`, score `2ed5025`): ⁵⁵Ni and ⁵⁶Ni measured S_n/S_p entered a **preregistered forecast score** of M05 Stage 3A. This was scoring a frozen model, not choosing a fix. Nothing from it may motivate a gap-loop fix. The replay also touched exposed upstream cards (³⁹Ca and ⁴⁰Ca holdout, ⁴¹Sc lockbox).
2. 2026-12-07, [chart-wide α forecast](../theory/results/alpha-chartwide.md) (prereg `c9ce0e2`, run `95e3f69`): 108 lockbox cards entered the frozen M05 Stage 4A forecast with evaluated Qα inputs, and 105 had numeric evaluated α partial half-lives entering the score. [Score and overlapping IDs](../theory/results/alpha-chartwide-score.json); no fixes were chosen.

## Prerequisite

The loop can only work on cards some calculator covers. Today that is the light nuclei, A ≤ 4
few-body results, the H- and He-like atoms and the failed chart-wide block-bond models. Coverage
of the rest comes from the anchor-core route
([`task-nuclear-calc-anchor-slater-replay`](../../.tasks/task-nuclear-calc-anchor-slater-replay.md)).
Lap 1 therefore uses existing gaps:

- ³H/³He too extended ([form factor](../theory/results/trinucleon-ff.md))
- M05's thresholds box-limited ([crossing](../theory/results/m05-crossing.md))
- block-bond binding and radii ([v2](../theory/results/block-bond-v2.md))
- odd-A moments ([moments](../theory/results/odd-block-moment.md))
