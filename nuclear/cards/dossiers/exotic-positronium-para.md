# exotic-positronium-para — para-positronium (e⁺e⁻, spin singlet ¹S₀)

Draw 3 of [seed 20261225](../samples/draws-20261225.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 8.9e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the spin-0 ground state of positronium. It annihilates into two 511 keV photons in 125 ps, which is the signal used in PET-like positron annihilation spectroscopy of materials.**

## Measured

- **Singlet decay rate:** 🍌 7990.9 ± 1.7 µs⁻¹, measured with magnetic singlet–triplet mixing in an N₂–isobutane gas. This was "the first measurement sensitive enough to test the relative order α² ln α term" (Al-Ramadhan & Gidley, [PRL 72, 1632 (1994)](https://doi.org/10.1103/PhysRevLett.72.1632)). That gives τ = 125.14 ps (our arithmetic).
- **Hyperfine splitting from ortho-Ps:** 🍌 203.3942(16)(13) GHz (Ishida et al. 2014; see [ortho-positronium](exotic-positronium-ortho.md)).

## Look away and look back

- **100 ps:** 45 % remains (our arithmetic).
- **1 ns:** gone, into two back-to-back 511 keV γ rays.

## How to make one

Same sources as ortho-Ps, a quarter of formations. Para-Ps can also be produced from ortho-Ps by magnetic mixing.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| decay rate λ_S | 🍌 7990.9(1.7) µs⁻¹ | Al-Ramadhan & Gidley 1994 |

See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A.H. Al-Ramadhan & D.W. Gidley, PRL 72, 1632 (1994); A. Ishida et al., PLB 734, 338 (2014).
