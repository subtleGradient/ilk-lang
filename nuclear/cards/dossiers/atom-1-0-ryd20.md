# atom-1-0-ryd20 — hydrogen atom in a Rydberg state, n = 20

Draw 2 of [seed 20261224](../samples/draws-20261224.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 3.8e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is an exact bound eigenstate of hydrogen, 21 nm across and bound by 34 meV. Hydrogen at n ≈ 20 is the regime of Rydberg–Stark deceleration, and of the H nα radio recombination lines near 760 GHz from ionized gas.**

## Numbers (🍎 Bohr/Schrödinger with reduced mass; our arithmetic)

Inputs are CODATA 2018 R∞ and the ¹H mass.

| Quantity | Value |
|---|---|
| binding R_H/n² | 🍎 274.194 cm⁻¹ = 34.00 meV |
| 21 → 20 (H20α) | 🍎 764.2 GHz |
| length scale n² a₀ | 🍎 21.2 nm |
| classical field-ionization threshold | 🍎 about 2.0 kV/cm |

- **Corrections not included:** fine structure, Lamb shift and hyperfine. They are small at this n.
- **Reference energy:** H I ionization energy 🍊 13.598434599702(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), ref HDEL).

## Look away and look back

- **ns:** still n = 20.
- **ms:** decayed. Low-ℓ states live µs, circular states (ℓ = 19) much longer, and blackbody radiation shortens both ([Rydberg atoms](../notes/rydberg-atoms.md)).

## How to make one

Two-photon VUV + UV excitation of H atoms in a molecular beam, e.g. by the Merkt group (see the sibling card [atom-1-0-ryd53](atom-1-0-ryd53.md)). In space it forms by recombination in H II regions.

## Measured properties

Blank for n = 20 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
