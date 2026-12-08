# nuc-2-8 — helium-10 (¹⁰He)

Draw 10 of [seed 20261216](../samples/draws-20261216.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 4.2e-5 (hole-boosted, B = 4)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists only as a two-neutron-unbound resonance: 2 protons and 8 neutrons, the most neutron-rich helium seen. It falls apart into ⁸He + 2n in about 10⁻²¹ s. Evaluations disagree on that lifetime by a factor of about 6.**

## Observed?

- **First observation:** Korsheninnikov et al., 1994, at RIKEN RIPS. A 61 MeV/u ¹¹Li beam on C and CD₂ targets, with ⁸He + 2n triple coincidences. "Experimental data show a peak that can be explained as a resonance ¹⁰He, which is unbound by 1.2 ± 0.3 MeV and its width is less than 1.2 MeV" (NSR 1994Ko16; PLB 326, 31). Per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/2/10.pdf).
- **Earlier:** the instability of ¹⁰He had been shown in 1967 (Cosper, Cerny & Gatti).

## The lifetime disagreement

| Source | Value |
|---|---|
| [NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt) | T½ = 🍌 260(40) ys; 2n = 100 %; mass excess 🍌 49200(90) keV |
| ENSDF (2004 cut-off) via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=10he) | width Γ = 🍌 0.3(2) MeV, which the API converts to T½ = 1.5(1.0) × 10⁻²¹ s; decay listed as "N" |

NUBASE's own conversion is T½ [s] ≈ 4.562 × 10⁻²² / Γ [MeV] ([half-life](../notes/half-life.md)). So 260 ys corresponds to Γ ≈ 1.75 MeV, against ENSDF's 0.3 MeV (our arithmetic). That is a factor of about 6. **Resolved** ([verdict](../weird/he10-half-life.md)): ENSDF (2004) uses the 1994 width, while NUBASE2020 averages two 2010 widths of 1.76(27) MeV, giving 260(40) ys. Prefer NUBASE.

The Live Chart also gives S_n = 🍌 −190(104) keV.

## Look away and look back

- **10⁻²⁰ s:** ⁸He + 2 n.
- **1 s:** ⁸He (🍌 119.5(1.5) ms; β⁻n 16(1) %, β⁻t 0.9(1) %; NUBASE2020) has β⁻-decayed, partly with neutron or triton emission. The products are Li isotopes and neutrons, ending as ⁷Li/⁸Be→2α and neutrons. Not traced in detail.

## Why conventional theory finds this hard / expensive

Subclass `dripline`.
- ¹⁰He = ⁸He + n + n is a three-body continuum problem. Whether its ground state is narrow or broad, and whether its configuration is s-wave or p-wave dominated, depends on the ⁹He interaction, itself an unbound and debated system.
- Measured widths depend on the production reaction, because final-state interactions shape the peak ([invariant-mass spectroscopy](../notes/invariant-mass-spectroscopy.md)). This is plausibly why the two evaluations differ.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 4104.1 ± 556.0 keV/nucleon | 🍌 2995.134 keV/nucleon (AME2020) | Δ = +1109 keV/nucleon = +11.1 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 4802.1 ± 947.7 keV/nucleon | 🍌 2995.134 keV/nucleon (AME2020) | Δ = +1807 keV/nucleon = +18.1 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 5049.7 ± 825.7 keV/nucleon | 🍌 2995.134 keV/nucleon (AME2020) | Δ = +2055 keV/nucleon = +20.5 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4251.5 ± 671.4 keV/nucleon | 🍌 2995.134 keV/nucleon (AME2020) | Δ = +1256 keV/nucleon = +12.6 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.596 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.481 ± 0.343 fm | no measured radius | — |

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

Related card `ion-2-8-q1` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 54.4227 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A.A. Korsheninnikov et al., PLB 326, 31 (1994) via FRIB; NUBASE2020; IAEA Live Chart (ENSDF, A = 10, cut-off 2004).
