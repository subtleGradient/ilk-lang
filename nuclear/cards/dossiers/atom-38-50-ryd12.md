# atom-38-50-ryd12 — strontium-88 atom in a low Rydberg state, n = 12

Draw 6 of [seed 20261233](../samples/draws-20261233.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 2.1e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Barely Rydberg: n = 12 is only 7.6 nm across. In a two-electron atom like Sr, states this low are perturbed by doubly excited configurations (general).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Sr⁺(5s) core; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 mass (87.9056125 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 762.06 cm⁻¹ = 94.48 meV |
| n → n+1 transition (high ℓ) | 🍎 3.38 THz |
| size scale n² a₀ | 🍎 7.6 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 15 kV/cm |

- **Low ℓ:** singlet and triplet 5sns/5snd series have different quantum defects (not looked up).
- **Reference energy:** Sr I ionization energy 🍌 5.69486745(12) eV, refs L15350, L5644 ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Look away and look back

- **1 µs:** still in the same n.
- **1 s:** decayed to the ground state by radiative cascade, with 300 K blackbody radiation redistributing population first ([Rydberg atoms](../notes/rydberg-atoms.md); no specific lifetime looked up).

## How to make one

From laser-cooled ⁸⁸Sr via the 689 nm intercombination or 461 nm line, then a UV step. Siblings: [n = 52](atom-38-50-ryd52.md), [Sr ³P](atom-38-50-e2.md).

## Measured properties

Blank for this n (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
