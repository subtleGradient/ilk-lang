# exotic-muonium — muonium (μ⁺ e⁻)

Draw 1 of [seed 20261228](../samples/draws-20261228.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 7.2e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Muonium is a hydrogen-like atom with an antimuon as its nucleus: a pure-lepton system with no hadronic structure, so its hyperfine splitting and 1S–2S interval test QED cleanly and give the muon mass. It lives 2.2 µs, as long as the μ⁺.**

## Observed

Hughes et al., "Formation of Muonium and Observation of its Larmor Precession" ([PRL 5, 63 (1960)](https://doi.org/10.1103/PhysRevLett.5.63)).

## Measured

- **Ground-state hyperfine interval:** Δν = 🍌 4 463 302 765(53) Hz (12 ppb). Liu et al. at LAMPF also obtained μ_μ/μ_p = 3.18334513(39) (120 ppb) ([PRL 82, 711 (1999)](https://doi.org/10.1103/PhysRevLett.82.711)).
- **1S–2S interval:** 🍌 2 455 528 941.0(9.8) MHz, by Doppler-free two-photon spectroscopy. It gives m_μ/m_e = 206.768 38(17) and a muon–electron charge ratio of −1 − 1.1(2.1) × 10⁻⁹ (Meyer et al., [PRL 84, 1136 (2000)](https://doi.org/10.1103/PhysRevLett.84.1136)). An iodine-reference recalibration gives a refined Mu–D isotope shift of 11 203 464.9(9.2)(4.0) MHz (Fan et al., [PRA 89, 032513 (2014)](https://doi.org/10.1103/PhysRevA.89.032513)).
- **Binding energy:** 🍎 13.540 eV (Bohr with reduced mass; our arithmetic).

## Look away and look back

- **2.2 µs:** τ_μ = 🍌 2.1969811(22) µs ([PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)). The μ⁺ decays to e⁺ ν_e ν̄_μ, leaving a free electron and a positron.

## How to make one

Stop μ⁺ in SiO₂ powder or aerogel, or in a noble gas. A large fraction captures an electron. Current work (MuSEUM at J-PARC, Mu-MASS at PSI) aims to improve both intervals (general).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| HFS | 🍌 4 463 302 765(53) Hz | Liu et al. 1999 |
| 1S–2S | 🍌 2 455 528 941.0(9.8) MHz | Meyer et al. 2000 |

See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

V.W. Hughes et al., PRL 5, 63 (1960); W. Liu et al., PRL 82, 711 (1999); V. Meyer et al., PRL 84, 1136 (2000); I. Fan et al., PRA 89, 032513 (2014); PDG 2026.
