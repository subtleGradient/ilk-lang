# Gate 1: the two readings of the α–α Saito seam projector

Gate 1 of the [calculator planning gates](../../decision-records/calculator-planning-gates.md);
task [task-nuclear-calc-three-cluster-projector](../../../.tasks/task-nuclear-calc-three-cluster-projector.md).
Code: [`alpha_projector.py`](../machines/alpha_projector.py). Raw output:
[`alpha-projector-work/pair.json`](alpha-projector-work/pair.json) and
[`pair.log`](alpha-projector-work/pair.log). Not a prediction and not a fit: nothing measured
enters any number here.

## Bottom line

1. **The source states one rule and displays another, at both pins.** NG L958 (identical at
   `d2bda8d` and `01ada1f`) excludes oscillator states with 2n_r + L < 4 at width
   B_αα = ½√(b_I² + b_J²). The displayed operator, NG L961, removes only 0s and 0p. For two
   identical spin-0 α only even L exists, so 0p is absent anyway: the displayed operator
   is effectively "remove 0s". The text rule removes 0s, **1s and 0d**.
2. **Normalized 1s and 0d states fed through each reading** (B_αα = 1.0112 fm):
   displayed Π_A keeps both (⟨χ|Π_A|χ⟩ = 1.000000); text Π_B annihilates both
   (|Π_B χ|² < 1e-31). The N = 4 states 2s, 1d and 0g pass both readings unchanged.
3. **Exact antisymmetrization of the theory's own α Slater packets implements the text rule.**
   The Brink norm kernel [det B]⁴ that M04 and M05 use has relative-motion eigenvalues
   μ_N = 0, 0, **0**, 0, 3/4, 0, 15/16, … for N = 0…6. N = 2 (1s and 0d together) is
   exactly Pauli-forbidden; odd N vanish by boson symmetry. This is the standard
   Wildermuth–Tang result for α + α; we rederived it from the code's overlap form (§2).
