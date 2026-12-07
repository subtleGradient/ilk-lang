# nuc-8-9 — oxygen-17 (¹⁷O)

Draw 28 of [seed 20261243](../samples/draws-20261243.csv) · stratum `existence` · category `nuclide_known` · p(draw) ≈ 2.9e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, and it is stable: the only stable odd-A oxygen (0.038 %), one neutron outside doubly magic ¹⁶O. Its 5/2⁺ spin makes it the NMR-active oxygen nucleus (general).**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/8/17.pdf), verbatim: "Blackett identified 17 O for the first time in 1925 in the paper “The Ejection of Protons from Nitrogen Nuclei, Photographed by the Wilson Method” at Cambridge (1925Bl01). The tracks of alpha-particles from a thorium B + C source (212 Pb and 212 Bi) in a condensation chamber were photographed. “But amongst these normal forks due to elastic collisions, eight have been found of a strikingly different type... These eight tracks undoubtedly represent the …"

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| abundance | 🍌 0.03835(96) % | NUBASE2020 |
| Jπ | 🍌 5/2⁺ | NUBASE2020 |
| μ | 🍌 −1.893543 μN | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=17o) |
| Q | 🍌 −0.0256 b | ENSDF via Live Chart |
| charge radius | 🍌 2.6932(75) fm | Live Chart |
| S_n | 🍌 4143 keV | Live Chart |
| T = 3/2 analog | 🍌 11078.78(17) keV, 1/2⁻ | NUBASE2020 |

- **Moment:** a single d₅/₂ neutron outside ¹⁶O (general) makes ¹⁷O a reference single-particle nucleus.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7683.4 ± 327.1 keV/nucleon | 🍌 7750.7291 keV/nucleon (AME2020) | Δ = -67 keV/nucleon = -1.1 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7954.3 ± 557.5 keV/nucleon | 🍌 7750.7291 keV/nucleon (AME2020) | Δ = +204 keV/nucleon = +3.5 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7837.3 ± 490.2 keV/nucleon | 🍌 7750.7291 keV/nucleon (AME2020) | Δ = +87 keV/nucleon = +1.5 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7881.9 ± 338.7 keV/nucleon | 🍌 7750.7291 keV/nucleon (AME2020) | Δ = +131 keV/nucleon = +2.2 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.089 ± 0.500 fm | 🍌 2.6932 ± 0.0075 fm | Δ = +0.40 fm (+15 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.933 ± 0.229 fm | 🍌 2.6932 ± 0.0075 fm | Δ = +0.24 fm (+9 %) |
| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 -0.985 ± 1.417 μN | 🍌 -1.893543 μN (ENSDF) | Δ = +0.91 μN |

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

Related card `ion-8-9-q7` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 871.48 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

P.M.S. Blackett (1925) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
