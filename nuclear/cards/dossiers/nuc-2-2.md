# nuc-2-2 — helium-4 (⁴He, the α particle)

Draw 24 of [seed 20261236](../samples/draws-20261236.csv) · stratum `existence` · category `nuclide_known` · tags `dripline` · p(draw) ≈ 8.7e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, and it is the most tightly bound light nucleus: 28.30 MeV total, 7.07 MeV per nucleon (our arithmetic from AME2020 masses). It has no bound excited states; the first is a 0⁺ resonance at 20.2 MeV. It is the building block of α decay, α clustering and the triple-α process.**

## Observed?

Rutherford, 1908, Manchester: "The Charge and Nature of the α-Particle" (NSR 1908Ru03), "can be considered as the first identification of the ⁴He isotope", per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/2/4.pdf).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| mass excess | 🍌 2424.91587(15) keV | AME2020 |
| S_n / S_p | 🍌 20577.6 / 19813.9 keV | Live Chart |
| charge radius | 🍌 1.6755(28) fm (compilation via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=4he)) | — |
| abundance | 🍌 99.9998(2) % of He | NUBASE2020 |

**Charge radius:** the muonic-⁴He-ion measurement (Krauth et al. 2021) is five times more precise than electron scattering ([exotic-muonic-nuc-2-2-ion](exotic-muonic-nuc-2-2-ion.md)); its value was not transcribed.

## Excited states (ENSDF via Live Chart)

| Level | E* | Jπ | Γ | Decay |
|---|---|---|---|---|
| 0⁺₂ | 🍌 20210 keV | 0⁺ | 🍌 0.50 MeV | p 100 % |
| 0⁻ | 🍌 21010 keV | 0⁻ | 🍌 0.84 MeV | p 76 %, n 24 % |
| 2⁻ | 🍌 21840 keV | 2⁻ | 🍌 2.01 MeV | p 63 %, n 37 % |

**Monopole puzzle.** A MAMI electron-scattering measurement of the 0⁺₁ → 0⁺₂ monopole transition form factor (Q² = 0.5–5.0 fm⁻²) is titled "Measurement of the α-Particle Monopole Transition Form Factor Challenges Theory: A Low-Energy Puzzle for Nuclear Forces?" ([PRL 130, 152502 (2023)](https://doi.org/10.1103/PhysRevLett.130.152502)). The comparison values are in the part of the abstract not retrieved.

## Why it matters (general)

- **α decay and clustering:** see [alpha clustering](../notes/alpha-clustering.md).
- **The Hoyle state:** [nuc-6-6-L2](nuc-6-6-L2.md).
- **Big Bang nucleosynthesis:** about 25 % of baryonic mass.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7060.8 ± 1390.1 keV/nucleon | 🍌 7073.9156 keV/nucleon (AME2020) | Δ = -13 keV/nucleon = -0.1 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7060.8 ± 2369.3 keV/nucleon | 🍌 7073.9156 keV/nucleon (AME2020) | Δ = -13 keV/nucleon = -0.1 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7060.8 ± 2064.2 keV/nucleon | 🍌 7073.9156 keV/nucleon (AME2020) | Δ = -13 keV/nucleon = -0.1 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7060.8 ± 1678.4 keV/nucleon | 🍌 7073.9156 keV/nucleon (AME2020) | Δ = -13 keV/nucleon = -0.1 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7060.8 ± 93.6 keV/nucleon | 🍌 7073.9156 keV/nucleon (AME2020) | Δ = -13 keV/nucleon = -0.1 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 1.690 ± 0.500 fm | 🍌 1.6755 ± 0.0028 fm | Δ = +0.01 fm (+1 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 1.690 ± 0.390 fm | 🍌 1.6755 ± 0.0028 fm | Δ = +0.01 fm (+1 %) |
| alpha-bond radius | 🍏 1.690 ± 0.322 fm | 🍌 1.6755 ± 0.0028 fm | Δ = +0.01 fm (+1 %) |

**Not a test on this nuclide:** `nuc-2-2` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.

**Calibration nuclide:** `nuc-2-2` (A = 4) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.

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

Related card `ion-2-2-q1` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 54.4183 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

E. Rutherford & H. Geiger (1908) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart. ENSDF via IAEA Live Chart.
