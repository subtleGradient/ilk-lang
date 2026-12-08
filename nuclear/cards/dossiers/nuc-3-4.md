# nuc-3-4 — lithium-7 (⁷Li)

Draw 10 of [seed 20261237](../samples/draws-20261237.csv) · stratum `existence` · category `nuclide_known` · p(draw) ≈ 2.8e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, and it is stable (95 % of natural Li). It is also the centre of the "cosmological lithium problem": Big Bang nucleosynthesis predicts about 3 times more primordial ⁷Li than old halo stars show (general; not re-fetched).**

## Observed?

Aston & Thomson, 1921, Cavendish, "The Constitution of Lithium" (NSR 1921As02), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/3/7.pdf).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| abundance | 🍌 95.15(1.71) % (large uncertainty: natural and commercial Li vary, general) | NUBASE2020 |
| μ | 🍌 +3.256407 μN | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=7li) |
| Q | 🍌 −0.04 b | ENSDF via Live Chart |
| charge radius | 🍌 2.4440(420) fm | Live Chart |
| S_n / S_p | 🍌 7251.1 / 9974.0 keV | Live Chart |
| mass excess | 🍌 14907.105(4) keV | AME2020 |

Related: [⁷Li Rydberg holes](../samples/coverage.md) (no ⁷Li Rydberg card yet); [Li⁻](ion-3-4-qm1.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 5493.0 ± 794.3 keV/nucleon | 🍌 5606.4401 keV/nucleon (AME2020) | Δ = -113 keV/nucleon = -0.8 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 6162.9 ± 1353.9 keV/nucleon | 🍌 5606.4401 keV/nucleon (AME2020) | Δ = +556 keV/nucleon = +3.9 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 5493.8 ± 1179.5 keV/nucleon | 🍌 5606.4401 keV/nucleon (AME2020) | Δ = -113 keV/nucleon = -0.8 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 5548.2 ± 959.1 keV/nucleon | 🍌 5606.4401 keV/nucleon (AME2020) | Δ = -58 keV/nucleon = -0.4 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.663 ± 0.500 fm | 🍌 2.4440 ± 0.0420 fm | Δ = +0.22 fm (+9 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.573 ± 0.390 fm | 🍌 2.4440 ± 0.0420 fm | Δ = +0.13 fm (+5 %) |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 +3.248 ± 2.914 μN | 🍌 3.256407 μN (ENSDF) | Δ = -0.01 μN |

**Not a test on this nuclide:** `nuc-3-4` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.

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
- **Not a test on this nuclide:** its moment is reported in the monograph and excluded from scoring.

Related card `ion-3-4-q2` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 122.456 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

F.W. Aston & G.P. Thomson (1921) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
