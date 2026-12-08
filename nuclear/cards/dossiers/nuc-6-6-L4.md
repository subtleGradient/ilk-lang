# nuc-6-6-L4 — carbon-12, second 2⁺ state (the Hoyle state's rotational partner)

Draw 10 of [seed 20261218](../samples/draws-20261218.csv) · stratum **`expensive`** · subclass `cluster_state` · p(draw) ≈ 1.4e-2 (boosted)
(Id per [schema.md](../schema.md): ENSDF adopted level 4 of ¹²C.)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is a broad 2⁺ resonance near 10 MeV, predicted over 50 years ago as a rotational excitation of the Hoyle state and identified unambiguously in 2013. Its precise energy differs between ENSDF and the 2013 measurement.**

## Observed?

Zimmerman et al. (HIγS) used ¹²C(γ,α₀)⁸Be with an optical time-projection chamber and photon energies of 9.1–10.7 MeV. They gave "an unambiguous identification of the second 2⁺ state in ¹²C" ([PRL 110, 152502 (2013), arXiv:1303.4326](https://arxiv.org/abs/1303.4326)) with:
- E = 🍌 10.03(11) MeV
- total width 🍌 800(130) keV
- ground-state γ width 🍌 60(10) meV
- B(E2; 2⁺₂ → 0⁺₁) = 🍌 0.73(13) e²fm⁴ (0.45(8) W.u.)

## The two values

| Source | E* | Γ |
|---|---|---|
| ENSDF (via `data/ensdf/levels.csv`, level index 4) | 🍌 9870(60) keV | 🍌 850(85) keV |
| Zimmerman et al. 2013 | 🍌 10.03(11) MeV | 🍌 800(130) keV |

They are 1.3σ apart, which is consistent within the uncertainties. ENSDF's A = 12 evaluation may predate or average several experiments; not checked.

## Look away and look back

- **10⁻²¹ s:** decays to ⁸Be + α (Γ ≈ 0.8 MeV means T½ ≈ 6 × 10⁻²²; our arithmetic with the [half-life](../notes/half-life.md) note's conversion). ⁸Be then splits into two α in 🍌 81.9(3.7) as.
- **Net:** three α particles. A tiny γ branch (60 meV out of 800 keV) returns to the ¹²C ground state.

## Why conventional theory finds this hard / expensive

Subclass `cluster_state`. Whether the Hoyle state has a rotational band, and what its moment of inertia says about the 3α geometry (compact triangle, bent chain, or dilute gas), is a central question in cluster physics ([alpha clustering](../notes/alpha-clustering.md)). Harmonic-oscillator shell models do not converge for these states. Lattice EFT ([Epelbaum et al. 2011](https://doi.org/10.1103/PhysRevLett.106.192501)) and cluster models are the main tools.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine computes excited or isomeric states. The machines' ground-state values for `nuc-6-6` are listed below for context only; they are not predictions for this state.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7662.0 ± 463.4 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -18 keV/nucleon = -0.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7642.7 ± 789.8 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -37 keV/nucleon = -0.4 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7704.0 ± 694.4 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = +24 keV/nucleon = +0.3 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7475.6 ± 479.9 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -205 keV/nucleon = -2.5 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7662.0 ± 102.0 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -18 keV/nucleon = -0.2 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.956 ± 0.500 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.49 fm (+20 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.815 ± 0.229 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.35 fm (+14 %) |
| alpha-bond radius | 🍏 2.956 ± 0.562 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.49 fm (+20 %) |

**Not a test on this nuclide:** `nuc-6-6` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.

**Calibration nuclide:** `nuc-6-6` (A = 12) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **This card is in v2's one success region.** α-conjugate N = Z nuclei up to ⁴⁰Ca come within +0.3 to +5.3 MeV of experiment with zero fitted parameters (v1: −0.2 to −6.2).
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Related card `ion-6-6-q5` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 490.018 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

W.R. Zimmerman et al., PRL 110, 152502 (2013); ENSDF via IAEA Live Chart (`data/ensdf/levels.csv`); NUBASE2020 (⁸Be).
