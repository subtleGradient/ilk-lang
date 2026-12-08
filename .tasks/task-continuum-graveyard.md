---
id: task-continuum-graveyard
level: low
status: pending
blocked_by: ["task-continuum-judge-v0"]
---

# The graveyard: a permanent registry of invalidated and executed contestants

Create `proto/clebsch/kills/`: one JSON per record, never deleted, documented in `kills/README.md`. Each record holds:
- `id`, `contestant`, `commit`;
- `category`: `invalidated` (wrong destination) or `cheating` (the pike);
- `test`, `evidence`, `rule`, `date`, `signature`.

Seed it with the ζ×γ sweep variants (commit `3ad4a26`, run `20261208-011151.json`). Each is `invalidated` as worse than the null model on A = 2–4 binding, with its loss against the null's from that run's own score. Variants that produced no steady state get the evidence "no steady state of charge A within the run budget".

## Evidence
