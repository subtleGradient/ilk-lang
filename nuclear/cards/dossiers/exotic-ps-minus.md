# exotic-ps-minus — positronium negative ion Ps⁻ (e⁻e⁺e⁻)

Draw 4 of [seed 20261225](../samples/draws-20261225.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 8.9e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is a three-lepton bound state with no heavy particle at all, first seen in 1981 by Mills. It annihilates in under a nanosecond.**

## Observed

Mills sent 400 eV positrons through a 40 Å carbon foil. A Doppler-shifted annihilation γ line "implies a mass-to-charge ratio 3.011(14) m_e, thus signaling the presence of the e⁻e⁺e⁻ positronium negative ion" ([PRL 46, 717 (1981)](https://doi.org/10.1103/PhysRevLett.46.717)).

## Measured

- **Decay rate:** measured precisely by Ceeh et al. at the NEPOMUC positron source, "Precision measurement of the decay rate of the negative positronium ion Ps⁻" ([PRA 84, 062508 (2011)](https://doi.org/10.1103/PhysRevA.84.062508)). The value was **not retrieved** (abstract not available via INSPIRE/Crossref).
- **Binding energy** of Ps⁻ relative to Ps + e⁻: not fetched.

## Look away and look back

- **< 1 ns:** annihilated, mostly into two γ rays, leaving a free electron.

## How to make one

Positrons on alkali-coated tungsten surfaces give efficient Ps⁻ emission (general; not fetched). Laser photodetachment of Ps⁻ is a proposed route to energy-tunable Ps beams.

## Why theory finds this hard (atomic, not tagged expensive)

It is a three-body Coulomb problem with equal masses, so no Born–Oppenheimer separation is possible. Its benchmark energies come from large variational calculations ([exotic atoms](../notes/exotic-atoms.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| mass/charge | 🍌 3.011(14) m_e | Mills 1981 |
| decay rate | 🍌 measured (value not retrieved) | Ceeh et al. 2011 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A.P. Mills Jr., PRL 46, 717 (1981); H. Ceeh et al., PRA 84, 062508 (2011).
