# atom-2-2-ryd12 — helium-4 atom in a Rydberg state, n = 12

Draw 15 of [seed 20261240](../samples/draws-20261240.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 1.2e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A low Rydberg level of helium (1sns/1snp…, one electron excited), 7.6 nm across. Singlet and triplet series are split by exchange (general).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a He⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the ⁴He mass (AME2020).

| Quantity | Value |
|---|---|
| binding (high ℓ) | 🍎 761.96 cm⁻¹ = 94.47 meV |
| 12 → 13 transition (high ℓ) | 🍎 3.38 THz |
| size scale n² a₀ | 🍎 7.62 nm |
| classical field-ionization threshold | 🍎 about 15.5 kV/cm |

- **Reference energy:** He I ionization energy 🍌 24.587389011(25) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), ref L17714).
- **Sibling:** [n = 21](atom-2-2-ryd21.md).

## Measured properties

Blank for n = 12 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
