# nuc-2-1 — helium-3 (³He)

Draw 9 of [seed 20261247](../samples/draws-20261247.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 1.1e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, and it is stable: the only stable nuclide with more protons than neutrons apart from ¹H (checked against NUBASE2020's stable entries). It is the product of tritium β decay, with Q = 18.59 keV (Live Chart), and was discovered in 1934 (FRIB).**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/2/3.pdf), verbatim: "In 1934, Oliphant et al. reported the discovery of 3 He “Transmutation Effects observed with Heavy Hydrogen” (1934Ol02). Deuterated ammonium chloride, ammonium sulphate, and orthophosphoric acid samples were bombarded with deuterons accelerated by 20 kV at the Cavendish Laboratory in Cambridge, UK, and the range of observed protons were measured. In addition, a large number of neutrons were observed. “It seems more probable that the diplons unite to form …"

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| abundance | 🍌 0.0002(2) % of He | NUBASE2020 |
| Jπ | 🍌 1/2⁺ | NUBASE2020 |
| μ | 🍌 −2.12762531 μN | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=3he) |
| charge radius | 🍌 1.9661(30) fm | Live Chart |
| mass excess | 🍌 14931.21888(6) keV | AME2020 |
| ³H → ³He Q | 🍌 18.592 keV (Live Chart Q_EC of ³He = −18.592 keV) | Live Chart |

## Why conventional theory finds this hard / expensive

Subclass `dripline` (sampler label). ³He is the simplest three-nucleon bound state with two protons. Ab initio calculations reproduce its binding only with a three-nucleon force fitted to the A = 3 systems (general), so it is a calibration point rather than a prediction ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 2448.7 ± 1853.5 keV/nucleon | 🍌 2572.68044 keV/nucleon (AME2020) | Δ = -124 keV/nucleon = -0.4 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 2448.7 ± 3159.1 keV/nucleon | 🍌 2572.68044 keV/nucleon (AME2020) | Δ = -124 keV/nucleon = -0.4 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 2448.7 ± 2777.7 keV/nucleon | 🍌 2572.68044 keV/nucleon (AME2020) | Δ = -124 keV/nucleon = -0.4 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 2448.7 ± 1919.4 keV/nucleon | 🍌 2572.68044 keV/nucleon (AME2020) | Δ = -124 keV/nucleon = -0.4 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.006 ± 0.500 fm | 🍌 1.9661 ± 0.0030 fm | Δ = +0.04 fm (+2 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.006 ± 0.229 fm | 🍌 1.9661 ± 0.0030 fm | Δ = +0.04 fm (+2 %) |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -1.926 ± 1.417 μN | 🍌 -2.12762531 μN (ENSDF) | Δ = +0.20 μN |

**Not a test on this nuclide:** `nuc-2-1` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.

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
- **Not a test on this nuclide:** its moment is reported in the monograph and excluded from scoring.

Related card `ion-2-1-q1` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 54.4158 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M.L. Oliphant, P. Harteck & E. Rutherford (1934) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
