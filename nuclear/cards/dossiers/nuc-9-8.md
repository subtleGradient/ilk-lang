# nuc-9-8 — fluorine-17 (¹⁷F)

Draw 2 of [seed 20261217](../samples/draws-20261217.csv) · stratum `existence` · category `nuclide_known` · p(draw) ≈ 8.3e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. T½ = 64.4 s, β⁺ decay to ¹⁷O. It is ¹⁶O plus one loosely bound proton (S_p = 600 keV), the mirror of ¹⁷O. One of the first artificially made radioisotopes (1934).**

## Observed?

Wertenstein, 1934, Warsaw: α particles from radon on nitrogen, ¹⁴N(α,n)¹⁷F, T½ 1.2 min (NSR 1934We01; Nature 133, 564). The FRIB abstract notes that "Wertenstein is the sole author although M. Danysz and M. Zyw performed the actual experiments" ([FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/9/17.pdf)).

## Look away and look back

- **1 s:** 99 % remains.
- **1 hour:** ¹⁷O (stable).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 64.370(27) s (NUBASE2020) vs 🍌 64.49(16) s (ENSDF 1999 via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=17f)) | evaluations, 0.7σ apart |
| Jπ | 🍌 5/2⁺ | NUBASE2020 |
| μ | 🍌 +4.7213(3) μN | ENSDF via Live Chart |
| Q | 🍌 +0.076(4) b | ENSDF via Live Chart |
| S_p | 🍌 600.27(25) keV | Live Chart / AME2020 |
| mass excess | 🍌 1951.70(25) keV | AME2020 |
| isobaric analog state (T = 3/2) | 🍌 11193.0(1.9) keV | NUBASE2020 |

## Why it's interesting

The first excited state of ¹⁷F (1/2⁺, an s-wave proton bound by only about 100 keV) is the textbook *proton* halo state. That is general knowledge; the state's energy was not fetched here, see [drip lines](../notes/drip-lines.md). The ground-state μ is close to the d₅/₂ proton single-particle value (🍎 Schmidt), a classic shell-model check ([nuclear moments](../notes/nuclear-moments.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7550.9 ± 327.1 keV/nucleon | 🍌 7542.3284 keV/nucleon (AME2020) | Δ = +9 keV/nucleon = +0.1 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7548.8 ± 557.5 keV/nucleon | 🍌 7542.3284 keV/nucleon (AME2020) | Δ = +6 keV/nucleon = +0.1 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7682.0 ± 485.7 keV/nucleon | 🍌 7542.3284 keV/nucleon (AME2020) | Δ = +140 keV/nucleon = +2.4 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7721.6 ± 394.9 keV/nucleon | 🍌 7542.3284 keV/nucleon (AME2020) | Δ = +179 keV/nucleon = +3.0 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.310 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 3.059 ± 0.343 fm | no measured radius | — |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 +3.878 ± 2.914 μN | 🍌 4.7213 μN (ENSDF) | Δ = -0.84 μN |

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

- **Input.** The measured ground-state Jπ (`5/2+`) sets the odd block's orbital l = 2; the moment is conditional on it.
- **Verdict (preregistered test fails).** Chart-wide rms 1.93 μN against 1.42 μN for free Schmidt lines and 0.92 μN for quenched Schmidt; closer than free Schmidt for 39 % of 646 scored nuclei.
- **This card is on the J = l + ½ branch,** where the hub g_l helps: rms 1.24 vs 1.59 μN for free Schmidt, closer for 67 %.

Related card `ion-9-8-q8` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 1103.22 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

L. Wertenstein, Nature 133, 564 (1934) via FRIB; NUBASE2020; AME2020; IAEA Live Chart.
