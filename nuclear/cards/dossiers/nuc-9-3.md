# nuc-9-3 — fluorine-12 (¹²F)

Draw 21 of [seed 20261249](../samples/draws-20261249.csv) · stratum `existence` · category `nuclide_beyond` · tags `dripline` · p(draw) ≈ 6.8e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not observed. The lightest fluorine seen is ¹³F, a proton-unbound resonance discovered in 2021 (on the [post-2020 list](../samples/post-2020-discoveries.csv)). ¹²F is absent from NUBASE2020, with no FRIB abstract.**

## Facts ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt))

| Nuclide | T½ | Status | Discovery |
|---|---|---|---|
| ¹⁵F | 🍌 1.1(3) zs | p = 100 % | 1978 |
| ¹⁴F | 🍌 500(60) ys | p ? | 2010 ([FRIB](https://www.nndc.bnl.gov/discovery/abstracts/9/14.pdf)) |
| ¹³F | — (NUBASE estimate) | unbound resonance | 2021 ([FRIB](https://www.nndc.bnl.gov/discovery/abstracts/9/13.pdf)) |
| ¹²F | — | — | absent |

## Measured properties

All blank.

## Why conventional theory finds this hard / expensive

Subclass `dripline`. Three protons beyond the proton drip line, ¹²F would be a broad multi-proton resonance, if it shows as a resonance at all. The light-nucleus continuum is where few-body methods are needed ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 4452.2 ± 692.2 keV/nucleon | no measured or systematic mass | — |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4175.6 ± 521.7 keV/nucleon | no measured or systematic mass | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 3.289 ± 0.343 fm | no measured radius | — |

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Odd-even bookkeeping.** Block bookkeeping (t blocks, lone n/p) produces a large spurious odd-even staggering.
- **Unmeasured or `#` nuclide.** Beyond measured masses, block-bond disagrees with AME `#`/WS4/FRDM by tens to >100 MeV and "supplies no usable information for the estimated or unmeasured region".
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; V.Z. Goldberg et al. (2010) via FRIB; R.J. Charity et al. (2021) via FRIB; FRIB Discovery-of-Nuclides (no abstract for ¹²F).
