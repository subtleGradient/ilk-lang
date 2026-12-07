# nuc-2-6 — helium-8 (⁸He)

Draw 3 of [seed 20261231](../samples/draws-20261231.csv) · stratum **`expensive`** · subclass `halo` · p(draw) ≈ 1.4e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. ⁸He has the most extreme neutron-to-proton ratio of any bound nucleus (N/Z = 3): an α core with four valence neutrons forming a thick neutron skin or halo. T½ = 119 ms. Its charge radius is *smaller* than ⁶He's.**

## Observed?

Poskanzer et al., 1965, Brookhaven Cosmotron: 2.2 GeV protons on light targets, ⁸He swept by helium gas to a counter, "A short-lived component was found …" (NSR 1965Po06), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/2/8.pdf).

## Look away and look back

- **0.1 s:** 56 % remains (our arithmetic).
- **1 s:** gone, to ⁸Li (then ⁸Be → 2α). β⁻n is 16(1) %, β⁻t 0.9(1) % ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 119.5(1.5) ms (NUBASE2020) vs 🍌 119.1(1.2) ms (ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=8he)) | evaluations |
| S₂ₙ | 🍌 2125.1 keV (our arithmetic, AME2020) | — |
| charge radius | 🍌 1.93(3) fm (Mueller et al., [PRL 99, 252501 (2007)](https://doi.org/10.1103/PhysRevLett.99.252501)); Live Chart 🍌 1.9239(306) fm | — |
| 2⁺₁ | 🍌 3100(500) keV, Γ 0.6 MeV | ENSDF |
| mass excess | 🍌 31609.68(9) keV | AME2020 |

Mueller et al. also measured ⁶He at 2.068(11) fm: "The significant reduction in charge radius from ⁶He to ⁸He is an indication of the change in the correlations of the excess neutrons".

## Why conventional theory finds this hard / expensive

Subclass `halo`. Eight nucleons are within reach of exact methods (GFMC, NCSM), but the four weakly bound neutrons need large model spaces and continuum couplings. ⁸He's binding is a classic test of three-nucleon forces in the neutron-rich direction ([ab-initio methods](../notes/ab-initio-methods.md); [drip lines](../notes/drip-lines.md)). Compare [⁶He](nuc-2-4.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 4596.9 ± 695.1 keV/nucleon | 🍌 3924.521 keV/nucleon (AME2020) | Δ = +672 keV/nucleon = +5.4 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 4680.2 ± 1184.7 keV/nucleon | 🍌 3924.521 keV/nucleon (AME2020) | Δ = +756 keV/nucleon = +6.0 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 4759.3 ± 1041.6 keV/nucleon | 🍌 3924.521 keV/nucleon (AME2020) | Δ = +835 keV/nucleon = +6.7 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4331.6 ± 719.8 keV/nucleon | 🍌 3924.521 keV/nucleon (AME2020) | Δ = +407 keV/nucleon = +3.3 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.435 ± 0.500 fm | 🍌 1.9239 ± 0.0306 fm | Δ = +0.51 fm (+27 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.340 ± 0.229 fm | 🍌 1.9239 ± 0.0306 fm | Δ = +0.42 fm (+22 %) |

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Related card `ion-2-6-q1` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 54.422 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A.M. Poskanzer et al. (1965) via FRIB; P. Mueller et al., PRL 99, 252501 (2007); NUBASE2020; AME2020; ENSDF via IAEA Live Chart.
