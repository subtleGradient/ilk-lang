# Heavy-anchor forecast: calculator freeze

Frozen by the orchestrator on 2026-12-07, in a commit of its own, **before any reserved anchor is
evaluated**.

- **Design:** [FINAL](../../../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md)
  (frozen in `c8f60de`).
- **Calculator:** `nuclear/theory/machines/anchor_slater.py`, sha256
  `01519bc97b9c4fa11283cddd8454bb1c8cbed96b3d7f57a59c3b947b5c5c51ba` (commit `8ab74f0`). All
  release gates pass in [gates-cake.json](anchor-slater-scale-work/gates-cake.json)
  (`all_pass: true`): exchange fixtures, species weights, intrinsic skins, two grids with R_LS
  14/28 fm, and the ⁴⁰Ca equal-width point to 5e-7 MeV.
- **Readings:** the primary reading plus five one-change variants, from `READINGS` in the frozen
  file. K = 0 (pure HO widths), per the design.
- **Still to freeze before running:** the forecast driver, occupations, controls and scorer.
  Their hashes go in a prereg commit that follows this one and precedes any reserved evaluation.
- **Known limitation, reported, not repaired:** radial convergence (K > 0) adds 0.2–13 MeV of
  binding on the validation cores ([scale results](anchor-slater-scale.md)). The frozen design
  scores K = 0 convergence only, not radial-model accuracy.
