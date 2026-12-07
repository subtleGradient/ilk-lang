# nuc-6-5 — carbon-11 (¹¹C)

Draw 8 of [seed 20261237](../samples/draws-20261237.csv) · stratum `existence` · category `nuclide_known` · p(draw) ≈ 1.3e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. ¹¹C (T½ = 20.3 min, β⁺) is a workhorse PET isotope, made on-site by ¹⁴N(p,α) in hospital cyclotrons (general). It was among the first artificial radioisotopes (1934).**

## Observed?

Crane & Lauritsen, 1934: deuterons on B₂O₃, "Radioactivity from Carbon and Boron Oxide Bombarded with Deutons and the Conversion of Positrons into Radiation" (NSR 1934Cr06), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/6/11.pdf).

## Look away and look back

- **1 h:** 13 % remains (our arithmetic).
- **Decay:** β⁺/EC to ¹¹B (stable).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 20.3402(53) min (NUBASE2020, "from 18Va04 using world data") vs 🍌 20.364(14) min (ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=11c)) | evaluations, 1.6σ apart |
| Jπ | 🍌 3/2⁻ | NUBASE2020 |
| μ | 🍌 −0.964 μN | ENSDF via Live Chart |
| Q | 🍌 +0.0333 b | ENSDF via Live Chart |
| Q_EC | 🍌 1981.7 keV | Live Chart |
| mass excess | 🍌 10649.40(6) keV | AME2020 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 6222.3 ± 505.5 keV/nucleon | 🍌 6676.4563 keV/nucleon (AME2020) | Δ = -454 keV/nucleon = -5.0 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 6811.7 ± 861.6 keV/nucleon | 🍌 6676.4563 keV/nucleon (AME2020) | Δ = +135 keV/nucleon = +1.5 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 6399.8 ± 757.6 keV/nucleon | 🍌 6676.4563 keV/nucleon (AME2020) | Δ = -277 keV/nucleon = -3.0 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 6377.8 ± 523.5 keV/nucleon | 🍌 6676.4563 keV/nucleon (AME2020) | Δ = -299 keV/nucleon = -3.3 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.029 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.911 ± 0.343 fm | no measured radius | — |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -1.381 ± 1.417 μN | 🍌 -0.964 μN (ENSDF) | Δ = -0.42 μN |

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Odd-even bookkeeping.** Block bookkeeping (t blocks, lone n/p) produces a large spurious odd-even staggering.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Moment machine notes ([odd-block-moment results](../../theory/results/odd-block-moment.md)):

- **Input.** The measured ground-state Jπ (`3/2-`) sets the odd block's orbital l = 1; the moment is conditional on it.
- **Verdict (preregistered test fails).** Chart-wide rms 1.93 μN against 1.42 μN for free Schmidt lines and 0.92 μN for quenched Schmidt; closer than free Schmidt for 39 % of 646 scored nuclei.
- **This card is on the J = l + ½ branch,** where the hub g_l helps: rms 1.24 vs 1.59 μN for free Schmidt, closer for 67 %.
- **Calibration half:** this card's element is in the error-model calibration split, so the ± band was set partly on it.

Related card `ion-6-5-q5` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 490.016 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

H.R. Crane & C.C. Lauritsen (1934) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
