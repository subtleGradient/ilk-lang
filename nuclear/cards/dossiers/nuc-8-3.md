# nuc-8-3 — oxygen-11 (¹¹O)

Draw 6 of [seed 20261241](../samples/draws-20261241.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 5.1e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, as a two-proton-unbound resonance (T½ ≈ 200 ys) discovered in 2019. It is the mirror of the halo nucleus [¹¹Li](nuc-3-8.md).**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/8/11.pdf), verbatim: "Webb et al. reported the discovery of 11 O in the 2019 paper entitled “First Observation of Unbound 11 O, the Mirror of the Halo Nucleus 11 Li” (2019We03). A secondary 13 O beam was produced from a 150 MeV/nucleon 16 O beam at the National Superconducting Cyclotron Facility at Michigan State University. The 11 O isotopes were then populated via two-neutron knockout reaction on a 1-mm thick 9 Be …"

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 198(12) ys (NUBASE2020); Live Chart gives a width of 1.30 MeV | evaluations |
| decay | 2p = 100 % | NUBASE2020 |
| Jπ | 🍌 (3/2⁻) | NUBASE2020 |
| S_p | 🍌 −1650 keV | [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=11o) |
| mass excess | 🍌 47740(60) keV | AME2020 |

## Why conventional theory finds this hard / expensive

Subclass `dripline`. As the mirror of a two-neutron halo, ¹¹O tests isospin symmetry in the continuum. With Coulomb barriers in place of halo tails, s-wave mirror states shift by amounts that need continuum-coupled calculations (general) ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 3346.2 ± 505.5 keV/nucleon | 🍌 3162.4372 keV/nucleon (AME2020) | Δ = +184 keV/nucleon = +2.0 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 4739.7 ± 861.6 keV/nucleon | 🍌 3162.4372 keV/nucleon (AME2020) | Δ = +1577 keV/nucleon = +17.3 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 4527.1 ± 750.6 keV/nucleon | 🍌 3162.4372 keV/nucleon (AME2020) | Δ = +1365 keV/nucleon = +15.0 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 4042.6 ± 610.3 keV/nucleon | 🍌 3162.4372 keV/nucleon (AME2020) | Δ = +880 keV/nucleon = +9.7 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.313 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 3.192 ± 0.343 fm | no measured radius | — |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -1.199 ± 1.417 μN | no measured moment | — |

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

- **Input.** The measured ground-state Jπ (`(3/2-)`) sets the odd block's orbital l = 1; the moment is conditional on it.
- **Verdict (preregistered test fails).** Chart-wide rms 1.93 μN against 1.42 μN for free Schmidt lines and 0.92 μN for quenched Schmidt; closer than free Schmidt for 39 % of 646 scored nuclei.
- **This card is on the J = l + ½ branch,** where the hub g_l helps: rms 1.24 vs 1.59 μN for free Schmidt, closer for 67 %.
- **Weak input:** the Jπ input is tentative or conventional.

Related card `ion-8-3-q7` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 871.464 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

T.B. Webb et al. (2019) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
