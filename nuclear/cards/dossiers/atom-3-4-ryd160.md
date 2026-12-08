# atom-3-4-ryd160 — lithium-7 atom in a Rydberg state, n = 160

Draw 1 of [seed 20261249](../samples/draws-20261249.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 2.5e-6 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists in principle. This is the deck's first lithium Rydberg card, filling a long-standing hole. At n = 160 the atom is 1.35 µm across and bound by only 0.53 meV; a field of about 0.5 V/cm ionizes it.**

## Numbers (🍎 hydrogenic model for high-ℓ states; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 atomic mass.

| Quantity | Value |
|---|---|
| binding (high ℓ) | 🍎 4.2863 cm⁻¹ = 0.5314 meV |
| n → n+1 transition (high ℓ) | 🍎 1.591 GHz |
| size scale n² a₀ | 🍎 1354.7 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 0.49 V/cm |

- **Reference energy:** Li I ionization energy 🍌 5.391714996(22) eV, ref L12261 ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)). Mass of ⁷Li 7.016003434 u (AME2020).

## Measured properties

Blank for this n (not looked up).

- **Low ℓ:** Li ns/np have small quantum defects compared with Rb (general, values not looked up).
- **Siblings:** none yet for Li.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD (ref L12261).
