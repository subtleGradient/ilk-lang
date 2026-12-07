---
id: task-nuclear-calc-anchor-slater-prereg
level: low
status: in-progress
blocked_by: ["task-nuclear-calc-anchor-slater-replay", "task-nuclear-calc-anchor-slater-scale"]
---

# Preregister heavy closed-shell anchors (binding, radius, symmetry energy)

Run the Astra debate (`tools/gan`, effort xhigh, because this reopens chart-wide claims) on the
choice of targets (candidates: ⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd, ²⁰⁸Pb). Cover the
observables (B, r_ch, S₂ₙ for neighbours), the comparators (refit liquid drop, plus a
published Skyrme/Gogny/relativistic mean-field table from `nuclear/cards/data/`), the tolerances
and a cost budget. Freeze the calculator hash. Then run the scoring in a separate commit, after
the prereg commit.

Done when prereg and results are committed in that order with the debate's FINAL/DISSENT, and the
verdict says whether this route earns a chart-wide follow-up.

## Open choices to settle before freezing

The [replay](../nuclear/theory/results/anchor-slater.md) found two undefined ingredients (CHOICE
list there): the Σ seen by each pair and its order, and the spin–orbit normalisation. Use
Binyamin's answer on [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105) if one
arrives. Otherwise the debate picks one primary by principle (the most literal reading of NG and
#105), without consulting agreement with ¹⁶O/⁴⁰Ca/⁵⁶Ni. Other readings are frozen as labelled
variants and scored alongside, never swapped in after scoring. Report M05's missing variational
minimum as a known defect of the published route.

## Design frozen (2026-12-07)

Adopted the [heavy-anchor FINAL](../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md)
(Astra–Astra xhigh, three rounds, final audit with no blocking objections) as the frozen design.
In short:

- **Roster:** all eight anchors, plus four re-minimized auxiliaries.
- **Primary reading:** species-pair spectator mean, full quartic, κ = ½.
- **Variants:** five one-change variants, scored identically and never promoted.
- **Comparators:** Geant4 liquid drop (fixed and refit) and UNEDF0, with SLy4 alongside.
- **Panels:** mass ordering, absolute binding, S₂ₙ at ⁶⁸Ni/²⁰⁸Pb, mean neutron gain (Ca, Sn),
  charge radii, the Ca radius shift, and skins against CREX v2 / PREX v2.
- **Expectation:** the exposed ⁴⁰Ca bound (binding residual ≳ +71 MeV) means absolute binding
  and the Ca gain cannot both pass. The useful questions are neutron addition, radii and skins.
- **Still to freeze:** the implementation hash, after the scaling task passes the release gates
  (exchange fixtures, species-weight fixtures, intrinsic skins, two grids with the LS endpoint
  actually at 28 fm, and reproduction of the ⁴⁰Ca equal-width point). That hash must be
  committed before any reserved evaluation. I followed the synthesis; the audit's
  spin–orbit-endpoint check goes to the scaling worker.
