# exotic-true-muonium — true muonium (μ⁺μ⁻)

Draw 3 of [seed 20261230](../samples/draws-20261230.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 3.7e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not yet observed. It is the most compact pure-QED atom after tauonium, bound by 1.4 keV and about 500 fm across. Para-true-muonium annihilates in 0.6 ps, millions of times faster than the muon decays, so it is a clean QED atom. A 2025 study says Belle II's existing data could already show it.**

## Theoretically possible?

Yes. 🍎 Leading-order QED values, Bohr model with μ = m_μ/2 (our arithmetic, m_μ = 105.6584 MeV):

| Quantity | Value |
|---|---|
| 1S binding α² m_μ/4 | 🍎 1.407 keV |
| Bohr radius 2ħ/(α m_μ c) | 🍎 512 fm |
| para ¹S₀ → γγ width α⁵ m_μ/2 | 🍎 1.09 meV, so τ ≈ 0.60 ps |

- **Muon lifetime:** τ_μ = 🍌 2.1969811(22) µs ([PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)), 3.6 × 10⁶ times longer than the para annihilation time (our arithmetic).

## Observed?

- **Not yet.** Brodsky & Lebed called it "the heaviest, but also the most compact pure QED systems" alongside true tauonium, and showed that "production and study of true muonium is possible at modern electron-positron colliders" ([PRL 102, 213401 (2009)](https://doi.org/10.1103/PhysRevLett.102.213401)).
- **Belle II feasibility (2025):** the para state, produced by photon–photon fusion and decaying to γγ, "can be observed at a discovery level of significance in the dataset already collected by the Belle-II experiment at the Υ(4S) peak, with certain assumptions on systematic uncertainties" ([PRD 111, 112002 (2025)](https://inspirehep.net/search?p=t%20%22Feasibility%20study%20of%20true%20muonium%20observation%22)). Compare [tauonium](exotic-tauonium.md).

## Look away and look back

- **~1 ps:** para gone into γγ. Ortho (³S₁) annihilates through a virtual photon to e⁺e⁻ (general).

## Measured properties

All blank.

See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

S.J. Brodsky & R.F. Lebed, PRL 102, 213401 (2009); Belle II feasibility study, PRD 111, 112002 (2025); PDG 2026.
