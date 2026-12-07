# atom-11-12-ryd20 — sodium-23 atom in a Rydberg state, n = 20

Draw 3 of [seed 20261218](../samples/draws-20261218.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 5.5e-5 (boosted: first Na Rydberg card)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Sodium Rydberg states were the workhorse of early Rydberg-atom physics (general). At n = 20 the atom is about 21 nm across and bound by about 34 meV.**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Na⁺ core; our arithmetic)

Inputs are CODATA 2018 and the AME2020 ²³Na mass.

| Quantity | Value |
|---|---|
| binding (quantum defect ≈ 0) | 🍎 274.34 cm⁻¹ = 34.01 meV |
| 20 → 21 transition (high ℓ) | 🍎 764.6 GHz |
| size n² a₀ | 🍎 21.2 nm |
| classical field-ionization threshold | 🍎 about 2.0 kV/cm |

The Na ns and np series have sizeable quantum defects (not looked up). Reference: Na I ionization energy 🍌 5.13907696(25) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), refs L10921, L9648).

## Look away and look back

- **1 ns:** n = 20.
- **1 ms:** decayed to 3s. Lifetimes at n = 20 are of order µs for low ℓ ([Rydberg atoms](../notes/rydberg-atoms.md)).

## Measured properties

Blank for n = 20 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
