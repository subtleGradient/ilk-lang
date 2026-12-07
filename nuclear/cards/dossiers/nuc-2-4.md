# nuc-2-4 — helium-6 (⁶He)

Draw 1 of [seed 20261223](../samples/draws-20261223.csv) · stratum **`expensive`** · subclass `halo` · p(draw) ≈ 1.8e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the lightest two-neutron halo nucleus (α + n + n, Borromean) and the cleanest test case for ab initio halo calculations. T½ = 807 ms. It also has a rare β-delayed deuteron branch.**

## Observed?

Bjerge & Broström, 1936, Copenhagen: Be–Rn neutrons on beryllium, β rays in a Wilson chamber (NSR 1936Bj01), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/2/6.pdf).

## Look away and look back

- **1 s:** 42 % remains (our arithmetic).
- **10 s:** gone, to ⁶Li (stable); β⁻d 🍌 0.000278(18) % gives α + d ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 806.92(24) ms (NUBASE2020) vs 🍌 806.7(15) ms (ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=6he)) | evaluations |
| S₂ₙ | 🍌 975.5 keV (our arithmetic, AME2020) | — |
| charge radius | 🍌 2.066(11) fm (Live Chart); 🍌 2.054(14) fm (Wang et al., [PRL 93, 142501 (2004)](https://doi.org/10.1103/PhysRevLett.93.142501), first laser-spectroscopic value) | — |
| 2⁺₁ | 🍌 1797(25) keV, Γ = 113(20) keV | ENSDF |
| mass excess | 🍌 17592.10(5) keV | AME2020 |

The halo showed up first as an anomalously large interaction radius (Tanihata et al., [PLB 160, 380 (1985)](https://doi.org/10.1016/0370-2693(85)90005-X)).

## Why conventional theory finds this hard / expensive

Subclass `halo`. ⁶He is light enough for exact methods (GFMC, NCSM). Even so, its radius and the 2⁺ resonance need continuum couplings, and its charge radius is used to benchmark chiral forces ([ab-initio methods](../notes/ab-initio-methods.md)). Wang et al. note the result "tests their ability to characterize this loosely bound, halo nucleus".

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 5418.2 ± 926.7 keV/nucleon | 🍌 4878.5199 keV/nucleon (AME2020) | Δ = +540 keV/nucleon = +3.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 5141.5 ± 1579.6 keV/nucleon | 🍌 4878.5199 keV/nucleon (AME2020) | Δ = +263 keV/nucleon = +1.6 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 5160.5 ± 1376.1 keV/nucleon | 🍌 4878.5199 keV/nucleon (AME2020) | Δ = +282 keV/nucleon = +1.7 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4995.4 ± 1118.9 keV/nucleon | 🍌 4878.5199 keV/nucleon (AME2020) | Δ = +117 keV/nucleon = +0.7 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.168 ± 0.500 fm | 🍌 2.0660 ± 0.0111 fm | Δ = +0.10 fm (+5 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.104 ± 0.390 fm | 🍌 2.0660 ± 0.0111 fm | Δ = +0.04 fm (+2 %) |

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

Related card `ion-2-4-q1` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 54.4207 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

T. Bjerge & K.J. Brostrom (1936) via FRIB; I. Tanihata et al., PLB 160, 380 (1985); L.-B. Wang et al., PRL 93, 142501 (2004); NUBASE2020; AME2020; IAEA Live Chart.
