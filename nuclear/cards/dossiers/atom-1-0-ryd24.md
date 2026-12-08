# atom-1-0-ryd24 — hydrogen atom in a Rydberg state, n = 24

Draw 29 of [seed 20261239](../samples/draws-20261239.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 7.2e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is an exact bound eigenstate of hydrogen, 30.5 nm across and bound by 23.6 meV.**

## Numbers (🍎 Bohr/Schrödinger with reduced mass; our arithmetic)

Inputs are CODATA 2018 R∞ and the ¹H mass.

| Quantity | Value |
|---|---|
| binding R_H/n² | 🍎 190.412 cm⁻¹ = 23.61 meV |
| 25 → 24 (H24α) | 🍎 447.5 GHz |
| length scale n² a₀ | 🍎 30.5 nm |
| classical field-ionization threshold | 🍎 about 969 V/cm |

- **Reference energy:** H I ionization energy 🍊 13.598434599702(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), ref HDEL).
- **Siblings:** [n = 16](atom-1-0-ryd16.md), [n = 20](atom-1-0-ryd20.md), [n = 53](atom-1-0-ryd53.md).

## Measured properties

Blank for n = 24 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
