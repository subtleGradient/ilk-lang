# alpha-gas-3b: many-α terms on the pairwise α-gas machine

Preregistration: [alpha-gas-3b-prereg.md](alpha-gas-3b-prereg.md), commit **cc3c185**, made
before any n ≥ 4 run with a new term. This is a **regression test**: the candidates and the
pairwise results had already been seen. Code: [`alpha_gas_3b.py`](../machines/alpha_gas_3b.py)
(sha256 `583aee97…`, unchanged since the prereg) on top of the unchanged
[`alpha_gas.py`](../machines/alpha_gas.py) (`ecba3459…`), and
[`alpha_gas_3b_collect.py`](../machines/alpha_gas_3b_collect.py) (post-prereg qualifiers added,
D3b-2). Raw: [`alpha-gas-3b-work/`](alpha-gas-3b-work/) ([collect.out](alpha-gas-3b-work/collect.out),
[collected.json](alpha-gas-3b-work/collected.json), [diag.json](alpha-gas-3b-work/diag.json)).

## Bottom line

1. **The three-α-force test fails.** It is preregistered variant e, ours: a Gaussian 3α force
   with W3 fixed on the ¹²C ground energy (−7.2747 MeV), a3 = 3.0 fm primary.
   - Binding ¹²C needs **attraction** (W3 = −103.4 MeV), and with no Pauli core that attraction
     collapses n ≥ 5. The lowest 0⁺ is **−596 MeV for ²⁰Ne and −1376 MeV for ²⁴Mg** relative to
     the nα threshold. The candidates are +4.43 and +4.82.
   - The other ranges fail the same way: a3 = 2.0 gives −889 and −2073; a3 = 4.5 gives −345
     and −807 (K ≤ 12).
   - At a3 = 3.0 it also removes the Hoyle analogue: no localized second 3α 0⁺ remains.
   - Per FINAL.md, pairwise-plus-3α α-gas extrapolation stays retired.
2. **Binyamin's published repairs (#106) fix the sign but leave no state.**
   - Tested: the Pauli floor ΔK = 4·max(0, n − 4) (b), spectator dressing with the connected
     immersion shift (c), and both (d).
   - Each moves the n = 5, 6 spectrum above threshold, which is the right direction. None
     leaves a quasi-bound 0⁺ below 6 MeV.
   - In the hypercentral potential, the 20Ne/24Mg "gas state" dissolves into the nα continuum.
     Every box-stable level has interior probability ≤ 0.42 (post-hoc [diag.json](alpha-gas-3b-work/diag.json)).
3. **The frozen collector mechanically scores c, and b and d, as "PASS"** for both nuclei under
   rule D1. The selected objects are not states:
   - They are CAP pseudo-states at rms ρ ≈ 31–38 fm.
   - The "barrier top" is the box edge.
   - Box eigenvalues near them move 0.06–0.20 MeV between 40/50/60 fm boxes; the tolerance
     is 0.010.

   We report that mechanical pass and do not count it. Under the prereg-rule selection
   (largest rms), every variant fails.
4. **Side results** (regression only):
   - Variant c moves the ¹²C Hoyle analogue from +0.372 to **+0.494 MeV** (measured +0.379),
     so the published dressing de-calibrates ¹²C by +0.12 MeV.
   - c gives ¹⁶O a narrow, box-stable 0⁺ at **+0.851 MeV** (Γ 4.8 keV, α-centre rms 4.4 fm).
     The pairwise value was +0.252 and the disputed 0⁺₆ candidate is +0.660.
   - Taking the immersion shift literally (c_lit), with its pair part kept, double counts V_BO.
     It binds ¹²C at −0.309 MeV and ²⁰Ne at −1.22 MeV (K ≤ 12).

## 1. Checks done before the prereg (repeated from the prereg)

- Binyamin's σ_α(d) reproduces to all quoted digits from the M05 bank.
- His quoted χ₁, χ₂ quadratic misfits his own verification points (which are M05's exact
  EOS values) by up to 0.19 MeV.
- The connected terms are invariant under permutation, rotation and translation (≤ 9e-10).
- They vanish as any one α recedes and reduce exactly from n = 4 to n = 3.
- The literal immersion shift keeps a −0.185 MeV pair piece, which is a double count.
- Monte Carlo noise is ≤ 0.07 MeV in W(ρ). The seed-7 vs seed-8 eigenvalue for c at n = 5,
  K ≤ 12, is 0.767 vs 0.766 MeV.

