# atom-37-50-ryd33 — rubidium-87 atom in a Rydberg state, n = 33

Draw 1 of [seed 20261221](../samples/draws-20261221.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 3.9e-6 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. n = 33 is a routine Rydberg level of ⁸⁷Rb, a little below the n ≈ 50–100 range used in tweezer-array quantum simulators. It is about 58 nm across and bound by about 12 meV (high ℓ).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Rb⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the ⁸⁷Rb mass from AME2020 (86.909180531 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 100.77 cm⁻¹ = 12.49 meV |
| 33 → 34 transition (high ℓ) | 🍎 175.1 GHz |
| size scale n² a₀ | 🍎 57.6 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 271 V/cm |

- **Low ℓ:** the ns, np and nd series have large quantum defects (s ≈ 3, p ≈ 2.6, d ≈ 1.3; general, not looked up to more digits). So 33s sits closer to a hydrogenic n ≈ 30 level.
- **Reference energy:** Rb I ionization energy 🍌 4.1771281(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), refs L4740, L5783).

## Look away and look back

- **1 µs:** still n = 33.
- **1 ms:** decayed to the 5s ground state. Low-ℓ lifetimes at n ≈ 30 are tens of µs and are shortened by 300 K blackbody radiation; no specific value looked up ([Rydberg atoms](../notes/rydberg-atoms.md)).

## How to make one

Two-photon laser excitation from laser-cooled Rb: 5s → 5p (780 nm) → ns/nd (about 480 nm). Siblings: [n = 15](atom-37-50-ryd15.md).

## Measured properties

Blank for n = 33 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
