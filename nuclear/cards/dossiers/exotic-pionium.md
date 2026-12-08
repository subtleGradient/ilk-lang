# exotic-pionium — pionium (π⁺π⁻ atom)

Draw 1 of [seed 20261219](../samples/draws-20261219.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 1.1e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Pionium is made in high-energy proton–target collisions. Its ground state lives for femtoseconds before the strong interaction converts π⁺π⁻ into π⁰π⁰. The lifetime measures the difference of the ππ scattering lengths, a clean prediction of chiral perturbation theory.**

## Observed and measured

The DIRAC experiment at CERN measured the pionium lifetime. "The isospin 0 and 2 scattering length difference will be determined unambiguously once the value of the lifetime is known" ([DIRAC, Goldin, IJMPA 20, 321 (2005)](https://doi.org/10.1142/S0217751X05021488)). That is a conference report; the final lifetime values from later DIRAC papers were **not retrieved** here, so they are blank.

## Look away and look back

- **~fs (value not transcribed):** 1s pionium annihilates strongly, π⁺π⁻ → π⁰π⁰.
- **~10⁻¹⁶ s:** each π⁰ → 2γ (standard π⁰ lifetime, not re-fetched).
- **Net:** four photons.

## How to make one

24 GeV protons on thin targets at the CERN PS produce π⁺π⁻ pairs with small relative momentum, a fraction of which form atoms. These break up in the target (ionization), and the resulting "atomic pairs" are counted (general description of DIRAC).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| 1s lifetime | measured by DIRAC (value not retrieved) | DIRAC |
| |a₀ − a₂| | derived from the lifetime (not retrieved) | DIRAC |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. Here the theory side is unusually strong: chiral perturbation theory predicts the ππ S-wave scattering lengths precisely, so pionium tests the chiral-symmetry-breaking picture of QCD. The experimental challenge is the larger one (general; [exotic atoms](../notes/exotic-atoms.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

D. Goldin (DIRAC), IJMPA 20, 321 (2005).
