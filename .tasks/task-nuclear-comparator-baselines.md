---
id: task-nuclear-comparator-baselines
level: low
status: done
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

## Evidence

- `26b9b79`: [tables, reproduction commands, sources and published spot checks](../nuclear/cards/data/comparators/README.md).
  The tables contain 642 α parents; 499 Woods–Saxon roots for 44 neighbors of 11 cores;
  3,555 liquid-drop mass rows; and 1,824 β ground endpoints plus 18,019 ENSDF branches.
- Liquid-drop replay matches the [original RMSs](../nuclear/theory/results/block-bond-metrics.json)
  to within 0.0000001 MeV on the 2,548 reference masses: 14.60982 MeV fixed and 3.65327 MeV
  cross-fold. On `A > 40`, 15.15958 MeV fixed and 54.93933 MeV for the light-trained refit.
- The Woods–Saxon script ran on `tosh` via `tools/ilk-remote --lane comparators --no-merge --rm`
  with the shared Python environment: 12.217 s wall, 53,304 KiB peak RSS. The lane was cleaned.
  The NumPy eigenvalue solver agreed with SciPy within 2.44×10⁻⁹ on the validation matrices.
- Ran the α, mass and β builders twice on `gold` (Python 3.12, NumPy 2.5.5, pinned ENSDF ZIPs via
  `--ensdf-dir`): byte-identical outputs. First-pass wall times 0.167/0.036/4.958 s respectively;
  93,200 KiB peak RSS across the builders. β quadrature 96→192 nodes changed the branch table by
  at most 4.98×10⁻⁹ relative including CSV rounding; seven independent SciPy integrations
  agreed within 3.23×10⁻¹² relative.
- `git diff --cached --check` and `tools/markdown-links --check` passed on the task paths.
