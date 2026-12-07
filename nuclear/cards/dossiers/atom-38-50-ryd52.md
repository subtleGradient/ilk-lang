# atom-38-50-ryd52 — strontium-88 atom in a Rydberg state, n = 52

Draw 4 of [seed 20261222](../samples/draws-20261222.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 2.9e-6 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Strontium is a two-electron atom: one electron is excited to n = 52 while the other stays in 5s. Sr Rydberg states are used in optical-clock-based quantum simulators because the Sr⁺ core has its own optical transitions. The atom is about 143 nm across and bound by about 5 meV.**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Sr⁺(5s) core; our arithmetic)

Inputs are CODATA 2018 R∞ and the ⁸⁸Sr mass (87.9056125 u, AME2020).

| Quantity | Value |
|---|---|
| binding (high ℓ) | 🍎 40.58 cm⁻¹ = 5.03 meV |
| 52 → 53 transition (high ℓ) | 🍎 45.5 GHz |
| size scale n² a₀ | 🍎 143.1 nm |
| classical field-ionization threshold | 🍎 about 44 V/cm |

- **Reference energy:** Sr I ionization energy 🍌 5.69486745(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), refs L15350, L5644).
- **Singlet and triplet series:** these (5sns ¹S₀, 5sns ³S₁, …) have different quantum defects, and series perturbations by doubly excited states occur (general; values not looked up).

## Look away and look back

- **1 µs:** still n = 52.
- **1 ms:** decayed, mostly through blackbody-driven transfer and cascades. Lifetime order 100 µs at n ≈ 50 (scaling; not looked up).

## How to make one

From laser-cooled ⁸⁸Sr: 5s² ¹S₀ → 5s5p ³P₁ (689 nm) → 5sns ³S₁ (about 319 nm), or via the 461 nm singlet line (general). Siblings: [atom-38-50-e2](atom-38-50-e2.md).

## Measured properties

Blank for n = 52 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
