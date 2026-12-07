# Which heavy closed-shell forecast should the anchor-Slater calculator freeze, and how is it scored?

**Decision needed:** a preregistration design for
[task-nuclear-calc-anchor-slater-prereg](../../.tasks/task-nuclear-calc-anchor-slater-prereg.md).
The design is frozen before any reserved nucleus is computed. The code hash comes later, from the
scaling task.

**The calculator:**

- **What it is:** our implementation of Binyamin's #105 heavy-nucleus recipe, documented in
  [anchor-slater results](../theory/results/anchor-slater.md). Per species, a spherical HO
  Slater determinant with exact direct and exchange traces, `poly[ch](Σ)` from `STEP12_BANK_B85`,
  anti-screened Coulomb and V_LS, minimised over (b_p, b_n). It has no shape choice, which is
  why it can forecast where M05 can't.
- **Validated:** against M05's operators, ⁴He within 1.2 keV.
- **Results so far:** ¹⁶O −132.6, ⁴⁰Ca −414.3, ⁵⁶Ni −580.3 MeV, against converged M05 values of
  about −138/−141, −288/−299 and −515/−537.
- **Two choices the source leaves undefined:**
  1. the Σ each pair sees, and the expansion order: on ⁴⁰Ca, −122, −272 or −327 MeV depending on
     the reading
  2. the spin–orbit normalisation in the core's own energy: about ±50 MeV on ⁵⁶Ni

  Binyamin has been asked on #105; there is no answer yet.

**Reserved (unseen) nuclei:** ⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd, ²⁰⁸Pb. Some are in the
gap-loop lockbox; check with `nuclear/gap-loop/lockbox.py`.

**The prior.** The heavy forecast will probably miss binding badly. The light cores already
differ from M05 by tens of MeV, and the open choices move results by 50–200 MeV. Radii and
neutron skins, and *differences* such as S₂ₙ, the ⁴⁸Ca–⁴⁰Ca shift and the ²⁰⁸Pb skin, may be
more informative than absolute binding. The symmetry-energy claim (J ≈ 32–38 MeV from the A=2
bank, #105) is the distinctive physics claim and needs N ≠ Z anchors.

**Constraints:**

- Follow the [gap-loop](../gap-loop/README.md) and [calculator gates](../decision-records/calculator-planning-gates.md) rules.
- Choose the open choices by principle, the most literal reading of NG and #105, *without*
  consulting light-core agreement. Other readings become labelled variants, scored alongside and
  never swapped in after scoring.
- Comparators: a liquid drop (fixed and refit), plus at least one published microscopic table
  (Skyrme/Gogny/RMF) from `nuclear/cards/data/models/`.
- Cost: cake or tosh at ≤ 8 GiB per evaluation.

**The answer must contain:**

- the target list and the observables (with measurement sources and uncertainty)
- the primary reading of each open choice, with its justification, and the variants
- the comparators
- the numeric pass/fail rules per observable, including what a "useful even if wrong in absolute
  terms" result would be
- what to report for each nucleus, and the stop rule

