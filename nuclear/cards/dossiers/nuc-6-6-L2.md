# nuc-6-6-L2 — the Hoyle state (carbon-12, 0⁺₂ at 7.654 MeV)

Draw 1 of [seed 20261220](../samples/draws-20261220.csv) · stratum **`expensive`** · subclass `cluster_state` · p(draw) ≈ 6.2e-2 (boosted with `--focus ion,cluster_state:10`)
(Id per [schema.md](../schema.md): ENSDF adopted level 2 of ¹²C.)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the state that makes carbon in stars: a 0⁺ resonance just 0.38 MeV above the three-α threshold. Hoyle predicted it from the cosmic carbon abundance before it was measured. It almost always falls back apart into three α particles; the rare γ decays to the ¹²C ground state are what produce carbon.**

## Measured

From ENSDF via the IAEA Live Chart (`data/ensdf/levels.csv`, level index 2):
- E* = 🍌 7654.07(19) keV
- Jπ = 0⁺
- total width Γ = 🍌 9.3(9) eV

The three-α threshold (S₃α) is 🍌 7274.7 keV (AME2020, as listed in the [alpha-gas preregistration](../../theory/results/alpha-gas-prereg.md)). So the state lies 379 keV above it (our arithmetic).

**History.** Hoyle's prediction (1953) and its confirmation at Caltech are standard history; the primary papers were not retrieved here.

## Look away and look back

- **Lifetime:** Γ = 9.3 eV gives T½ ≈ 4.9 × 10⁻¹⁷ s (our arithmetic: 4.562 × 10⁻²² s / 9.3 × 10⁻⁶ MeV).
- **After:** almost always ⁸Be + α, then three α (⁸Be lives 🍌 81.9(3.7) as). A tiny fraction (radiative width of order meV against 9.3 eV; not fetched here) de-excites by γ cascade through the 4.44 MeV 2⁺ state, or by e⁺e⁻ pair emission to the ground state, leaving stable ¹²C.

## How to make one

- **In stars:** helium burning at about 10⁸ K. Two α particles form ⁸Be momentarily, and a third α captures resonantly into the Hoyle state (triple-α process).
- **In the lab:** inelastic scattering ¹²C(α,α′), (p,p′), (e,e′), or β decay of ¹²B and ¹²N.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| E* | 🍌 7654.07(19) keV | ENSDF |
| Γ (total) | 🍌 9.3(9) eV | ENSDF |
| Jπ | 0⁺ | ENSDF |
| radiative / pair widths | not fetched | — |
| rotational partner (2⁺₂) | 🍌 10.03(11) MeV per Zimmerman et al. 2013; see [nuc-6-6-L4](nuc-6-6-L4.md) | — |

## Why conventional theory finds this hard / expensive

Subclass `cluster_state`.
- In harmonic-oscillator no-core shell models the Hoyle state does not converge at feasible basis sizes.
- It was first computed ab initio only in 2011, by lattice EFT on supercomputers ([Epelbaum et al., PRL 106, 192501 (2011)](https://doi.org/10.1103/PhysRevLett.106.192501)). Their abstract notes that "nuclear theorists have not yet uncovered the nature of this state from first principles" before that work.
- Cluster models describe it as a dilute gas of three α particles, an "α condensate" (see [alpha clustering](../notes/alpha-clustering.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

**alpha-gas computes this state** (first rows below). The other machines' values are for the ground state `nuc-6-6`, listed for context only.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| alpha-gas 0⁺, **preregistered rule** (same state as D1) (largest inner rms below the K = 0 barrier; 0 fitted parameters) | 🍏 +371.8 ± 187 keV above threshold (E_x = 7646.5 keV) | 🍌 E_x = 7654.07 ± 0.19 keV → +379.4 keV above the 3α threshold (ENSDF; AME2020 threshold 7274.7 keV) | Δ = -8 keV (calibration, not scored) |
| block-bond BB-0 (0 fitted parameters) | 🍏 7662.0 ± 463.4 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -18 keV/nucleon = -0.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7642.7 ± 789.8 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -37 keV/nucleon = -0.4 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7704.0 ± 694.4 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = +24 keV/nucleon = +0.3 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7475.6 ± 479.9 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -205 keV/nucleon = -2.5 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7662.0 ± 102.0 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -18 keV/nucleon = -0.2 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.956 ± 0.500 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.49 fm (+20 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.815 ± 0.229 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.35 fm (+14 %) |
| alpha-bond radius | 🍏 2.956 ± 0.562 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.49 fm (+20 %) |

**Not a test on this state:** `nuc-6-6` is an alpha-gas **calibration** case (A ≤ 12), seen before the preregistration was frozen ([alpha-gas-prereg.md](../../theory/results/alpha-gas-prereg.md) §3). Agreement here is not a prediction.

Alpha-gas notes ([alpha-gas results](../../theory/results/alpha-gas.md)):

- **Model.** Point α bosons with the theory's pairwise 2α potential V_BO ("text" anchor, A-AG-2); no 3α force (A-AG-3).
- **Chart-wide verdict.** ¹²C reproduced (+0.372 vs +0.379 MeV, calibration). Held out: ¹⁶O consistent, ²⁰Ne miss, ²⁴Mg miss or consistent-with-σ≈2 MeV; no hits under either rule. For n ≥ 5 the pairwise attraction pulls the gas state *below* the nα threshold, opposite to every candidate and conventional α-boson model.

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

<!-- theory-notes:begin -->
**The monograph's own Hoyle number.** NG prints 7.466 MeV. The machine's replica of that solve reproduces it exactly, but [alpha-gas results](../../theory/results/alpha-gas.md) §2 finds it "is not a property of his potential". Four recipe choices move it by 0.5–1.3 MeV each:
- the 12.5 fm box;
- a spurious K = 2 channel;
- a curve 0.464 MeV/pair deeper than the stated V_BO;
- a literal ground energy from a different calculation.

The machine value in the table above uses the preregistered "text" convention. The results file calls its 7 keV agreement "partly luck", since the anchor-convention sensitivity is ±0.19 MeV.
<!-- theory-notes:end -->

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

ENSDF via IAEA Live Chart (`data/ensdf/levels.csv`); NUBASE2020 (⁸Be); E. Epelbaum et al., PRL 106, 192501 (2011); theory/machines.md and alpha-gas-prereg.md.
