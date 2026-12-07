# atom-55-78-ryd49 — caesium-133 atom in a Rydberg state, n = 49

Draw 5 of [seed 20261233](../samples/draws-20261233.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 5.1e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A Cs Rydberg level in the range used for microwave electrometry and Rydberg quantum optics (general). It is 127 nm across and bound by 5.7 meV (high ℓ).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Cs⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 mass (132.905451961 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 45.705 cm⁻¹ = 5.667 meV |
| n → n+1 transition (high ℓ) | 🍎 54.3 GHz |
| size scale n² a₀ | 🍎 127.1 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 56 V/cm |

- **Low ℓ:** Cs ns/np/nd series have large quantum defects (s ≈ 4.05, general; not looked up).
- **Reference energy:** Cs I ionization energy 🍌 3.89390572743(17) eV, ref L19479 ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Look away and look back

- **1 µs:** still in the same n.
- **1 s:** decayed to the ground state by radiative cascade, with 300 K blackbody radiation redistributing population first ([Rydberg atoms](../notes/rydberg-atoms.md); no specific lifetime looked up).

## How to make one

Two- or three-photon excitation from laser-cooled or thermal Cs vapour (6s → 6p → nd). Siblings: [Cs⁻](ion-55-78-qm1.md) (same element).

## Measured properties

Blank for this n (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