## 2. Results (MeV relative to the nα threshold; K ≤ 20 unless marked)

Rule D1 (lowest quasi-bound 0⁺, the card rule). "state?" says whether a localized, box-stable
state exists there. For e, the true lowest real eigenvalue is shown, because CAP keeps only
Re E > −60 MeV (D3b-1).

| Variant | ¹²C (n=3) | ¹⁶O (n=4) | ²⁰Ne (n=5) | ²⁴Mg (n=6) | FINAL rule |
|---|---|---|---|---|---|
| measured / candidate | +0.379 | +0.660 (disputed) | **+4.43** (tentative) | **+4.82** (tentative) | |
| a pairwise (published) | +0.372 (reproduced here) | +0.252 | −0.020 (K ≤ 12 here: +0.042 = published) | −0.397 | baseline |
| b + Pauli floor | = a | = a | +1.114, **no state** | +1.861, **no state** | mechanical PASS, not counted |
| c + spectator (connected) | +0.494 | **+0.851**, Γ 4.8 keV, state | +0.727, **no state** | +1.184, **no state** | mechanical PASS, not counted |
| c_x (M05 exact EOS) | +0.500 | not run | +0.734 (K ≤ 12), no state | not run | — |
| c_lit (pair part kept) | **−0.309** (bound) | not run | **−1.218** (K ≤ 12) | not run | fail |
| d = b + c | = c | = c | +1.117, **no state** | +1.867, **no state** | mechanical PASS, not counted |
| **e, a3 = 3.0 (verdict)** | −7.275 (fit); Hoyle analogue **gone** | not finished | **−596.1** | **−1376.4** | **FAIL** |
| e, a3 = 2.0 | −7.275; 2nd 0⁺ +0.376 (K ≤ 12) | — | −888.9 | −2073.4 | fail |
| e, a3 = 4.5 | −7.275; 2nd 0⁺ **−1.126** bound (K ≤ 12) | — | −345.3 | −807.1 (K ≤ 12) | fail |

**Convergence.** σ_K = |E(K ≤ 20) − E(K ≤ 12)|:

- b, c, d: ≤ 0.09 MeV everywhere, under the 0.10 flag.
- e, a3 = 3.0: 0.001 at n = 5 and 1.42 at n = 6 for the CAP-window state. The collapsed
  real lowest eigenvalue is identical at K ≤ 12 and K ≤ 20.

**Grid checks** (h = 0.10 vs 0.15 fm, K ≤ 12, n = 3):

- c: 0.506 vs 0.506.
- e, a3 = 3.0: −7.274 vs −7.275.
- The n = 7 grid checks were not run (D3b-3).

**Prereg-rule selection** (largest inner rms; scored against the pairwise prereg values
+2.549/+2.594):

| Variant | ²⁰Ne | ²⁴Mg | Result |
|---|---|---|---|
| c | +2.061 | +1.741 | converged, farther from both candidates |
| b, d | +2.440 | — | unconverged (σ_K 0.36) |
| e, a3 = 3.0 | +2.502 | +2.027 | ²⁰Ne unconverged |

All fail.

## 3. Why

- **e.** In the pairwise model ¹²C has no bound state. Fixing a one-parameter 3α force on
  the ¹²C ground energy therefore requires strong attraction at small ρ. For n = 5 and 6
  there are 10 and 20 triples. Averaged over the hypersphere, the force reaches −1.0 GeV at
  ρ → 0 (n = 5), and nothing stops the collapse: V_BO's core is soft (+10 MeV) and there is
  no Pauli term. The hypercentral average overweights compact configurations. A K-coupled
  treatment would change the depth, but not the sign of the failure.
- **b, c, d.** These add repulsion that grows with n: the Pauli centrifugal floor, and the
  spectator term. The spectator term's W(ρ) is 0.9 MeV at ρ = 10 fm for n = 5 and 7.9 MeV for
  n = 7. The K = 0 potential then has at most a shallow pocket: for c at n = 5, U ≈ 2.6 MeV at
  ρ ≈ 9–10 fm under a 3.4 MeV crest at ρ ≈ 19 fm. That pocket is too shallow to hold the
  zero-point motion. b and d have no pocket.
  - The candidates' energies (+4.43/+4.82) sit at or above these crests (3.4–4.4 MeV).
  - In this implementation the published theory therefore predicts **no** narrow 5α/6α 0⁺
    condensate near threshold, rather than one at the candidate energies.
  - This depends on the hypercentral approximation (A-3B-1).

