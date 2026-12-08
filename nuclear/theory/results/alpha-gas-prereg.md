# Preregistration: machine #2 `alpha-gas-0plus`

Frozen 2026-12-06 (America/New_York), **before** any n ≥ 4 calculation was run and before any
measured or conventional value for ¹⁶O, ²⁰Ne, ²⁴Mg or ²⁸Si 0⁺ levels was looked up. Code (this commit holds only this file, so the code is pinned by hash):
[`alpha_gas.py`](../machines/alpha_gas.py) sha256 `ecba3459ba9720f3c5ee8e9b060b2d31935782433d4261ed96c57b7356374c61`,
[`alpha_gas_vbo.py`](../machines/alpha_gas_vbo.py) sha256 `4c671b857957040de675dee1cf2513d0074e5e220696822b38e1e292f756c8d8`,
V_BO table `alpha-gas-work/vbo_dense.json` sha256 `ea59241a5a17d152bf24ff0c725dc92224fc7eabc7c26b40bda5e365a5f2f731`
(an earlier draft of the solver, with a doubled DVR kinetic term found and fixed during
calibration, was swept into commit 3ca3dc8 by another session). Spec: [machines.md, machine #2](../machines.md).
Upstream pin `d2bda8d`; Module 04 file sha256 `7ab92882d445889ce1db83bb1d7c76150ce3b5f1567a0c0ede73b90f80543709`.

## 1. Inputs (no measured number enters any computed energy)

| Input | Value | Source |
|---|---|---|
| α block energy E_α | −28.24325 MeV (recomputed with M04's kernel) | M04 L3138–3141 |
| α mass M_α | 2M_p + 2M_n + E_α = 3727.43 MeV | M04 L3183 |
| 2α curve e(R) = E_2α,J=0(R) − 2E_α | 591 points, R = 0.5–30 fm, ΔR = 0.05 fm (+ the 15 upstream mesh points) | M04 L3155–3171 kernel, run by our driver on tosh, 309 s |
| V_BO(R) used ("text" convention, A-AG-2) | V = e(R) − c, c = e(12.42) − 4αħc/12.42 = 5.0964 MeV, for R ≤ 12.42 fm; bare Coulomb 4αħc/R beyond | reproduces all four NG L1204 points: 9.140 @ 1.50 (stated 9.14), −2.409 @ 4.20 (−2.405), −0.061 @ 6.0 (0), +0.482 @ 10.5 (+0.486) |
| nα thresholds S_nα (only for converting E_thr to E_x) | ¹²C 7.2747, ¹⁶O 14.4367, ²⁰Ne 19.1665, ²⁴Mg 28.4831, ²⁸Si 38.4672 MeV | AME2020 via [ground-states.csv](../../atlas/ground-states.csv) |

V_BO checks done before freezing: the kernel's J = 0 β-quadrature (16+16 vs 32+32 nodes)
agrees to < 2 keV for R ≤ 12.42 fm. Beyond ~13 fm the kernel is neither quadrature-converged
nor 1/R (its Coulomb is a sum-of-Gaussians fit), which is why the tail is bare Coulomb.

## 2. Method (frozen)

- **Model:** n point α bosons of mass M_α, pairwise V_BO only (A27), no 3α term, no α
  distortion; Pauli effects only through V_BO's local core.
- **Hyperspherical PHEM:** mass-weighted ρ² = Σ|r_i − R_cm|², D = 3(n−1). Faddeev-type
  wavefunction Σ_pairs F(ρ, φ_ij), F expanded in l = 0 potential harmonics
  P_k^{((D−5)/2, 1/2)}(cos 2φ), K = 2k. Coupled equations
  [−ħ²/2M_α (d²/dρ² − L_K(L_K+1)/ρ²) − E] w_k + Σ_k′ f_k V_kk′(ρ) f_k′ w_k′ = 0,
  L_K = K + (D−3)/2, f_k² = 1 + [2(n−2)P_k(−½) + ½(n−2)(n−3)P_k(−1)]/P_k(1).
  f_k² verified by Monte Carlo on the hypersphere for n = 3, 4, 5, 7 (K ≤ 10), agreement
  ≤ 0.01. Channels with f_k² = 0 (K = 2 for every n) drop out. φ quadrature: 400-point
  Gauss–Legendre.
- **Radial:** sine DVR, h = 0.15 fm, Dirichlet at both ends.
- **Resonances:** complex absorbing potential −iη(ρ − ρ_c)² for ρ > ρ_c = ρ_barrier + 3 fm,
  box L = ρ_c + 25 fm, 18 η values log-spaced 10⁻⁴–0.3 MeV fm⁻²; energy at the η of minimum
  |η dE/dη|. Real-box stabilization (L = 40, 50, 60 fm, tolerance 10 keV, inner probability
  > 0.5) is reported as a cross-check. ρ_barrier = outermost maximum of the K = 0 hypercentral
  potential.
- **K truncation:** K_max ∈ {0, 6, 12, 20} for every n. **Primary value: K_max = 20.**
  Convergence uncertainty σ_K = |E(K≤20) − E(K≤12)|. Flag "unconverged" if σ_K > 0.10 MeV.
- **Gas-state selection rule (A-AG-5):** among eigenstates (bound, or CAP resonances) with
  energy below the K = 0 barrier top and inner probability > 0.5, take the one with the
  largest inner rms ρ. If none: report "no quasi-bound gas state" (a prediction in itself).
  All other quasi-bound 0⁺ states are listed.
- **Outputs per n:** E_thr = E − nE_α (primary), width Γ (or upper bound at CAP resolution),
  rms ρ, α-centre rms radius r_c = √(⟨ρ²⟩/n), size √(r_c² + 1.690²) (A30 analogue).
  E_x = E_thr + S_nα (measured threshold reference, A-AG-7). If the model has a lower bound
  0⁺ state, also the internal E_x.
- **Secondary (reported, not scored):** "ng15" convention (Module 04 as coded for the Hoyle
  solve: 15-point mesh shifted to zero at 12.42 fm, no tail); "text" with anchor R_m = 10.5 fm
  (sensitivity σ_conv = |E(R_m=10.5) − E(R_m=12.42)| at K ≤ 12); h = 0.10 fm spot check.

## 3. Calibration (seen before freezing) vs held-out

Nothing is tuned: there is no free parameter. The "text" convention was chosen because it
reproduces NG's own stated V_BO points, not because of the agreement below. Values seen:

| Case | Measured (used) | Model seen before prereg | Status |
|---|---|---|---|
| ⁸Be 0⁺ g.s. | E_R = +91.84 keV, Γ = 5.57 eV | text: E_R = +249 keV, Γ = 12.5 keV (Numerov, s-wave); ng15: bound by 177 keV | calibration |
| ¹²C Hoyle 0⁺₂ | E_thr = 7.6542 − 7.2747 = +0.3795 MeV | text PHEM: +0.913 (K0), +0.442 (K≤6), +0.380 (K≤12), Γ below CAP resolution, rms ρ ≈ 6.7 fm; no bound 3α state | calibration |
| ¹²C, NG recipe replica | NG prints 7.466 | our replica of M04 L3174–3203: E(0⁺₂) = −84.8219 MeV, 7.4661 MeV | reproduction |

Held out: n = 4–7 (¹⁶O, ²⁰Ne, ²⁴Mg, ²⁸Si). No n ≥ 4 number has been computed.

## 4. Error model and scoring (frozen)

σ_pred(n) = √(Δ₁₂C² + σ_K(n)² + σ_conv(n)²), with Δ₁₂C = E_thr,model(¹²C, K≤20) − 0.3795 MeV.

For each held-out nucleus, compare E_thr,pred with the measured candidate(s):
**hit** if |Δ| ≤ max(σ_pred, 0.30 MeV); **consistent** if ≤ 2·max(σ_pred, 0.30 MeV);
otherwise **miss**. A missing predicted state where the literature names a candidate is a
**miss (absent)**.

Measured comparators, to be looked up only after this commit: the primary candidate is the
0⁺ level that the most recent review I can verify names as the nα condensate / Hoyle
analogue. For ¹⁶O this is preset to the 0⁺₆ level near 15.1 MeV named in the task. For ²⁰Ne,
²⁴Mg and ²⁸Si it follows the review; if a review names more than one, all are listed, the
first-named is primary. Every 0⁺ level within ±3 MeV of the nα threshold in ENSDF adopted
levels is also listed with its assignment status (firm / tentative / disputed). Conventional
comparators (THSR, lattice EFT, AMD/FMD, OCM) are cited only where I verify the number.

## 5. Deviations

Any change to code or rules after this commit is logged in [alpha-gas.md](alpha-gas.md) with
reason, and both the preregistered and the changed numbers are shown.
