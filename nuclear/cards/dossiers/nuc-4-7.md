# nuc-4-7 — beryllium-11 (¹¹Be)

Draw 5 of [seed 20261231](../samples/draws-20261231.csv) · stratum **`expensive`** · subclass `halo` · p(draw) ≈ 1.4e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. ¹¹Be is the archetypal one-neutron halo, with an s-wave neutron bound by 502 keV around ¹⁰Be. Its ground state is 1/2⁺ where the shell model expects 1/2⁻ (parity inversion). T½ = 13.8 s. Its rare β-delayed proton branch was observed in 2019, at a rate far above all predictions.**

## Observed?

Nurmia & Fink, 1958, University of Arkansas: ¹¹B(n,p) with 14.8 MeV d–T neutrons, "The 14.1-second activity, which has not been …" (NSR 1958Nu40), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/4/11.pdf).

## Look away and look back

- **5 s:** 78 % remains (our arithmetic).
- **2 min:** to ¹¹B (stable). β⁻α 3.3(1) %, β⁻p 🍌 0.0013(3) % ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 13.76(7) s | NUBASE2020 = ENSDF |
| Jπ | 🍌 1/2⁺ | NUBASE2020 |
| S_n | 🍌 501.6(3) keV | Live Chart (AME2020) |
| 1/2⁻ excited state | 🍌 320.04(10) keV, T½ 115(10) fs, the only bound excited state | ENSDF |
| charge radius | 🍌 2.463(15) fm (Live Chart); laser spectroscopy by Nörtershäuser et al., [PRL 102, 062503 (2009)](https://doi.org/10.1103/PhysRevLett.102.062503) | — |
| μ | 🍌 −1.6816 μN | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=11be) |

**β-delayed protons.** Ayyad et al. observed the protons directly with an active-target TPC at TRIUMF. "The measured β⁻p⁺ branching ratio is orders of magnitude larger than any previous theoretical model predicted. This can be explained by the presence of a narrow resonance in ¹¹B above the proton separation energy" ([PRL 123, 082501 (2019)](https://doi.org/10.1103/PhysRevLett.123.082501); erratum PRL 124, 129902). This branch was discussed as a possible neutron dark-decay channel; follow-up results were not retrieved.

## Why conventional theory finds this hard / expensive

Subclass `halo`.
- **Parity inversion:** the 2s₁/₂ intruder below 1p₁/₂ needs the core's quadrupole deformation, particle–vibration coupling and the continuum. Ab initio no-core calculations with continuum coupling have reproduced the inversion only with particular chiral interactions (general; papers not fetched; [ab-initio methods](../notes/ab-initio-methods.md)).
- **β-delayed protons:** the branch probes a near-threshold resonance that standard models missed ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 6427.7 ± 505.5 keV/nucleon | 🍌 5952.5402 keV/nucleon (AME2020) | Δ = +475 keV/nucleon = +5.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 6942.0 ± 861.6 keV/nucleon | 🍌 5952.5402 keV/nucleon (AME2020) | Δ = +989 keV/nucleon = +10.9 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 6507.8 ± 750.6 keV/nucleon | 🍌 5952.5402 keV/nucleon (AME2020) | Δ = +555 keV/nucleon = +6.1 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 6559.1 ± 610.3 keV/nucleon | 🍌 5952.5402 keV/nucleon (AME2020) | Δ = +607 keV/nucleon = +6.7 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.805 ± 0.500 fm | 🍌 2.4630 ± 0.0150 fm | Δ = +0.34 fm (+14 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.677 ± 0.390 fm | 🍌 2.4630 ± 0.0150 fm | Δ = +0.21 fm (+9 %) |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -1.926 ± 1.417 μN | 🍌 -1.6816 μN (ENSDF) | Δ = -0.24 μN |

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

- **Input.** The measured ground-state Jπ (`1/2+`) sets the odd block's orbital l = 0; the moment is conditional on it.
- **Verdict (preregistered test fails).** Chart-wide rms 1.93 μN against 1.42 μN for free Schmidt lines and 0.92 μN for quenched Schmidt; closer than free Schmidt for 39 % of 646 scored nuclei.
- **This card is on the J = l + ½ branch,** where the hub g_l helps: rms 1.24 vs 1.59 μN for free Schmidt, closer for 67 %.

Related card `ion-4-7-q3` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 217.727 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M.J. Nurmia & R.W. Fink (1958) via FRIB; W. Nörtershäuser et al., PRL 102, 062503 (2009); Y. Ayyad et al., PRL 123, 082501 (2019); NUBASE2020; AME2020; ENSDF via IAEA Live Chart.
