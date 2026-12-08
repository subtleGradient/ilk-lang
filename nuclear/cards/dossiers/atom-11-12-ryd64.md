# atom-11-12-ryd64 — sodium-23 atom in a Rydberg state, n = 64

Draw 3 of [seed 20261233](../samples/draws-20261233.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 2.3e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A high Rydberg level of sodium, 217 nm across and bound by only 3.3 meV, about 1/8 of kT at room temperature, so blackbody radiation strongly couples it to neighbouring levels.**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Na⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 mass (22.989769282 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 26.791 cm⁻¹ = 3.322 meV |
| n → n+1 transition (high ℓ) | 🍎 24.5 GHz |
| size scale n² a₀ | 🍎 216.8 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 19 V/cm |

- **Low ℓ:** the Na ns and np series have sizeable quantum defects (not looked up).
- **Reference energy:** Na I ionization energy 🍌 5.13907696(25) eV, refs L10921, L9648 ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Look away and look back

- **1 µs:** still in the same n.
- **1 s:** decayed to the ground state by radiative cascade, with 300 K blackbody radiation redistributing population first ([Rydberg atoms](../notes/rydberg-atoms.md); no specific lifetime looked up).

## How to make one

Stepwise laser excitation 3s → 3p → nd/ns in a beam or MOT. Siblings: [n = 20](atom-11-12-ryd20.md).

## Measured properties

Blank for this n (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
