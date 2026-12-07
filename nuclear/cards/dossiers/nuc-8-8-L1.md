# nuc-8-8-L1 — oxygen-16, first excited 0⁺ state (6.049 MeV)

Draw 10 of [seed 20261207](../samples/draws-20261207.csv) · stratum **`expensive`** · subclass `cluster_state` · p(draw) ≈ 6.7e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.
(Id per [schema.md](../schema.md): `-L1` is ENSDF adopted level 1; the sampler's first id was `nuc-8-8-x6049`.)

**Verdict: exists; well known since early nuclear spectroscopy. T½ = 🍌 67(5) ps. Because it is 0⁺ → 0⁺, it cannot emit a single γ ray and decays by e⁺e⁻ pair emission (E0). Lattice EFT pictures it as a square of four α clusters.**

## Observed?

Yes, a long-established state. The evaluated value is E* = 🍌 6049.4(10) keV, Jπ = 0⁺₂, T½ = 🍌 67(5) ps ([ENSDF via IAEA Live Chart levels](https://nds.iaea.org/relnsd/v1/data?fields=levels&nuclides=16o), evaluators Kelley, Tilley, Weller & Cheves, cut-off 1992-12-31). The first observation was not traced in this pass.

## Look away and look back

- **1 ps:** mostly still excited (T½ = 67 ps).
- **1 ns:** decayed to the ¹⁶O ground state by internal pair formation. 6049 keV is above the 1022 keV threshold. Internal conversion is negligible for this light, low-Z atom (generic).
- **1 s, 1 year:** stable ¹⁶O, with the positron annihilated into two 511 keV photons.

## How to make one

- **Inelastic scattering:** ¹⁶O(e,e′), (p,p′), (α,α′).
- **Reactions:** ¹⁵N(p,γ) or ¹²C(α,…) routes.
- **β decay:** ¹⁶N β⁻ populates ¹⁶O excited states. Feeding to the 0⁺₂ specifically was not checked.
- In stars it appears in helium burning: ¹²C(α,γ)¹⁶O proceeds through ¹⁶O structure, including the subthreshold states (generic).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| E* | 🍌 6049.4(10) keV | ENSDF (Live Chart) |
| T½ | 🍌 67(5) ps | ENSDF (Live Chart) |
| Jπ | 🍌 0⁺ | ENSDF |
| E0 strength ρ² | blank (not gathered) | — |
| next level | 🍌 3⁻ at 6129.89(4) keV, T½ 18.4(5) ps, μ = 1.668(12) μN | ENSDF (Live Chart) |

## Why conventional theory finds this hard / expensive

Subclass `cluster_state`.
- **Shell model:** the 0⁺₂ state is a 4-particle–4-hole excitation across the p–sd gap. In harmonic-oscillator-basis methods (no-core shell model), such states converge very slowly and need very large model spaces. This is a widely stated difficulty; I did not gather a specific source in this pass.
- **Lattice EFT** (Epelbaum et al.) reproduced the even-parity spectrum, EM properties and transition rates. In that calculation the ground state is "a tetrahedral configuration of alpha clusters" and the first excited 0⁺ has "a square configuration of alpha clusters" ([Epelbaum et al., PRL 112, 102501 (2014)](https://doi.org/10.1103/PhysRevLett.112.102501)). The same collaboration did the first ab initio Hoyle-state calculation ([PRL 106, 192501 (2011)](https://doi.org/10.1103/PhysRevLett.106.192501)). Both are supercomputer Monte Carlo calculations.
- This is a natural target for a geometric theory, since the conventional answer is literally geometric: tetrahedron versus square.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine computes excited or isomeric states. The machines' ground-state values for `nuc-8-8` are listed below for context only; they are not predictions for this state.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7962.6 ± 347.5 keV/nucleon | 🍌 7976.2072 keV/nucleon (AME2020) | Δ = -14 keV/nucleon = -0.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7933.7 ± 592.3 keV/nucleon | 🍌 7976.2072 keV/nucleon (AME2020) | Δ = -43 keV/nucleon = -0.7 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 8025.7 ± 516.0 keV/nucleon | 🍌 7976.2072 keV/nucleon (AME2020) | Δ = +49 keV/nucleon = +0.8 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7705.1 ± 419.6 keV/nucleon | 🍌 7976.2072 keV/nucleon (AME2020) | Δ = -271 keV/nucleon = -4.3 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7962.6 ± 106.0 keV/nucleon | 🍌 7976.2072 keV/nucleon (AME2020) | Δ = -14 keV/nucleon = -0.2 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.078 ± 0.500 fm | 🍌 2.6991 ± 0.0052 fm | Δ = +0.38 fm (+14 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.926 ± 0.390 fm | 🍌 2.6991 ± 0.0052 fm | Δ = +0.23 fm (+8 %) |
| alpha-bond radius | 🍏 3.078 ± 0.586 fm | 🍌 2.6991 ± 0.0052 fm | Δ = +0.38 fm (+14 %) |

**Calibration nuclide:** `nuc-8-8` (A = 16) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.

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

Related card `ion-8-8-q7` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 871.478 eV; see the machine notes in [machines.md](../../theory/machines.md).

<!-- theory-notes:begin -->
Read these with care:
- The ground-state binding of ¹⁶O comes within 0.2 MeV, but ¹⁶O sits inside alpha-bond's calibration split (A ≤ 28). The light α-conjugate regime is the one this engine was built in, so this is not evidence for the chart-wide extension (see the block-bond results).
- **The state on this card (the 0⁺₂ at 6.049 MeV) has no 🍏 value yet.** It is the target of machine #2 `alpha-gas-0plus` (the dilute nα 0⁺ "Hoyle analogue"; [machines.md](../../theory/machines.md)). That machine's work files (`theory/results/alpha-gas-work/`) cover only n = 3 (¹²C) so far. There, the replica gives an excitation of 7.466 MeV against the measured 7.654 MeV Hoyle state. No n = 4 (¹⁶O) number exists. Note also that the usual candidate for a dilute 4α state in ¹⁶O is not the 6.049 MeV state but a higher 0⁺ near the 4α threshold (`nuc-8-8-L35` at 15.097 MeV, in the sampler's cluster list). That is general knowledge of the cluster literature, not verified here.
<!-- theory-notes:end -->

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

ENSDF evaluation of A = 16 (Tilley, Weller et al.) via the IAEA Live Chart API; E. Epelbaum et al., PRL 112, 102501 (2014) and PRL 106, 192501 (2011).
