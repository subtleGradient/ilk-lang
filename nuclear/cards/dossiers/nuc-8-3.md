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
| block-bond radius (0 fitted parameters) | 🍏 3.313 ± 0.500 fm | no measured radius | — |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -1.199 ± 1.417 μN | no measured moment | — |

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Odd-even bookkeeping.** Block bookkeeping (t blocks, lone n/p) produces a large spurious odd-even staggering.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Moment machine notes ([odd-block-moment results](../../theory/results/odd-block-moment.md)):

- **Input.** The measured ground-state Jπ (`(3/2-)`) sets the odd block's orbital l = 1; the moment is conditional on it.
- **Verdict (preregistered test fails).** Chart-wide rms 1.93 μN against 1.42 μN for free Schmidt lines and 0.92 μN for quenched Schmidt; closer than free Schmidt for 39 % of 646 scored nuclei.
- **This card is on the J = l + ½ branch,** where the hub g_l helps: rms 1.24 vs 1.59 μN for free Schmidt, closer for 67 %.
- **Weak input:** the Jπ input is tentative or conventional.

Related card `ion-8-3-q7` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 871.464 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

T.B. Webb et al. (2019) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