4. **Neither script contains an explicit α–α seam projector of either form, at either pin.**
   The microscopic GCM parts (M04's ⁸Be bracket, M05 Stage 2) get the text rule implicitly
   from the determinant. The point-α hyperspherical Hoyle solve that consumes V_BO (M04
   `01ada1f` L1880–1905; `d2bda8d` L3174–3202) applies **no projector**. It takes the second
   eigenvalue (`eigh(h_hyp)[0][1]`), a root-index choice rather than a projector.
5. **Effect on α–α pair energies** (pairwise V_BO "text" curve, OCM with λ → ∞, solved
   exactly at each energy). Measured ⁸Be: +91.84 keV, Γ = 5.57 eV.

   | ⁸Be channel | no projector | Π_A displayed (0s) | Π_B text (0s, 1s, 0d) |
   |---|---|---|---|
   | 0⁺ E_R (MeV) | **+0.249** | **+0.378** | **+0.60** (0.50–0.60 by interior radius) |
   | 0⁺ Γ (MeV) | 0.0125 | 0.082 | 0.26–0.66 (above the 0.48 MeV crest; broad) |
   | 2⁺ peak (MeV) | +2.96, very broad | +2.96, unchanged | +3.20, very broad |
   | 4⁺ | no peak to 6 MeV | no peak | no peak |

   Both readings move ⁸Be away from measurement. The text reading turns the sub-barrier
   0⁺ resonance into a broad above-barrier state. The 2⁺ moves only under the text reading
   (0d removed), by +0.24 MeV.
6. **Radial root indexing** (Binyamin's [#108 reply](https://github.com/lilalittle/asymmetric-tensor/issues/108),
   item 3) gives no α–α 0⁺ state under either reading. The local V_BO supports exactly one
   localized L = 0 root, the +0.249 MeV state. Skipping one root (displayed reading) or two
   (text reading) leaves only discretized continuum (interior probability ≤ 0.17 at all
   box sizes; §3).

**Verdict.** The operator the theory's microscopic machinery actually implements, and the
one Binyamin's [#106 reply](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7475121913)
endorses ("0p-shell two-cluster Pauli floor (4 oscillator quanta per added α)"), is the
**text rule 2n_r + L ≥ 4**. The displayed L961 equation is inconsistent with it and should
list 1s and 0d instead of 0p. What remains unresolved is narrower: whether a Pauli projector
should be applied *on top of* V_BO at all. V_BO is itself the diagonal energy of
antisymmetrized packets; its +9 MeV "Saito core" (NG L1204) is a local imitation of the same
exclusion. Applying Π_B to it may double count. Both readings, and "no projector", are
kept. No tuning between them. Question posted on #106 (§5).

## 1. What each source and script uses

| Source (pin) | Lines | Operator |
|---|---|---|
| NG text, `d2bda8d` = `01ada1f` | L958 | 2n_r + L < 4 excluded, B_αα = ½√(b_I² + b_J²) |
| NG displayed equation, both pins | L961 | 1 − \|0s⟩⟨0s\| − Σ_m \|0p,m⟩⟨0p,m\| ("enforcing 2n_r + L ≥ 4") |
| NG ⁸Be seam table, `01ada1f` | L1288 | "2n_r + L = 4 seam": consistent with the text rule |
| NG anchor-core theorem, `01ada1f` | L1355 | occupied space 2n_r + L ≤ (N_osc^min − 1)B_I, Π_seam = 1 − P_occ: generic oscillator-count rule |
| M04 `01ada1f` microscopic GCM | `solve_hw_spectrum` L603–620; ⁸Be bracket L1805–1838 | exact Slater determinant. Forbidden N = 0, 2 components have zero norm. Near-null norm eigenvalues are dropped (`ev > 2e-3`, L617). Text rule, implicitly |
| M04 `01ada1f` point-α Hoyle | L1863–1905 | V_BO local potential, **no projector**. Second eigenvalue taken. Still has K = 2 in `k_modes` (L1880) and `v2a -= v2a[-1]` without the Coulomb term (L1876), the two bugs Binyamin confirmed on #106 |
| M04 `d2bda8d` | L935–952 (cutoff), L3122–3203 (Hoyle) | same as above |
| M05 `01ada1f` Stage 2 SU(4) | `su4_proj_alphasq` L593–612 | [∏ s]⁴ = [det B_orb]⁴ with a singular-value floor 1e-11: exact antisymmetrization. Text rule for each pair, and the multi-cluster floors |
| M05 `01ada1f` heavy α decay | `heavy_alpha_wkb` L1314–1340 | G = 2n_r + L used only as a quanta count in the assault frequency |

No script implements the displayed L961 operator.

## 2. Brink norm kernel (why exact antisymmetrization is the text rule)

M04/M05 orbitals are exp(−(r − Z)²/(2b²)) with b = b_core = 1.43 fm (M04 `ortho_mat` overlap
exp(−d²/(4b²)), L481–486). For α centres at ±R/2 (bra) and ±R′/2 (ket), each of the four
spin–isospin species has

  det B = e^{−(R² + R′²)/(8b²)} · 2 sinh y,  y = R·R′/(4b²),

so [det B]⁴ = e^{−(R² + R′²)/(2b²)} (2 cosh 4y − 8 cosh 2y + 6). The unantisymmetrized product
is e^{−(R² + R′²)/(2b²)} e^{4y}. The power y^N belongs to the N-quantum relative oscillator
shell (oscillator length b/√2 = B_αα, all L = N, N − 2, …). So

  μ_N = ½(1 + (−1)^N)(1 − 4·2^{−N}) + 3δ_{N0}  →  0, 0, 0, 0, 3/4, 0, 15/16, 0, 63/64.

Checks: the closed form of det B matches explicit 2 × 2 Gaussian overlaps to 1e-13 relative
error (200 random R, R′), and the series reproduces 2cosh4y − 8cosh2y + 6 to 6e-13 on
|y| ≤ 1.5. Because μ_N depends only on N, 1s and 0d are excluded together. A projector that
removes 0s but keeps 1s and 0d does not correspond to any antisymmetrized α + α state.

## 3. Pair energies: method and checks

- **Potential.** V_BO "text" curve: [`alpha-gas-vbo-curve.json`](../../cards/data/derived/alpha-gas-vbo-curve.json),
  from the **`d2bda8d`** M04 kernel (sha256 `7ab92882…`), joined to bare Coulomb at 12.42 fm.
  This is the preregistered curve of [alpha-gas](alpha-gas.md). It was not recomputed at
  `01ada1f`: the decision record forbids silently substituting new M04. The new M04 Hoyle
  block changed its box-inertia term (`delta_t_box_unified`, L1869), so the `01ada1f` V_BO
  may differ. Open.
- **OCM, exact.** Regular solution u = u₀ + Σ c_f g_f, where (T + V − E)g_f = χ_f (Numerov,
  h = 0.01 fm) and c is fixed by ⟨χ_f|u⟩ = 0. This is λ → ∞ with no finite-λ error. The
  resonance is the peak of interior probability (r ≤ 7 fm) per unit outer flux, and Γ is its
  FWHM.
- **Reproduction.** With no projector: E_R = +0.2488 MeV, Γ = 12.5 keV. This equals
  [alpha-gas §5](alpha-gas.md), obtained there by a different code path.
- **Grid.** h = 0.005 vs 0.01 fm: 0⁺ shifts by 0.03, 0.08 and 0.20 keV (none, A, B); the broad
  2⁺ peaks by 1.3 and 2.5 keV.
- **Interior radius** (6 / 7 / 8 fm): 0⁺ E_R moves < 0.4 keV without a projector and under A.
  Under B it is 0.605 / 0.602 / 0.598 MeV, Γ 0.66 / 0.57 / 0.51 MeV. The pre-fix `tosh` run
  (r_in = 10 fm) gave 0.497 MeV, Γ 0.26 MeV for B and 0.375 MeV, Γ 0.076 MeV for A. The B
  "resonance" is broad and above the crest: treat its E_R as 0.5–0.6 MeV and its width as
  indicative only.
- **Bug found and fixed before reporting.** The first run used r_in = min(10, r_out/2). That
  made a spurious peak at E = VC/20 = 0.288 MeV in every L = 2 and L = 4 case. Fixed
  (`R_IN`, documented at the code); the first run's JSON was overwritten.
- **Finite-λ DVR cross-check and root indexing** (λ = 1e5 MeV, sine DVR h = 0.05 fm, boxes
  30/45/60 fm). Without a projector, the one localized root sits at 0.253 / 0.243 / 0.252 MeV
  (interior probability r < 8 fm: 0.62 / 0.48 / 0.56). With either projector, no root below
  3 MeV has interior probability above 0.40 in any box (A ≤ 0.39, B ≤ 0.29), and the roots
  track the box. The
  projected 0⁺ is a continuum feature, not a box-stable state. The highest are A at 0.366
  (30 fm, 0.38) and 0.415 (60 fm, 0.32), and B at 0.751 (30 fm, 0.29). This agrees with the
  exact OCM scan.
- **How much of the unprojected ⁸Be lies in forbidden states.** Normalizing the 0⁺ resonance
  inside r < 8 fm gives |⟨0s|ψ⟩|² = 0.013 and |⟨1s|ψ⟩|² = 0.041; the 2⁺ (at its peak) has
  |⟨0d|ψ⟩|² = 0.008. These are small fractions. The compact B_αα = 1.01 fm functions barely
  overlap the 3.9 fm pocket, and the shifts still reach +0.13 and +0.35 MeV.
- **Run.** Host `cake` (M4 mini, macOS; Python 3.14.10, NumPy 2.5.4, SciPy 1.18.1, flake
  Python via `ilk-python`), 2026-12-07, wall 175 s, peak RSS 204 MB, under a host load of
  ~13. The pre-fix run was on `tosh` (Python 3.12.16, NumPy 2.5.5, 308 s, 164 MB). It
  reproduced the unprojected 0⁺ identically; `tosh` then went offline.

## 4. What this means for the next gates

- **Gate 2 / alpha-gas-3b.** The 3α control should keep "no projector". That is what the
  calibrated +0.372 MeV Hoyle result used, and what M04 does. The text-rule projector is a
  separately named variant. Applying it would also have to be re-checked on ¹²C. Binyamin's
  #106 ΔK_Pauli floor is the multi-cluster analogue of the same oscillator-count rule
  (G_min = 4(N_α − 1) for N_α ≤ 4). That is why it is zero for N_α ≤ 4.
- **Pair-only energies under the text rule are not a viable ⁸Be.** +0.60 MeV with
  Γ ≈ 0.6 MeV against +0.092 MeV with Γ = 6 eV measured. If V_BO and Π_B were both meant,
  V_BO would need recalibrating for the projected space. This is development data, not a test.

## 5. Question to Binyamin

Posted on #106, 2026-12-07:
[comment 7477127379](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7477127379).
It asks two things: whether L961 should read 1 − |0s⟩⟨0s| − |1s⟩⟨1s| − Σ_m|0d,m⟩⟨0d,m|, and
whether Π_seam acts on top of V_BO or V_BO's core already stands in for it. Unanswered at
the time of writing. Nothing here waits on the answer.

## Assumptions

| Id | Going with | Alternative | Impact |
|---|---|---|---|
| A-PJ-1 | B_αα = b_core/√2 = 1.0112 fm, oscillator length in e^{−r²/(2B²)}. Equals NG L958 with b_α,0 = b_core (L934), and the Brink relative width | B_αα interpreted as a Gaussian 1/e radius | Changes the forbidden functions' size, so the shifts in §1 |
| A-PJ-2 | `d2bda8d` V_BO "text" curve (A-AG-2) | `ng15`; a `01ada1f` V_BO | Absolute energies; the ordering none < A < B is expected to persist |
| A-PJ-3 | OCM (λ → ∞) as the meaning of "pairs … with Saito's projector" | Π V Π with a finite shift; RGM norm-kernel weighting μ_N | RGM would also rescale N ≥ 4 components (μ_4 = 3/4) |
