# The graveyard: invalidated and executed contestants

Permanent and public. One JSON per record, named `<id>.json`. **A record is never deleted or rewritten.** If one turns out to be wrong, add a new record or a note here that says so. **UNRATIFIED** (lane/continuum, 2026-12-08).

## Record fields

| Field | Meaning |
|---|---|
| `id` | `<date>-<contestant>`, the file stem |
| `contestant` | name, family, constants, strokes, plate |
| `commit` | the commit that holds the run and the code that produced it |
| `category` | `invalidated`: wrong destination, no shame. `cheating`: the pike (memorization, leaks, special cases). |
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

## What these kills do not show

- **"No steady state" is a fact about the run, not proof about the theory.** The rejected configurations (listed per record) either returned NaN or touched the box (`edge` > 0.01). The NaN seeds match a known defect in the "several separate knots" initial rule. A knot that touches the box may only need a larger one. Those variants are dead as run; a bigger box or a fixed initial rule would make a new entry, judged on arrival.
- The 72³ plate `amt-z0.04-g0` ([run 20261208-011343](../runs/20261208-011343.json)) has no record here. This seed covers the sweep only.
- **Lockbox look.** A = 2 and A = 4 are judge-v0 A-axis lockbox cells. The sweep was scored against them before the judge was frozen, and these records read them again (2026-12-08).
