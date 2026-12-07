# atom-38-50-ryd29 — strontium-88 atom in a Rydberg state, n = 29

Draw 3 of [seed 20261234](../samples/draws-20261234.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 1.8e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is a mid-range Rydberg level of ⁸⁸Sr, 44 nm across and bound by about 16 meV (high ℓ).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Sr⁺(5s) core; our arithmetic)

Inputs are CODATA 2018 R∞ and the ⁸⁸Sr mass (87.9056125 u, AME2020).

| Quantity | Value |
|---|---|
| binding (high ℓ) | 🍎 130.48 cm⁻¹ = 16.18 meV |
| 29 → 30 transition (high ℓ) | 🍎 256.4 GHz |
| size scale n² a₀ | 🍎 44.5 nm |
| classical field-ionization threshold | 🍎 about 454 V/cm |

- **Reference energy:** Sr I ionization energy 🍌 5.69486745(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), refs L15350, L5644).
- **Low ℓ:** singlet and triplet series have different quantum defects (not looked up).

## Look away and look back

- **µs:** still n = 29.
- **ms:** decayed by cascade ([Rydberg atoms](../notes/rydberg-atoms.md)).

## How to make one

From laser-cooled ⁸⁸Sr via 689 nm (5s5p ³P₁) and a UV step to 5sns ³S₁. Siblings: [n = 12](atom-38-50-ryd12.md), [n = 52](atom-38-50-ryd52.md).

## Measured properties

Blank for n = 29 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
