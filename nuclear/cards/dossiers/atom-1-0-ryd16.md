# atom-1-0-ryd16 — hydrogen atom in a Rydberg state, n = 16

Draw 1 of [seed 20261233](../samples/draws-20261233.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 1.6e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A low Rydberg level of hydrogen, 13.5 nm across, bound by 53 meV; an exact eigenstate.**

## Numbers (🍎 hydrogenic model for high-ℓ states with a proton core; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 mass (1.00782503223 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 428.428 cm⁻¹ = 53.12 meV |
| n → n+1 transition (high ℓ) | 🍎 1466.6 GHz (H16α) |
| size scale n² a₀ | 🍎 13.5 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 4.9 kV/cm |

- **Corrections:** for hydrogen all ℓ are degenerate apart from fine structure, Lamb shift and hyperfine, which are small here.
- **Reference energy:** H I ionization energy 🍊 13.598434599702(12) eV, ref HDEL ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Look away and look back

- **1 µs:** still in the same n.
- **1 s:** decayed to the ground state by radiative cascade, with 300 K blackbody radiation redistributing population first ([Rydberg atoms](../notes/rydberg-atoms.md); no specific lifetime looked up).

## How to make one

Two-photon excitation of H atoms in a beam; radio recombination in H II regions. Siblings: [n = 20](atom-1-0-ryd20.md), [n = 53](atom-1-0-ryd53.md).

## Measured properties

Blank for this n (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