## 4. Deviations from the prereg

- **D3b-1 (CAP window).** `alpha_gas.cap_resonances` keeps only Re E > −60 MeV, so for e at
  n ≥ 5 the frozen D1 selection returns states at −47 to −58 MeV. The true lowest real
  eigenvalues (`lowest_real_box40`; they move ≤ 0.010 MeV between 40/50/60 fm boxes) are hundreds
  of MeV lower. We
  report both. The verdict does not depend on which.
- **D3b-2 (post-hoc qualifiers).** After seeing n = 5, 6, we added `barrier_found` and
  box-stability fields and a "qualified" score to the collector, and ran
  [`diag.py`](alpha-gas-3b-work/diag.py) (U₀₀ profiles, box-stable levels to 6 MeV, K ≤ 12;
  tosh, 568 s). The mechanical score is printed unchanged beside them. `alpha_gas.barrier()`
  takes the global minimum beyond 2 fm, so it reports the box edge whenever the far potential
  lies below an inner pocket. That is why `barrier_found` is False for c at n = 4, even though
  a box-stable state exists there.
- **D3b-3 (not run, or stopped to free shared hosts once the verdict was fixed).**
  - Not run: all n = 7 runs; a, c_lit, c_x at n = 4 and 6; e at n = 4 (a3 = 2.0, 4.5); the
    h = 0.10 runs at n = 7; the seed-8 run at n = 7.
  - Stopped after K ≤ 12: c_x, c_lit and a at n = 5; e4.5 at n = 6; the seed-8 run of c at
    n = 5; e2.0 and e4.5 at n = 3. The table marks these K ≤ 12 values.
  - Stopped with no output: e3.0 at n = 4.
- Smoke-run outputs were deleted, as the prereg said. No form, W3, a3 or pass rule changed.

## 5. Runs

| Host | Hardware and software | Runs | Wall per run | Peak RSS |
|---|---|---|---|---|
| `tosh` | i7-7700K; Python 3.12.16, NumPy 2.5.5 | n = 3, 4 | 650–3410 s | 0.43–0.90 GB |
| `cake` | M4 mini; Python 3.14.10, NumPy 2.5.4 (flake Python) | n = 5, 6, plus checks (18 s) and fit (212 s) | 410–3090 s | 1.0–2.2 GB |

- Each run used 2 BLAS threads, four concurrent per host, in private snapshot directories
  (`~/a3b-work`).
- The batch ran 2026-12-07 09:18–11:13 UTC, on hosts shared with other lanes (tosh load
  12–20).
- K ≤ 20 complex CAP diagonalization dominates the cost, as in alpha-gas.

## 6. Assumptions

| Id | Going with | Alternative | Impact |
|---|---|---|---|
| A-3B-1 | Many-body terms in the hypercentral (K = 0 average) approximation, added to every PHEM channel. Exact for e at n = 3 | K-coupled hyperspherical matrix elements; correlated Gaussians | **Largest.** It overweights compact configurations: deepens e's collapse and strengthens c's repulsion |
| A-3B-2 | \|V_nuc,att\| = max(0, −(V_BO − V_C)), with V_C = 4αħc·erf(r/2B_αα)/r | Folding-model attractive part | Changes the size of S |
| A-3B-3 | Connected immersion shift: pair part subtracted (c). Literal form kept as c_lit | Literal only | c_lit binds ¹²C (−0.31) and ²⁰Ne (−1.22): a double count |
| A-3B-4 | Pairwise V_BO from `d2bda8d` (text curve); no α–α projector | The `01ada1f` V_BO; the text-rule projector ([alpha-projector.md](alpha-projector.md)) | Not tested here |
| A-3B-5 | Our 3α force is a Gaussian in Σr²; range fixed a priori | Other shapes | All three ranges fail the same way |

## 7. What is left open

- A K-coupled (non-hypercentral) evaluation of c and e.
- The 3α system with the gate-1 text-rule projector: gates note (b), "each reading of the
  projector with the same interaction".
- V_BO recomputed at `01ada1f`.
- n = 7, and the stopped c_x/c_lit runs.
- Binyamin's alternative route: M05's 4N_α-fermion SU(4) kernel evaluated at dilute scales
  (THSR-like). It is the cleanest test of his claim and needs no boson reduction.
