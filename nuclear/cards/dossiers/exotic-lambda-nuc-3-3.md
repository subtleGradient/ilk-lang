# exotic-lambda-nuc-3-3 — lambda-7-lithium (⁷ΛLi: 3 p, 3 n, 1 Λ)

Draw 5 of [seed 20261216](../samples/draws-20261216.csv) · stratum `existence` · category `hypernucleus` · p(draw) ≈ 1.0e-2 (hole-boosted, B = 4)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It was the first hypernucleus measured with germanium γ-ray detectors (2000), and the first to show that adding a Λ shrinks the nucleus (2001).**

## Observed and measured

- **Spin-flip M1 transition:** the Hyperball germanium array at KEK observed the transition between the ground-state spin doublet (3/2⁺ → 1/2⁺) at 🍌 691.7 ± 0.6 (stat) ± 1.0 (syst) keV. This is "crucial information on the strength of the spin-spin interaction between a Λ and a nucleon" ([Tamura et al., PRL 84, 5963 (2000)](https://doi.org/10.1103/PhysRevLett.84.5963)).
- **B(E2) and core shrinkage:** the 5/2⁺ state lifetime, measured by Doppler-shift attenuation, is 🍌 5.8 (+0.9 −0.7) ± 0.7 ps. That gives B(E2; 5/2⁺ → 1/2⁺) = 🍌 3.6 ± 0.5 (+0.5 −0.4) e²fm⁴, which "gives evidence that the size of the ⁶Li core in ⁷ΛLi is smaller than the ⁶Li nucleus in the free space" ([Tanida et al., PRL 86, 1982 (2001)](https://doi.org/10.1103/PhysRevLett.86.1982)).
- **B_Λ (ground state):** a commonly cited emulsion value, not looked up in this pass.

## Look away and look back

- **1 ns:** decayed weakly (light-hypernucleus lifetimes are about 200–260 ps, cf. [⁴ΛH](exotic-lambda-nuc-1-2.md)), giving ⁷Be + π⁻ or other mesonic and non-mesonic products (channels not transcribed).
- **1 year:** ⁷Be (🍌 53.22(6) d, NUBASE2020; EC to ⁷Li) has partly decayed to ⁷Li, plus whatever came from the non-mesonic channels.

## How to make one

⁷Li(π⁺,K⁺) at KEK. The γ-ray work used Hyperball (Tamura 2000).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| ground-doublet spacing (3/2⁺ → 1/2⁺) | 🍌 691.7 ± 0.6 ± 1.0 keV | Tamura et al. 2000 |
| B(E2; 5/2⁺ → 1/2⁺) | 🍌 3.6 ± 0.5 (+0.5 −0.4) e²fm⁴ | Tanida et al. 2001 |
| 5/2⁺ lifetime | 🍌 5.8 (+0.9 −0.7) ± 0.7 ps | Tanida et al. 2001 |
| B_Λ, lifetime | blank (not looked up) | — |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. Spin-dependent ΛN forces (spin-spin, spin-orbit, tensor) are fitted to doublet spacings like this one. The core-shrinkage effect is a glue-like role of the Λ that cluster models (α + d + Λ) reproduce. Ab initio YN forces with three-body terms are still being tuned ([hypernuclei](../notes/hypernuclei.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

H. Tamura et al., PRL 84, 5963 (2000); K. Tanida et al., PRL 86, 1982 (2001).
