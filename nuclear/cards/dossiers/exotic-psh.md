# exotic-psh — positronium hydride PsH (p⁺ e⁻ e⁻ e⁺)

Draw 10 of [seed 20261223](../samples/draws-20261223.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 1.4e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. A positronium atom bonded to a hydrogen atom: the lightest "molecule" containing antimatter, formed in collisions in 1992. It lives only until the positron annihilates.**

## Observed

Schrader et al., "Formation of positronium hydride" ([PRL 69, 57 (1992)](https://doi.org/10.1103/PhysRevLett.69.57); erratum PRL 69, 2880). The abstract was not retrieved. They formed PsH in positron collisions with methane (general knowledge of that experiment; reaction details not verified here).

## Measured or calculated

- **Binding energy** of PsH relative to Ps + H: not fetched. It is known from variational calculations to be of order 1 eV (general, not transcribed).
- **Annihilation lifetime:** not fetched.

## Look away and look back

- **Sub-ns:** the positron annihilates with one of the electrons (mostly 2γ), leaving H or H⁺ + e⁻.

## Why theory finds this hard (atomic, not tagged expensive)

It is a four-body Coulomb system with three light particles, the leptonic analogue of H₂. It is a standard benchmark for explicitly correlated Gaussian methods ([exotic atoms](../notes/exotic-atoms.md); compare [Ps₂](exotic-ps2.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| formation | 🍌 observed | Schrader et al. 1992 |
| binding, lifetime | not fetched | — |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

D.M. Schrader et al., PRL 69, 57 (1992).
