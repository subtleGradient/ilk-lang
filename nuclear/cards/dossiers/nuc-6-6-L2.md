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

No machine computes excited or isomeric states. The machines' ground-state values for `nuc-6-6` are listed below for context only; they are not predictions for this state.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7662.0 ± 463.4 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -18 keV/nucleon = -0.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7642.7 ± 789.8 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -37 keV/nucleon = -0.4 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7662.0 ± 102.0 keV/nucleon | 🍌 7680.1446 keV/nucleon (AME2020) | Δ = -18 keV/nucleon = -0.2 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.956 ± 0.500 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.49 fm (+20 %) |
| alpha-bond radius | 🍏 2.956 ± 0.562 fm | 🍌 2.4702 ± 0.0022 fm | Δ = +0.49 fm (+20 %) |

**Not a test on this nuclide:** `nuc-6-6` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.

**Calibration nuclide:** `nuc-6-6` (A = 12) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Related card `ion-6-6-q5` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 490.018 eV; see the machine notes in [machines.md](../../theory/machines.md).

<!-- theory-notes:begin -->
**This is the theory side's flagship target.**
- **What exists so far:** machine #2 `alpha-gas-0plus` ([machines.md](../../theory/machines.md), rank 2) solves the n-α hyperspherical problem on Binyamin's 2α potential V_BO(R). For n = 3 the replica of the monograph's Hoyle solve gives an excitation of **7.466 MeV** against the measured **🍌 7.654 MeV** (machines.md). That is a 188 keV underestimate, our arithmetic.
- **Fruit:** the replica number is shown in prose only, not as a 🍏 card value. No *committed* `alpha-gas-0plus.json` exists yet (status 2026-12-07: outputs exist in `data/derived/` but are uncommitted work in progress in another session, with no results write-up yet, so they are not shown here), and the ¹²C case is the calibration seen before freezing ([alpha-gas preregistration](../../theory/results/alpha-gas-prereg.md), §3). The held-out tests are n ≥ 4 (¹⁶O, ²⁰Ne, ²⁴Mg, ²⁸Si).
- **Rerun:** when the machine publishes its JSON, rerun [`theory_sections.py`](../samples/theory_sections.py).
<!-- theory-notes:end -->

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

ENSDF via IAEA Live Chart (`data/ensdf/levels.csv`); NUBASE2020 (⁸Be); E. Epelbaum et al., PRL 106, 192501 (2011); theory/machines.md and alpha-gas-prereg.md.
