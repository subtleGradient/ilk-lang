---
id: task-nuclear-comparator-baselines
level: low
status: in-progress
blocked_by: []
---

# Chart-wide conventional comparator tables, built once and reused by every test

Each test so far rebuilt its own comparator. Build them once, under
[`nuclear/cards/data/comparators/`](../nuclear/cards/data/comparators/), with sources and a README:

- α-decay half-lives: Viola–Seaborg (a cited parameter set) and Royer, for every α emitter with
  measured Q_α (AME2020) and T½ (NUBASE2020)
- spherical Woods–Saxon single-particle levels (Universal set, Dudek et al. 1982, reusing
  `nuclear/theory/machines/odd_spins*.py`) for the closed-shell ± 1 neighbours across the chart
- liquid-drop masses: one fixed published parameter set, plus our refit; the existing rms
  numbers must reproduce
- β-decay phase-space f-values (allowed, Fermi function) for measured β⁻ and β⁺ decays, so that
  log ft or a matrix element plus f gives T½

Each table records its parameter source and has a reproducing script (stdlib + numpy). Don't
score any theory against them here.

Done when the tables, scripts and README are committed, and spot checks against published
numbers are recorded.
