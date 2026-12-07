---
id: task-nuclear-cards-sampler
level: low
status: done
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

## Evidence (closeout, 2026-12-07)

**Sampling is paused by the user, not finished.** No new seed was drawn at closeout; the deck can
resume from seed 20261257 with `--no-repeat` (see [samples README](../nuclear/cards/samples/README.md)).

- **Deck:** 896 dossiers in `nuclear/cards/dossiers/`, from 51 seeds (20261206–20261256),
  909 logged draws (13 re-draws of existing cards, rounds 4 and 8). Strata: 550 existence,
  346 expensive.
- **Last batch (20261256):** all 30 draws have a dossier in the committed compact format
  (Observed? with verbatim FRIB/NUBASE source, states table with fruit, Theory, Sources;
  "why hard" section on every expensive-stratum draw). Spot-checked against the raw NUBASE2020
  file (²⁸⁹Fl, ⁹⁴Seᵐ, ²³⁵ᵐ²U): values match. Nothing had to be marked incomplete.
  New anomalies: [weird.md](../nuclear/cards/samples/weird.md) items 142–146.
- **Coverage** ([coverage.md](../nuclear/cards/samples/coverage.md)): every hand list fully drawn
  (22 exotic atoms, 12 antimatter, 12 hypernuclei, 24 anions, 8 cluster states, 4 metastable atoms,
  12 halos, 12 shape/isomer entries); all 9 Rydberg elements and all 6 ion charge classes covered.
  One region hole with non-zero weight: Z 9–20 far p-rich (0.1 % of nuclide weight); Z 0–8 far
  p-rich and Z ≥ 119 far n-rich are empty at 0.0 % weight.
- **Block-bond v2:** BB2-0, BB2-fit and v2 radius rows plus the preregistered verdict (`7d4878f`,
  fails all four criteria) attached to 703 existing dossiers' Theory sections. Numbers in the notes
  checked against [block-bond-v2.md](../nuclear/theory/results/block-bond-v2.md) (288.3, 303.8,
  27.6 vs 3.7, +486, +38.9 slope, +27 % / 1.26 fm / 907 radii; per-card α-conjugate ΔB match its
  table). A diff check confirmed only Theory sections changed. `theory_sections.py --check` is clean.
- **Commits:** 0d757cb (v2 theory sections), 626cab5 (batch 20261256, coverage, weird, README),
  plus this task closeout.
- **Deferred, not done:** the README template's "why hard" section is absent on some
  existence-drawn cards with specific tags (e.g. ²⁸⁹Fl). That matches earlier rounds' practice but
  not the README's literal rule. `nuclear/cards/site/` was not regenerated, because `build/` owns it.
