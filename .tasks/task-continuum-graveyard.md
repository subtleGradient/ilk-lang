---
id: task-continuum-graveyard
level: low
status: done
blocked_by: ["task-continuum-judge-v0"]
---

# The graveyard: a permanent registry of invalidated and executed contestants

Create `proto/clebsch/kills/`: one JSON per record, never deleted, documented in `kills/README.md`. Each record holds:
- `id`, `contestant`, `commit`;
- `category`: `invalidated` (wrong destination) or `cheating` (the pike);
- `test`, `evidence`, `rule`, `date`, `signature`.

Seed it with the ζ×γ sweep variants (commit `3ad4a26`, run `20261208-011151.json`). Each is `invalidated` as worse than the null model on A = 2–4 binding, with its loss against the null's from that run's own score. Variants that produced no steady state get the evidence "no steady state of charge A within the run budget".

## Evidence

- **Commit `f269317`.** [`kills/README.md`](../proto/clebsch/kills/README.md), 16 records, and [`seed_zeta_gamma.py`](../proto/clebsch/kills/seed_zeta_gamma.py), which never overwrites a record (a second run kept all of them).
- **All 16 variants are `invalidated`.** By the run's own score, losses are 2.46–5.0 against its null's 0.6596. Against the `null` baseline plate (commit `63f763d`, sha256 `c1e310c4…5d32`), the 6 with A = 2–4 have a B/A RMS error of 145,286–228,084 keV against 5,097 keV. `z0.08-g0` and `z0.08-g0.03` are also worse on the cells they predict. The script asserts both comparisons.
- **8 variants produced no steady state** and carry that evidence. Their configurations were rejected as NaN or as touching the box (`edge` > 0.01), listed per record. This shows they failed as run, not that the theory cannot hold a knot at those constants.
- **Differs from the task text:** the commit is recorded as `12836c6`. `3ad4a26` is its hash before the history rewrite and is kept in each record.
- **Lockbox look:** the comparison reads A = 2 and A = 4, which are A-axis lockbox cells.
