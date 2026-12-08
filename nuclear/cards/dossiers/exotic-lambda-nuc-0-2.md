# exotic-lambda-nuc-0-2 — nnΛ (Λ + two neutrons, ³Λn)

Draw 2 of [seed 20261225](../samples/draws-20261225.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 5.0e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: claimed (HypHI 2013) and disputed. Theory says it should not be bound with standard ΛN and nn forces. A 2022 JLab search saw only a possible resonance enhancement "although greater statistics are needed".**

## The claim

HypHI at GSI (⁶Li + ¹²C at 2A GeV) saw invariant-mass signals in d + π⁻ and t + π⁻ ([Rappold et al., PRC 88, 041001 (2013)](https://doi.org/10.1103/PhysRevC.88.041001)):

| Final state | Significance (incl. / excl. target) | Mean mass | Lifetime |
|---|---|---|---|
| d + π⁻ | 5.3σ / 3.7σ | 🍌 2059.3 ± 1.3 ± 1.7 MeV | 🍌 181 (+30 −24) ± 25 ps |
| t + π⁻ | 5.0σ / 5.2σ | 🍌 2993.7 ± 1.3 ± 0.6 MeV | 🍌 190 (+47 −35) ± 36 ps |

These "may be interpreted as the two-body and three-body decay modes of a neutral bound state of two neutrons and a hyperon".

## Follow-up

JLab Hall A E12-17-003 used ³H(e, e′K⁺) with 1.21 MeV (σ) resolution. It saw "enhancements, which may correspond to a possible Λnn resonance and a pair of ΣNN states … although greater statistics are needed to make definitive identifications" ([Pandey et al., PRC 105, L051001 (2022)](https://doi.org/10.1103/PhysRevC.105.L051001); see also Suzuki et al., PTEP 2022, 013D01, not retrieved).

## Look away and look back

- **If bound:** weak decay in about 200 ps (per the HypHI lifetimes).

## Why theory finds this hard (not tagged expensive)

There is no Λn scattering data at all; the Pandey abstract notes "no scattering data exist". Three-body calculations with standard interactions do not bind nnΛ (general; [hypernuclei](../notes/hypernuclei.md)). A bound state would force a much stronger Λn force or three-body force.

## Measured properties

As in the table above. All are 🍌 claims, and none is confirmed.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

C. Rappold et al. (HypHI), PRC 88, 041001(R) (2013); B. Pandey et al., PRC 105, L051001 (2022).
