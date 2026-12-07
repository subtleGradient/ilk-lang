# atom-19-20-ryd24 — potassium-39 atom in a Rydberg state, n = 24

Draw 13 of [seed 20261237](../samples/draws-20261237.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 4.0e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is the first potassium Rydberg card, filling one of the last two Rydberg-element holes. The atom is 30 nm across and bound by about 24 meV (high ℓ).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a K⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the ³⁹K mass (38.9637064864 u, AME2020).

| Quantity | Value |
|---|---|
| binding (high ℓ) | 🍎 190.51 cm⁻¹ = 23.62 meV |
| 24 → 25 transition (high ℓ) | 🍎 447.8 GHz |
| size scale n² a₀ | 🍎 30.5 nm |
| classical field-ionization threshold | 🍎 about 969 V/cm |

- **Low ℓ:** K ns/np/nd have sizeable quantum defects (not looked up).
- **Reference energy:** K I ionization energy 🍌 4.34066373(9) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), refs L5451, L5783, L7185).

## Look away and look back

- **µs:** still n = 24.
- **ms:** decayed by cascade to 4s ([Rydberg atoms](../notes/rydberg-atoms.md)).

## How to make one

Two-photon excitation 4s → 4p (767 nm) → ns/nd, from laser-cooled ³⁹K or a vapour cell (general).

## Measured properties

Blank for n = 24 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
