---
id: task-nuclear-calc-odd-spins
level: low
status: done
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

## Evidence

Scope as run: the task text says "the other anchor cores". The orchestrator narrowed it to the
⁵⁶Ni core, which M05 already builds. The ²⁰Ne…⁵²Fe cores are not α-closed spherical subshell
cores for A₀ ± 1 spins.

- **Replay** (`a02835f`): [odd-spins-replay.md](../nuclear/theory/results/odd-spins-replay.md).
  - M05 Stage 2A and Stage 3A/3B are reproduced exactly from the vendored 03af72a code.
  - The channel scan (ℓ ≤ 5, lowest particle root / highest hole root) gives 6/8 spins.
  - **¹⁷O and ¹⁷F come out 1/2⁺ instead of 5/2⁺.** The ¹⁷F inversion is not shown upstream:
    its 0d5/2 is unbound at +0.046, while 1s½ is bound at −1.010.
  - Hole p splittings are 4.0 / 4.2 MeV against 6.3 / 6.2. Bound roots are converged to
    ≤ 0.004 MeV.
  - Comparator: Woods–Saxon "Universal" (Dudek et al., PRC 26, 1712 (1982); values from
    Schwierz et al., arXiv:0709.3525 Table III), no refit, 8/8 spins. Implementation check:
    ²⁰⁸Pb RMS 0.36 / 0.44 against the published 0.37 / 0.43.
  - Feasibility: Stage 3A runs unchanged on the ⁵⁶Ni core. Our choices are n_occ, the 3A core
    energy, and the scan rule, with no new free numbers. ⁵⁵Co's energy was already exposed by
    the published Stage 3B line.
- **Prereg** (`26d4228`): [odd-spins-prereg.md](../nuclear/theory/results/odd-spins-prereg.md).
- **Run** (`f93fab3`): cake, 33 s wall, 1.6 GiB peak RSS.
- **Score** (`2ed5025`): [odd-spins-score.md](../nuclear/theory/results/odd-spins-score.md).
  - S 4/6 for both M05 and Universal. All four spins are right in both, and both miss the
    p3/2 < f5/2 < p1/2 ordering.
  - E1 7.10 against 1.10 MeV, E2 2.96 against 1.42 MeV.
  - **Verdict: no credit.** M05 overbinds the ⁵⁶Ni±1 spectrum by 6 to 8 MeV, and its f
    splitting is 11.9 / 10.5 MeV against 7.2 / 7.5.
- **Lockbox:** ⁵⁵Ni and ⁵⁶Ni (lockbox and holdout) entered the score, so the gap-loop README's
  lockbox-openings log needs an entry. That is for the orchestrator.
