# exotic-xi-nuc-7-7 — Ξ⁻ bound to ¹⁴N (the "KISO" event)

Draw 2 of [seed 20261214](../samples/draws-20261214.csv) · stratum `existence` · category `hypernucleus` · p(draw) ≈ 5.5e-3 (hole-boosted, B = 4)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, on the evidence of one uniquely identified emulsion event (2015). It was the first evidence of a *deeply bound* Ξ⁻–nucleus state: B_Ξ = 4.38 ± 0.25 MeV if both products came out in their ground states.**

## Observed?

Nakazawa et al. (KEK-PS E373, nuclear emulsion) observed "a deeply bound state of the Ξ⁻–¹⁴N system that decayed into twin single-hypernuclei". The process is "uniquely identified" as Ξ⁻ + ¹⁴N → ¹⁰ΛBe + ⁵ΛHe ([PTEP 2015, 033D02](https://doi.org/10.1093/ptep/ptv008)). Their numbers:
- B_Ξ⁻ = 🍌 4.38 ± 0.25 MeV, "significantly larger than that of the Ξ⁻–¹⁴N 3D atomic state (0.17 MeV)"
- the result assumes both hypernuclei were emitted in their ground states
- if ¹⁰ΛBe was produced excited, B_Ξ decreases by that excitation energy; model calculations predict two bound excited states

## Theoretically possible?

Yes. The event constrains the ΞN interaction, which is "attractive" if B_Ξ is as large as measured (our reading of the abstract). The 0.17 MeV figure is the purely Coulomb (atomic) 3D binding, quoted in the paper as a 🍎 atomic calculation.

## Look away and look back

- **10⁻²³–10⁻²² s scale:** in the event, Ξ⁻p → ΛΛ conversion inside the nucleus (strong interaction) produced two separate Λ hypernuclei. The timescale is our order-of-magnitude estimate.
- **~10⁻¹⁰ s:** each hypernucleus decays weakly; the Λ lifetime is 🍌 2.617(10) × 10⁻¹⁰ s ([PDG 2026](https://pdgapi.lbl.gov/summaries/S018T)).
- **1 s:** ordinary light nuclei (Be, He, Li isotopes), nucleons and leptons.

## How to make one

(K⁻,K⁺) reactions on a target make Ξ⁻ hyperons, which are stopped in nuclear emulsion. Capture at rest on emulsion nuclei (C, N, O) occasionally forms bound Ξ⁻ states. J-PARC E07 continues this programme ([Ekawa et al., PTEP 2019, 021D02](https://doi.org/10.1093/ptep/pty149)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| B_Ξ⁻ (both products in ground states) | 🍌 4.38 ± 0.25 MeV | Nakazawa et al. 2015 |
| atomic 3D binding (reference) | 🍎 0.17 MeV (Coulomb calculation quoted in the paper) | Nakazawa et al. 2015 |
| number of events | 1 | Nakazawa et al. 2015 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The S = −2 baryon–baryon interaction (ΞN, with ΞN–ΛΛ coupling) is constrained by only a handful of emulsion events. Lattice QCD (HAL QCD) and chiral EFT predictions have large uncertainties. Interpreting even this one event depends on unknown excitation energies of the products ([hypernuclei](../notes/hypernuclei.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

K. Nakazawa et al., PTEP 2015, 033D02; H. Ekawa et al., PTEP 2019, 021D02; PDG 2026.
