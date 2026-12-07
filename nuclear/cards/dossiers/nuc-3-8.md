# nuc-3-8 — lithium-11 (¹¹Li)

Draw 5 of [seed 20261221](../samples/draws-20261221.csv) · stratum **`expensive`** · subclass `halo` · p(draw) ≈ 7.3e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the archetypal two-neutron halo: a ⁹Li core plus two neutrons bound by only 369 keV, with a matter radius comparable to ²⁰⁸Pb's. It is Borromean, since ¹⁰Li and the dineutron are both unbound. T½ = 8.75 ms.**

## Observed?

Poskanzer et al., 1966, Berkeley Bevatron: 5.3 GeV protons on uranium, ΔE–E telescope (NSR 1966Po09). The quoted note says "the generally reliable calculations of Garvey and Kelson predicted ¹¹Li to be unbound by 2.5 MeV" (per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/3/11.pdf)).

## Look away and look back

From [NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt): β⁻ 100 %, of which βn 86.3(9) %, β2n 4.1(4) %, β3n 1.9(2) %, βα 1.7(3) %, βd 0.0130(13) %, βt 0.0093(8) %.
- **10 ms:** 45 % remains (our arithmetic).
- **1 s:** gone, mostly to ¹⁰Be + n via ¹¹Be* (the βd and βt branches are halo signatures).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 8.75(6) ms (NUBASE2020: average of 5 measurements, 8.2(2) to 8.99(10) ms) vs 🍌 8.75(14) ms (ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=11li)) | evaluations |
| Jπ | 🍌 3/2⁻ | NUBASE2020 |
| S₂ₙ | 🍌 369.2 keV (our arithmetic from AME2020 masses of ⁹Li, n, ¹¹Li) | AME2020 |
| mass excess | 🍌 40728.3(6) keV | AME2020 |
| charge radius | 🍌 2.482(43) fm (ENSDF/Live Chart); 🍌 2.467(37) fm (Sánchez et al., [PRL 96, 033002 (2006)](https://doi.org/10.1103/PhysRevLett.96.033002), laser spectroscopy) | — |
| μ | 🍌 +3.6711(2) μN | ENSDF via Live Chart |
| Q | 🍌 −0.0333(5) b | ENSDF via Live Chart |

The halo was discovered as "a remarkably large radius" in interaction cross sections (Tanihata et al., [PRL 55, 2676 (1985)](https://doi.org/10.1103/PhysRevLett.55.2676)). Its charge radius grows from 2.217(35) fm in ⁹Li to 2.467(37) fm in ¹¹Li, because the core recoils against the halo neutrons (Sánchez 2006).

## Why conventional theory finds this hard / expensive

Subclass `halo`.
- **Continuum:** a three-body system bound by only a few hundred keV has wavefunctions reaching tens of fm. Harmonic-oscillator bases converge badly there, so ab initio work needs continuum-coupled methods ([ab-initio methods](../notes/ab-initio-methods.md); [drip lines](../notes/drip-lines.md)).
- **Unbound subsystem:** ¹⁰Li is unbound, so the n–⁹Li interaction is only known from resonances.
- **Prediction failure:** the 1966 mass systematics predicted ¹¹Li to be unbound.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 2114.2 ± 505.5 keV/nucleon | 🍌 4155.3817 keV/nucleon (AME2020) | Δ = -2041 keV/nucleon = -22.5 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 4288.7 ± 861.6 keV/nucleon | 🍌 4155.3817 keV/nucleon (AME2020) | Δ = +133 keV/nucleon = +1.5 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 4978.4 ± 757.6 keV/nucleon | 🍌 4155.3817 keV/nucleon (AME2020) | Δ = +823 keV/nucleon = +9.1 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4904.2 ± 523.5 keV/nucleon | 🍌 4155.3817 keV/nucleon (AME2020) | Δ = +749 keV/nucleon = +8.2 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.083 ± 0.500 fm | 🍌 2.4820 ± 0.0430 fm | Δ = +0.60 fm (+24 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.940 ± 0.229 fm | 🍌 2.4820 ± 0.0430 fm | Δ = +0.46 fm (+18 %) |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 +3.092 ± 2.914 μN | 🍌 3.6711 μN (ENSDF) | Δ = -0.58 μN |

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

Related card `ion-3-8-q2` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 122.46 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A.M. Poskanzer et al. (1966) via FRIB; I. Tanihata et al., PRL 55, 2676 (1985); R. Sánchez et al., PRL 96, 033002 (2006); NUBASE2020; AME2020; IAEA Live Chart.
