# atom-37-50-ryd15 — rubidium-87 atom in a Rydberg state, n = 15

Draw 9 of [seed 20261215](../samples/draws-20261215.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 1.9e-4 (hole-boosted: first Rb Rydberg card)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. n = 15 is a low Rydberg level of rubidium, the workhorse element of Rydberg-atom quantum simulation (usually at n ≈ 50–100). It is about 12 nm across.**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Rb⁺ core; our arithmetic)

Inputs are CODATA 2018 and the ⁸⁷Rb mass from AME2020.

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 487.72 cm⁻¹ = 60.47 meV |
| 15 → 16 transition (high ℓ) | 🍎 1.77 THz |
| size scale n² a₀ | 🍎 11.9 nm |
| classical field-ionization threshold | 🍎 about 6.3 kV/cm |

For low ℓ (ns, np, nd) rubidium has large quantum defects, so the real 15s/15p/15d energies sit well below these values. The defects were not looked up here.

**Reference energy:** the ionization energy of Rb I is 🍌 4.1771281(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), refs L4740, L5783).

## Look away and look back

- **1 ns:** still n = 15.
- **1 ms:** decayed to the 5s ground state through cascades. Lifetimes at n = 15 are of order µs, by the n³ scaling for low ℓ ([Rydberg atoms](../notes/rydberg-atoms.md)); no specific value was looked up.

## How to make one

Two- or three-photon laser excitation from cold Rb (5s → 5p → ns/nd).

## Measured properties

Blank for n = 15 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
