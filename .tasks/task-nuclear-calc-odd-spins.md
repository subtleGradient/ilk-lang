---
id: task-nuclear-calc-odd-spins
level: low
status: in-progress
blocked_by: ["task-nuclear-calc-anchor-slater-replay"]
---

# Odd-A ground-state spins at anchor ± 1 from h_rel roots

Per [#108](https://github.com/lilalittle/asymmetric-tensor/issues/108): spins come from M05
Stage 3A h_rel(μ±) radial roots over the Pauli-orthonormalized core density. Replay ⁴¹Ca and ³⁹K,
plus ¹⁵N, ¹⁷O and ¹⁷F (all exposed upstream), then preregister the A₀ ± 1 neighbours of the other
anchor cores not yet computed. Comparator: a published Woods–Saxon parameter set with no refit.
Conventional models get these spins cheaply, so the model gains credit only from also getting
energies and spin–orbit splittings right. Report raw inversions as residuals (as he asks).

Done when replay and prereg results are committed in order, with the verdict.
