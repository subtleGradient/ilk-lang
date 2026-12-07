# nuc-6-3 — carbon-9 (⁹C)

Draw 29 of [seed 20261237](../samples/draws-20261237.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 2.6e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. ⁹C is the lightest bound carbon (T½ = 127 ms), bound against proton emission by only 1.3 MeV. It decays β⁺ with delayed protons (7.5 %) and delayed α (38 %), through the unbound ⁹B.**

## Observed?

Cerny et al., 1964, Berkeley 88-inch: ¹²C(³He,⁶He)⁹C, "Completion of the mass-9 isobaric quartet via the three-neutron pickup reaction" (NSR 1964Ce04), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/6/9.pdf).

## Look away and look back

- **0.5 s:** 6 % remains (our arithmetic).
- **Decay:** β⁺ to ⁹B, which breaks into p + 2α (general).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 126.5(9) ms | NUBASE2020 = ENSDF |
| decay | β⁺ 100 %, β⁺p 7.5(6) %, β⁺α 38.4(1.6) % | NUBASE2020 |
| Jπ | 🍌 3/2⁻ | NUBASE2020 |
| μ | 🍌 1.3914 μN (as exported; uncertainty not in export) | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=9c) |
| S_p | 🍌 1299.6 keV | Live Chart |
| mass excess | 🍌 28911.0(2.1) keV | AME2020 |

## Why conventional theory finds this hard / expensive

Subclass `dripline`. A proton bound by only 1.3 MeV, with p + 2α as the β-daughter's breakup, makes this a few-body continuum problem. Ab initio NCSM/GFMC calculations reach A = 9 but need continuum effects for the weakly bound proton ([ab-initio methods](../notes/ab-initio-methods.md); [drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 4159.6 ± 617.8 keV/nucleon | 🍌 4337.4233 keV/nucleon (AME2020) | Δ = -178 keV/nucleon = -1.6 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 4971.9 ± 1053.0 keV/nucleon | 🍌 4337.4233 keV/nucleon (AME2020) | Δ = +634 keV/nucleon = +5.7 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 4579.0 ± 917.4 keV/nucleon | 🍌 4337.4233 keV/nucleon (AME2020) | Δ = +242 keV/nucleon = +2.2 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4403.1 ± 746.0 keV/nucleon | 🍌 4337.4233 keV/nucleon (AME2020) | Δ = +66 keV/nucleon = +0.6 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.165 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 3.052 ± 0.343 fm | no measured radius | — |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -1.259 ± 1.417 μN | 🍌 1.3914 μN (ENSDF) | Δ = -2.65 μN |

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

Related card `ion-6-3-q5` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 490.01 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

J. Cerny et al. (1964) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
