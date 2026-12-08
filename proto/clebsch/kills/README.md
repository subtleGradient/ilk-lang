# The graveyard: invalidated and executed contestants

Permanent and public. One JSON per record, named `<id>.json`. **A record is never deleted or rewritten.** If one turns out to be wrong, add a new record or a note here that says so. **UNRATIFIED** (lane/continuum, 2026-12-08).

## Record fields

| Field | Meaning |
|---|---|
| `id` | `<date>-<contestant>`, the file stem |
| `contestant` | name, family, constants, strokes, plate |
| `commit` | the commit that holds the run and the code that produced it |
| `category` | `invalidated`: wrong destination, no shame. `failed-as-run` (added 2026-12-08): the run produced no prediction (no knot held in its box and budget); a fact about the run, not a theory kill. `cheating`: the pike (memorization, leaks, special cases). |
| `test` | the test that killed it |
| `evidence` | numbers, files and hashes |
| `rule` | the rule broken |
| `date` | when it was recorded |
| `signature` | behaviour: predicted B/A (keV, 3 significant figures) at the listed A; `null` where it predicted nothing |

**Resurrection check** (by hand for now). Flag a newcomer when it predicts at the same A as a record and every value is within 5% of the signature. An all-`null` signature identifies nothing, so match those records by constants and `commit`.

## Seed: the ζ×γ sweep

All 16 variants of [run 20261208-011151](../runs/20261208-011151.json) (commit `12836c6`, `3ad4a26` before the [history rewrite](../../../nuclear/decision-records/history-rewrite-2026-12-08-continuum.md)) are `invalidated`. None is `cheating`. Written by [`seed_zeta_gamma.py`](seed_zeta_gamma.py), which never overwrites a record.

| Variants | Why |
|---|---|
| 6 predict A = 2, 3, 4 | B/A RMS error 145,000–228,000 keV, against 5,097 keV for the [`null` plate](../print/plates/null.json) |
| 2 predict only some of them (`z0.08-g0`, `z0.08-g0.03`) | worse than `null` on the cells they predict; no steady state for the rest |
| 8 predict nothing (every γ = 0.3 and γ = 3) | no steady state of charge A within the run budget |

Each record also compares the run's own loss with its own null model. That is a different yardstick from the `null` plate: its null is the mean over A = 2–4 alone, and its loss mixes binding with charge radius.

## T₀₀ and the linear-E(A) test (2026-12-08)

Written by [`seed_runs.py`](seed_runs.py) from [`plates_runs.py`](../print/plates_runs.py)'s variants. The runs read no measured data, and neither do the records. The filter is the preregistered one: |Q − A| < 0.5, edge ≤ 0.01.

| Records | Category | Why |
|---|---|---|
| 15 `t00-*` (runs `114827`, `115344`, `115455`, `115957`; commit `19f8054`) | `failed-as-run` | No charge-1 knot held. Knots unwind through cavitated links: T₀₀ prices a cavitated cell at a finite 1/ζ, so the Lagrangian's cavitation wall is gone. |
| 6 `linea-*` at ζ = 0.04: L, det, SS × γ ∈ {0, 0.1} (commit `84fceb9`) | `invalidated` | E(A) ∝ A^p with p = 0.73–0.78, below the preregistered 0.98 |
| 8 `linea-*` T₀₀ (t1, t2), 2 AA, 6 at ζ = 0.16 (L, det, SS) | `failed-as-run` | No exponent: no charge-1 knot (T₀₀, AA), or only A = 1–2 held (ζ = 0.16, where the initial rule could not keep the start below cavitation) |

The test's preregistration is in the [linear-E(A) task](../../../.tasks/task-continuum-linear-ea-test.md). The L records at ζ = 0.04 cover the same theory as the plate `amt-z0.04-g0`, which has no record of its own; `linea-z0.04-g0` is its rerun in the test's batch.

## What these kills do not show

- **"No steady state" is a fact about the run, not proof about the theory.** The rejected configurations (listed per record) either returned NaN or touched the box (`edge` > 0.01). The NaN seeds match a known defect in the "several separate knots" initial rule. A knot that touches the box may only need a larger one. Those variants are dead as run; a bigger box or a fixed initial rule would make a new entry, judged on arrival.
- The 72³ plate `amt-z0.04-g0` ([run 20261208-011343](../runs/20261208-011343.json)) has no record here. This seed covers the sweep only.
- **Lockbox look.** A = 2 and A = 4 are judge-v0 A-axis lockbox cells. The sweep was scored against them before the judge was frozen, and these records read them again (2026-12-08).
