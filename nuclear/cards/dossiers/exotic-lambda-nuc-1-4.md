# exotic-lambda-nuc-1-4 — ⁶ΛH ("heavy hyperhydrogen": p + 4n + Λ)

Draw 1 of [seed 20261225](../samples/draws-20261225.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 5.0e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: claimed (FINUDA 2012) and not confirmed (J-PARC E10, 2014). Treat it as unestablished.**

## The claim

FINUDA at DAΦNE studied (π⁺, π⁻) pairs from K⁻ + ⁶Li → ⁶ΛH + π⁺ followed by ⁶ΛH → ⁶He + π⁻ ([Agnello et al., PRL 108, 042501 (2012)](https://doi.org/10.1103/PhysRevLett.108.042501)):
- **production rate:** 🍌 (2.9 ± 2.0) × 10⁻⁶ per stopped K⁻;
- **binding:** B_Λ = 🍌 4.0 ± 1.1 MeV relative to ⁵H + Λ;
- **an internal inconsistency:** "a systematic difference of (0.98 ± 0.74) MeV between B_Λ values derived separately from decay and from production", tentatively attributed to the 0⁺ → 1⁺ excitation.

The event count was not in the abstract. It is commonly quoted as 3 (general; not verified here).

## The non-confirmation

J-PARC E10 used ⁶Li(π⁻, K⁺) at 1.2 GeV/c with 3.2 MeV FWHM resolution. The spectrum "showed no peak structure corresponding to the ⁶ΛH hypernucleus neither below nor above the ⁴ΛH + 2n particle decay threshold". The upper limit is 1.2 nb/sr at 90 % CL (Sugimura et al., [PLB 729, 39 (2014)](https://doi.org/10.1016/j.physletb.2013.12.062)).

## Look away and look back

- **If it exists:** weak decay in about 200 ps (Λ-like; Λ τ = 🍌 2.617(10) × 10⁻¹⁰ s ([PDG 2026](https://pdgapi.lbl.gov/summaries/S018T))).

## Why theory finds this hard (not tagged expensive)

Its core ⁵H is itself an unbound resonance. Whether a Λ "glue" can bind a p + 4n system tests ΛN–ΣN coupling (the coherent Λ–Σ mixing proposed for neutron-rich hypernuclei) ([hypernuclei](../notes/hypernuclei.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| B_Λ (claim) | 🍌 4.0 ± 1.1 MeV | FINUDA 2012 |
| production (π⁻,K⁺) | 🍌 < 1.2 nb/sr (90 % CL) | J-PARC E10 2014 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M. Agnello et al. (FINUDA), PRL 108, 042501 (2012); H. Sugimura et al. (J-PARC E10), PLB 729, 39 (2014); PDG 2026.
