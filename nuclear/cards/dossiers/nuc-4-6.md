# nuc-4-6 — beryllium-10 molecular-orbital states (¹⁰Be: α + α + 2n)

Draw 1 of [seed 20261239](../samples/draws-20261239.csv) · stratum **`expensive`** · subclass `cluster_state` · p(draw) ≈ 5.0e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. ¹⁰Be (ground state 1.39 My, a cosmogenic dating isotope) has excited states read as two α particles bound by two neutrons in "molecular" orbitals. In that picture the 0⁺₂ at 6.18 MeV starts a strongly deformed rotational band, with 2⁺ at 7.54 MeV and 4⁺ near 10.2 MeV (general, not checked). This hand-list card covers that family; per-state values are from ENSDF.**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/4/10.pdf), verbatim: "The existence of 10 Be was shown by Oliphant et al. at the Cavendish Laboratory in Cambridge, UK, in 1935: “Some Nuclear Transformations of Beryllium and Boron, and the Masses of the Light Elements” (1935Ol01). The range of charged particles produced in the reaction of deuterons on beryllium and their deflection through magnetic and electric fields was measured. “The proton group of range 26 cm can only be accounted for by assuming that a new isotope of …"

## Levels (ENSDF via Live Chart, `data/ensdf/levels.csv`)

| Level | E* | Jπ | T½ or Γ | Decay |
|---|---|---|---|---|
| g.s. | 0 | 0⁺ | 🍌 1.51(4) My (ENSDF) vs 🍌 1.387(12) My (NUBASE2020) | β⁻ |
| 2⁺₁ | 🍌 3368.03(3) keV | 2⁺ | 🍌 125(12) fs | γ |
| 2⁺₂ | 🍌 5958.39(5) keV | 2⁺ | 🍌 < 55 fs | γ |
| 1⁻ | 🍌 5959.9(6) keV | 1⁻ | — | γ |
| **0⁺₂** | 🍌 **6179.3(7) keV** | 0⁺ | 🍌 0.8 (+3 −2) ps | γ |
| 2⁻ | 🍌 6263.3(5.0) keV | 2⁻ | — | γ |
| 3⁻ | 🍌 7371(1) keV | 3⁻ | Γ 🍌 15.7(5) keV | n |
| **2⁺** | 🍌 **7542(1) keV** | 2⁺ | Γ 🍌 6.3(8) keV | n, α 3.5(1.2) % |
| (4⁻) | 🍌 9270 keV | (4⁻) | Γ 🍌 150(20) keV | n |
| 2⁺ | 🍌 9560(20) keV | 2⁺ | Γ 🍌 141(10) keV | n, α 0.16(4) % |
| 3⁻ | 🍌 10150(20) keV | 3⁻ | Γ 🍌 296(15) keV | α |

- **Ground-state half-life:** NUBASE2020 and ENSDF differ, 1.387(12) against 1.51(4) My, a 2.9σ difference (our arithmetic).
- **Thresholds:** S_n = 🍌 6812.3 keV (Live Chart). Levels above it decay by neutron emission, and the α branch of the 7.54 MeV 2⁺ points to ⁶He + α clustering.

## Why conventional theory finds this hard / expensive

Subclass `cluster_state`. States with two α cores plus valence neutrons in π/σ molecular orbitals sit near breakup thresholds. Shell-model bases converge poorly for such deformed, spatially extended configurations, so cluster models (molecular-orbit, AMD, generator-coordinate) are used instead. Ab initio calculations reach the low-lying states but not the σ-bond band head (general, not checked; [alpha clustering](../notes/alpha-clustering.md); [ab-initio methods](../notes/ab-initio-methods.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 6748.9 ± 556.0 keV/nucleon | 🍌 6497.6306 keV/nucleon (AME2020) | Δ = +251 keV/nucleon = +2.5 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 6409.2 ± 947.7 keV/nucleon | 🍌 6497.6306 keV/nucleon (AME2020) | Δ = -88 keV/nucleon = -0.9 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 6647.7 ± 833.3 keV/nucleon | 🍌 6497.6306 keV/nucleon (AME2020) | Δ = +150 keV/nucleon = +1.5 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 6299.3 ± 575.8 keV/nucleon | 🍌 6497.6306 keV/nucleon (AME2020) | Δ = -198 keV/nucleon = -2.0 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.781 ± 0.500 fm | 🍌 2.3550 ± 0.0170 fm | Δ = +0.43 fm (+18 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.656 ± 0.229 fm | 🍌 2.3550 ± 0.0170 fm | Δ = +0.30 fm (+13 %) |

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

Related card `ion-4-6-q3` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 217.726 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M.L.E. Oliphant et al. (1935) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart. ENSDF via IAEA Live Chart.
