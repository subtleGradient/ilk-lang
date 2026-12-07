# atom-2-2-ryd21 — helium-4 atom with one electron in a Rydberg state, n = 21

Draw 4 of [seed 20261213](../samples/draws-20261213.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 3.0e-5
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Helium Rydberg series (1s nℓ) are standard spectroscopy objects. n = 21 is modest: about 23 nm across, bound by about 31 meV.**

## Numbers (🍎 hydrogenic model for high-ℓ states, with a He⁺ core; our arithmetic)

Inputs are CODATA 2018 R∞ and m_e, and the AME2020 ⁴He mass.

| Quantity | Value |
|---|---|
| binding energy | 🍎 248.80 cm⁻¹ = 30.85 meV |
| 21 → 22 transition | 🍎 662.7 GHz |
| 20 → 21 transition | 🍎 764.5 GHz |
| size scale n² a₀ | 🍎 23.3 nm |
| classical field-ionization threshold | 🍎 about 1.65 kV/cm |

Low-ℓ helium states (1s ns, np, nd, singlet and triplet) have quantum defects, which were not looked up here. Total energies are anchored to the He I ionization energy of 🍌 24.587389011(25) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Observed?

Helium Rydberg series at n ≈ 20 are well within standard laser and discharge spectroscopy (general). No specific n = 21 measurement was looked up in this pass.

## Look away and look back

- **1 ns:** still n = 21.
- **1 s:** decayed radiatively, or by blackbody transfer, to the ground state 1s² or to the metastable 2³S₁ ([atom-2-2-2s3](atom-2-2-2s3.md)) if it was a triplet. Lifetimes are µs-scale and grow as about n³ for low ℓ (scaling law; [Rydberg atoms](../notes/rydberg-atoms.md)).

## Measured properties

Blank for n = 21 (not looked up).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD.
