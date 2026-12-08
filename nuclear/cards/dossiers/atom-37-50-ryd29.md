# atom-37-50-ryd29 — rubidium-87 atom in a Rydberg state, n = 29

Draw 16 of [seed 20261245](../samples/draws-20261245.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 8.2e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A mid-range Rb Rydberg level, 44.5 nm across and bound by 16 meV (high ℓ).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Rb⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 mass (86.909180531 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 130.483 cm⁻¹ = 16.18 meV |
| n → n+1 transition (high ℓ) | 🍎 256.4 GHz |
| size scale n² a₀ | 🍎 44.5 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 454 V/cm |

- **Low ℓ:** ns/np/nd states are shifted by quantum defects, not looked up here.
- **Reference energy:** Rb I ionization energy 🍌 4.1771281(12) eV, refs L4740, L5783 ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Measured properties

Blank for this n (not looked up).

Siblings: [n = 15](atom-37-50-ryd15.md), [n = 33](atom-37-50-ryd33.md), [n = 43](atom-37-50-ryd43.md), [n = 49](atom-37-50-ryd49.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD (refs L4740, L5783).
