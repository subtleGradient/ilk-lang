# atom-37-50-ryd43 — rubidium-87 atom in a Rydberg state, n = 43

Draw 2 of [seed 20261233](../samples/draws-20261233.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 5.3e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. n ≈ 40–70 is the working range of Rb Rydberg tweezer-array quantum simulators (general). It is 98 nm across and bound by 7.4 meV (high ℓ).**

## Numbers (🍎 hydrogenic model for high-ℓ states with a Rb⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 mass (86.909180531 u).

| Quantity | Value |
|---|---|
| binding (high ℓ, quantum defect ≈ 0) | 🍎 59.349 cm⁻¹ = 7.358 meV |
| n → n+1 transition (high ℓ) | 🍎 80.0 GHz |
| size scale n² a₀ | 🍎 97.8 nm |
| classical field-ionization threshold 1/(16 n⁴) a.u. | 🍎 about 94 V/cm |

- **Low ℓ:** large quantum defects (s ≈ 3.1, p ≈ 2.6, d ≈ 1.3; general, not looked up) shift ns/np/nd well below these values.
- **Reference energy:** Rb I ionization energy 🍌 4.1771281(12) eV, refs L4740, L5783 ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Look away and look back

- **1 µs:** still in the same n.
- **1 s:** decayed to the ground state by radiative cascade, with 300 K blackbody radiation redistributing population first ([Rydberg atoms](../notes/rydberg-atoms.md); no specific lifetime looked up).

## How to make one

Two-photon 5s → 5p → ns/nd laser excitation of cold ⁸⁷Rb. Siblings: [n = 15](atom-37-50-ryd15.md), [n = 33](atom-37-50-ryd33.md).

## Measured properties

Blank for this n (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
