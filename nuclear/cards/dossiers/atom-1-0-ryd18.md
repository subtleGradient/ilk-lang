# atom-1-0-ryd18 — hydrogen atom in a Rydberg state, n = 18

Draw 13 of [seed 20261249](../samples/draws-20261249.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 1.1e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A hydrogen Rydberg level 17.1 nm across, bound by 42 meV; the H18α radio line is at about 1.04 THz.**

## Numbers (🍎 hydrogenic model for high-ℓ states; our arithmetic)

Inputs are CODATA 2018 R∞ and the AME2020 atomic mass.

| Quantity | Value |
|---|---|
| binding | 🍎 338.5111 cm⁻¹ = 41.970 meV |
| n → n+1 transition | 🍎 1040.131 GHz (H18α) |
| size scale n² a₀ | 🍎 17.1 nm |
| classical field-ionization threshold | 🍎 about 3.1 kV/cm |

- **Reference energy:** H I ionization energy 🍊 13.598434599702(12) eV, ref HDEL ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)).

## Measured properties

Blank for this n (not looked up).

Siblings: [n = 11](atom-1-0-ryd11.md), [n = 16](atom-1-0-ryd16.md), [n = 20](atom-1-0-ryd20.md), [n = 24](atom-1-0-ryd24.md), [n = 53](atom-1-0-ryd53.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

CODATA 2018; AME2020; NIST ASD (ref HDEL).
