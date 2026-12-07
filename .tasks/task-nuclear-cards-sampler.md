---
id: task-nuclear-cards-sampler
level: low
status: in-progress
blocked_by: []
---

# Weighted random sampler and deep dossiers

A reproducible sampler over patterns (nuclei, atoms/ions, antimatter, exotic
atoms, excited states), biased toward the least unlikely, plus a dossier per
draw: observations, searches, theoretical possibility, what you'd find a
nanosecond later, how to make one. Done when the sampler is committed and the
first batch of dossiers is written with sources.

## Evidence (batches 1–2)

`nuclear/cards/samples/sample.py` (stdlib, seeded; 60% existence / 40% expensive stratum),
seeds 20261206 (16 draws) and 20261207 (10 draws), 26 dossiers in `nuclear/cards/dossiers/`,
anomalies in `samples/weird.md` (e.g. 280Ds NUBASE 25(20) ms vs 2021 event at 518 µs; 273Hs
ENSDF branches sum to 112.5%; 16 NUBASE `non-exist` rows now rejected). Web search returned
HTTP 402 all session; research used IAEA Live Chart, NUBASE/AME, FRIB, INSPIRE, arXiv, PDG, NIST.
Task stays in progress: sampling continues.

## Closeout order (2026-12-07)

The user paused dataset growth: no new seeds. Finish only the open batch
(`samples/draws-20261256.csv`), attach the block-bond v2 verdict already written into existing
dossiers, update coverage, commit, and close. Anything else is deferred, not done.
