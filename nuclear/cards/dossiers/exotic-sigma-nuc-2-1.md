# exotic-sigma-nuc-2-1 — ⁴ΣHe (three nucleons + a Σ hyperon)

Draw 1 of [seed 20261226](../samples/draws-20261226.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 1.3e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is the only established Σ hypernucleus: bound by about 4 MeV, but 7 MeV wide, because the Σ converts to a Λ on a nucleon (ΣN → ΛN) almost immediately.**

## Observed

- **First report:** in ⁴He(stopped K⁻, π⁻), per the 1998 abstract. It is commonly attributed to Hayano et al. 1989 at KEK; that paper was not retrieved.
- **Confirmation:** BNL AGS ⁴He(K⁻, π⁻) at 600 MeV/c, θ = 4°, "a clear peak below the Σ⁺-production threshold". No such peak appears in (K⁻, π⁺), which isolates the isospin T = 1/2 channel (Nagae et al., [PRL 80, 1605 (1998)](https://doi.org/10.1103/PhysRevLett.80.1605)).
  - binding energy 🍌 4.4 ± 0.3 (stat) ± 1 (syst) MeV
  - width 🍌 7.0 ± 0.7 (stat) (+1.2 −0.0) (syst) MeV

## Look away and look back

- **~10⁻²² s** (from Γ ≈ 7 MeV; our arithmetic ħ/Γ = 9.4 × 10⁻²³ s): ΣN → ΛN conversion releases about 80 MeV (Σ–Λ mass difference, general), and the system breaks up into Λ + nucleons. The Λ then decays weakly (Λ τ = 🍌 2.617(10) × 10⁻¹⁰ s ([PDG 2026](https://pdgapi.lbl.gov/summaries/S018T))).

## Why theory finds this hard (not tagged expensive)

Σ–nucleus potentials are repulsive on average, which is why heavier Σ hypernuclei are absent. ⁴ΣHe binds only through a strong isospin dependence (Lane term) of the ΣN force in the T = 1/2 channel. Pandey et al. 2022 report a possible ΣNN state ([nnΛ card](exotic-lambda-nuc-0-2.md)) ([hypernuclei](../notes/hypernuclei.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| B | 🍌 4.4 ± 0.3 ± 1 MeV | Nagae et al. 1998 |
| Γ | 🍌 7.0 ± 0.7 (+1.2 −0.0) MeV | Nagae et al. 1998 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

T. Nagae et al., PRL 80, 1605 (1998); PDG 2026.
