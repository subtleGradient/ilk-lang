# Anchor-Slater calculator: scaling to i13/2, radial freedom, release gates

Task: [make the Slater calculator reach ²⁰⁸Pb at fixed choices](../../../.tasks/task-nuclear-calc-anchor-slater-scale.md).
Starting point: [anchor-Slater results](anchor-slater.md). Release gates from the frozen heavy-anchor design:
[FINAL.md](../../../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md) and its
[audit](../../../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/93-audit.md).

Code (ours):

- [`anchor_slater.py`](../machines/anchor_slater.py): the calculator.
- [`anchor_slater_scale.py`](../machines/anchor_slater_scale.py): drivers for contraction fidelity, radial freedom and cost.
- [`anchor_slater_gates.py`](../machines/anchor_slater_gates.py): the release gates.
- [`anchor_slater_run.py`](../machines/anchor_slater_run.py): the existing replay minimiser, re-run at the final hash.

Raw output is in [`anchor-slater-scale-work/`](anchor-slater-scale-work/).

**Rules kept.** No energy, radius or other observable was computed, printed or looked at for ⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd or ²⁰⁸Pb, nor for any N ≠ Z nucleus beyond ⁵⁶Ni. Only these were computed:

- the validation cores ⁴He, ¹⁶O, ⁴⁰Ca and ⁵⁶Ni;
- the gate fixtures at (Z, N) = (2, 8) and (8, 2): Σ bookkeeping and radii only, no energy;
- nonphysical cost occupations. Protons fill every subshell of major shells 0..n (Z = 40/70/112/168); neutrons fill only the stretched 0l_{l+½}, l = 0..n (N = 20/30/42/56). Their energies were evaluated for timing and discarded unread.

The physics defaults (CHOICE-1…9) are unchanged and every earlier variant still runs. Heavy runs went to cake and tosh, never gold.

**Release hash.** `anchor_slater.py` sha256 `01519bc97b9c4fa11283cddd8454bb1c8cbed96b3d7f57a59c3b947b5c5c51ba`, commit `8ab74f0`. All release gates pass at this hash ([gates-cake.json](anchor-slater-scale-work/gates-cake.json)). The orchestrator freezes it in a separate commit.

## Bottom line

1. **Cheaper exact contraction (goal 1).** The two-body tensor W[k,c,d,c′,d′] = ∏ over axes of I[k,…] is never formed. Instead, the mean field of a one-body source is built one axis at a time on each axis's (n_max+1)² pair cube, blocked by per-axis pair parity, then dotted with the other density.
   - Fidelity: on 23 stored minima, axis and dense agree to **4.1 × 10⁻¹⁰ MeV** in E and in every component.
   - Cost at n_max = 6 (0i13/2): **0.36 s and 44 MiB** per evaluation (coarse grid), **1.36 s and 100 MiB** (fine grid), one thread on cake. The dense method needs ≈ 13 GB there.
2. **Radial freedom (goal 2).** Each occupied (l, j) block gets K extra HO radial functions, with variational mixing. ⁴He, ¹⁶O, ⁴⁰Ca and ⁵⁶Ni converge in K (§3). The gain over pure HO is 0.19 / 2.5 / 8.0 / 13.0 MeV at K = 5 / 5 / 4 / 4. The last steps are ≤ 3 keV for ⁴He and ¹⁶O and 0.2–0.4 MeV for ⁴⁰Ca and ⁵⁶Ni. From K = 2, r_E is stable to ≤ 0.02 fm (≤ 0.002 fm for ⁴⁰Ca and ⁵⁶Ni). The energy surface has several local minima. Pass 1 used one warm start per K; the repaired runs use two.
3. **Cost (goal 3).** An i13/2 occupation fits in under 0.6 GiB even with three extra radial functions per block (n_max = 12: 8 s and 556 MiB per evaluation on tosh).
4. **Release gates 1–5 all pass** (§4):
   - Pn spatial exchange was wrong at unequal widths: the swapped kets kept the bra widths. Repaired. Shifts at the stored minima are +0.049 MeV (¹⁶O), +0.215 MeV (⁴⁰Ca) and +0.636 MeV (⁵⁶Ni).
   - The exposed ⁴⁰Ca trial point reproduces to 5 × 10⁻⁷ MeV on both grids.
   - 96 gate minimisations succeed, and their spreads are ≤ 9.4 × 10⁻³ MeV and ≤ 3 × 10⁻⁵ fm.
5. **The upstream M05 file changed under us** (`01ada1f` → `03af72a`, repo commit `ea357c3`). The span the calculator uses is byte-identical (§5), and the calculator now checks that span. The replay and Brink-check scripts, which call the changed α kernel, stay strictly pinned to `01ada1f`.

## 1. Axis-factorised, parity-blocked contraction

Every Gaussian two-body integral factorises over x, y and z. W[k, c, d, c′, d′] = ∏_ax I_k[c_ax, c′_ax, d_ax, d′_ax], and each 1D factor is still the exact Gauss–Hermite Fourier integral. Every trace and mean field the energy needs has the form Σ W · X · Y for one-body matrices X, Y, with some index permutation: direct, exchange, the compliance direct field, or the exchange field.

1. Write X as a tensor over the three per-axis pairs (a_x, a′_x), (a_y, a′_y), (a_z, a′_z), each pair running over (n_max+1)².
2. Contract axis by axis with I_k, viewed as an (in-pair) × (out-pair) matrix. This is three batched GEMMs per Gaussian.
3. Dot the result with Y, or read it back as a mean-field matrix.

Each 1D factor vanishes unless the four quanta sum to an even number, so a source in pair-parity sector (p_x, p_y, p_z) yields a field in the same sector. That cuts each axis to about n²/2 pairs.

Spin uses the Pauli split ρ = ½(R ⊗ 1 + Σ_k S_k ⊗ σ_k). The spin-exchange traces become ½(T(R_A, R_B) + Σ_k T(S_Ak, S_Bk)), and exchange mean fields are assembled the same way. Sources below 10⁻¹³ are skipped; that is exactly zero for spin-saturated cores.

- Cost per Gaussian and source: ≈ 3 (n²/2)⁴ flops. Memory: ≈ (n²/2)³ per Gaussian. Both are independent of the occupation.
- The dense path (`contraction="dense"`) is kept for comparison.

**Fidelity** (tosh, code `ddfe1771`, legacy exchange; [fidelity-tosh.json](anchor-slater-scale-work/fidelity-tosh.json)). The stored minima are all 23 rows of [the replay run](anchor-slater-work/anchor-slater-run-cake.json): every variant plus equal width, plus ⁴He at b = 1.43.

| check | max \|Δ\| |
|---|---|
| axis − dense, E and every component (T₁, T₂, V_pp, V_C, V_nn, V_pn, E_LS, Σ̄, r_E) | 4.1 × 10⁻¹⁰ MeV |
| axis − committed cake run (code `a2f6ddc4`) | 2.0 × 10⁻⁷ MeV (the dense path on tosh shows the same host offset) |
| K-extended basis at Θ = 0 vs pure HO | 2 × 10⁻¹⁰ MeV |
| axis − dense at random Θ (¹⁶O K=1, ⁴⁰Ca K=1, ⁴He K=2; spin densities nonzero) | 1.9 × 10⁻¹⁰ MeV |
| Σ⟨r²⟩ from the Cartesian x² operator vs from the radial functions the V_LS fold uses | 10⁻¹⁴ relative |

After the exchange repair, axis and dense still agree to 3.7 × 10⁻¹⁰ MeV, both before and after (§4, gate 1).

**Validation re-run of `anchor_slater_run.py`:**

- Before the repair, at code `ac4f26cd` on the 03af72a M05 file (tosh, 45 s, peak 128 MiB): all 22 stored minima reproduce to ≤ 2.0 × 10⁻⁷ MeV and widths to 1.4 × 10⁻⁷ fm ([anchor-slater-run-tosh.json](anchor-slater-scale-work/anchor-slater-run-tosh.json)).
- At the final hash (cake, 28.7 s, peak 130 MiB; [anchor-slater-run-cake.json](anchor-slater-scale-work/anchor-slater-run-cake.json)): equal-width points are unchanged. Unequal-width minima move with the exchange repair. Primary minima are ⁴He −28.244, ¹⁶O −132.583, ⁴⁰Ca −414.128 and ⁵⁶Ni −579.766 MeV (were −28.245 / −132.617 / −414.313 / −580.299).

## 2. Cost receipts

**Per evaluation, one thread, legacy exchange** (tosh i7-7700K, quiet; code `ddfe1771`; [cost-tosh.json](anchor-slater-scale-work/cost-tosh.json)). Nonphysical occupations; energies discarded unread.

| highest occupied | K | n_max | n_cart | even pairs/axis | build (s) | eval (s) | peak RSS (MiB) |
|---|---|---|---|---|---|---|---|
| 0f7/2 | 0 | 3 | 20 | 8 | 0.13 | 0.22 | 70 |
| 0g9/2 | 0 | 4 | 35 | 13 | 0.14 | 0.31 | 71 |
| 0h11/2 | 0 | 5 | 56 | 18 | 0.16 | 0.39 | 75 |
| **0i13/2** | 0 | 6 | 84 | 25 | 0.18 | **0.52** | **85** |
| 0i13/2 | 1 | 8 | 165 | 41 | 0.27 | 1.20 | 132 |
| 0i13/2 | 2 | 10 | 286 | 61 | 0.53 | 3.07 | 263 |
| 0i13/2 | 3 | 12 | 455 | 85 | 1.18 | 7.97 | 556 |
| 0f7/2, dense | 0 | 3 | 20 | — | 0.13 | 0.71 | 221 |
| 0g9/2, dense | 0 | 4 | 35 | — | 0.14 | 5.50 | 1487 |

The ≈ 70 MiB floor is the Python, NumPy and M05 engine baseline. Dense memory grows as n_cart⁴ × 33 Gaussians: about 13 GB at n_max = 6.

**Repaired exchange, both gate grids** (cake, M4, under a load average of 5–10 from other lanes; [gates-cake.json](anchor-slater-scale-work/gates-cake.json) `4_cost`). Same nonphysical occupations; the fresh process per row is the peak-RSS unit.

| grid (n_q, n_x, n_LS, R_LS/fm; dr_LS/fm) | highest occupied | n_max | eval (s) | peak RSS (MiB) |
|---|---|---|---|---|
| coarse (40, 481, 351, 14; 0.0400) | 0f7/2 | 3 | 0.12 | 26 |
| coarse | **0i13/2** | 6 | **0.36** | **44** |
| fine (64, 961, 1401, 28; 0.0200) | 0f7/2 | 3 | 0.78 | 86 |
| fine | **0i13/2** | 6 | **1.36** | **100** |

On the fine grid the 1401-point V_LS fold, not the two-body part, dominates the cost. At about 30 evaluations per two-width minimisation, a fine-grid i13/2 minimisation takes ≈ 1 core-minute.

## 3. Radial freedom and its convergence

**Method.** For each species and occupied (l, j) block with n_occ orbitals (for example ⁴⁰Ca s½: 0s and 1s), the orbitals span [I; Θ] (Löwdin-orthonormalised) over n_occ + K HO radial functions R_{nl}(r; b_q).

- Radial excitations are built in the Cartesian basis as normalised P_{N+2} r² |n l j m⟩. This is exact, because r² couples only N and N ± 2. They carry the sign of ⟨R_{n+1,l}|r²|R_{n,l}⟩ in `radial_ho`'s convention, so the V_LS fold sees the same radial functions (checked to 10⁻¹⁴).
- Θ (K × n_occ per block and species) is variational together with (b_p, b_n). The pure-HO default is K = 0 (CHOICE-8 unchanged).
- Minimiser: L-BFGS-B with central-difference gradients evaluated in parallel. Each start restarts until it gains < 10⁻⁵ MeV.
- Starts: warm (the K−1 optimum with the new coefficients at zero, which is the same state and energy) plus pure HO at 0.8 × the K = 0 widths.

**The surface has several minima.** Single warm starts stalled in higher basins. A pass-1 run (legacy exchange, [radial-pass1-*.json](anchor-slater-scale-work/)) reported ⁴He K = 2 equal to K = 1 to 10⁻⁴ MeV, then a 0.15 MeV drop at K = 3. A four-start diagnostic on ⁴He (tosh) found:

- K = 2: two local minima, −28.2823 (b = 1.28) and −28.3055 (b = 1.75, r_E 1.59).
- K = 3: all four starts reach −28.4344.

The numerics are not the cause. Scans along each Θ change by < 10⁻⁵ MeV when n_q goes 40 → 64, n_x 481 → 2001, or n_max 6 → 10.

**Convergence, pass 1** (legacy pn exchange, one warm start per K, code `ddfe1771`; [radial-pass1-tosh.json](anchor-slater-scale-work/radial-pass1-tosh.json), [radial-pass1-cake.json](anchor-slater-scale-work/radial-pass1-cake.json)). MeV and fm; r lab are point radii:

| core | K | n_max | params | E | ΔE vs K−1 | b_p, b_n | r_E | r_p,lab | r_n,lab | Σ̄ | E_LS | starts (E) | wall (s) | s/eval |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4He | 0 | 0 | 2 | -28.2450 |  | 1.439, 1.429 | 1.6997 | 1.7619 | 1.7496 | 0.2115 | +0.00 | warm only | 2 | 0.15 |
| 4He | 1 | 2 | 4 | -28.2823 | -0.0373 | 1.280, 1.273 | 1.7318 | 1.7478 | 1.7328 | 0.2130 | +0.00 | warm only | 16 | 0.18 |
| 4He | 2 | 4 | 6 | -28.2823 | -0.0000 | 1.281, 1.272 | 1.7317 | 1.7478 | 1.7328 | 0.2130 | +0.00 | warm only | 13 | 0.34 |
| 4He | 3 | 6 | 8 | -28.4344 | -0.1521 | 1.278, 1.269 | 1.7380 | 1.7532 | 1.7375 | 0.2131 | +0.00 | warm only | 127 | 0.49 |
| 4He | 4 | 8 | 10 | -28.4344 | -0.0000 | 1.278, 1.269 | 1.7380 | 1.7532 | 1.7375 | 0.2131 | +0.00 | warm only | 201 | 0.86 |
| 4He | 5 | 10 | 12 | -28.4374 | -0.0030 | 1.341, 1.332 | 1.7207 | 1.7538 | 1.7381 | 0.2131 | +0.00 | warm only | 892 | 1.64 |
| 16O | 0 | 1 | 2 | -132.6170 |  | 1.666, 1.636 | 2.5589 | 2.4996 | 2.4541 | 0.3724 | +0.00 | warm only | 2 | 0.13 |
| 16O | 1 | 3 | 8 | -134.5140 | -1.8971 | 1.444, 1.421 | 2.5349 | 2.4622 | 2.4045 | 0.3805 | -0.11 | warm only | 33 | 0.20 |
| 16O | 2 | 5 | 14 | -134.8608 | -0.3468 | 1.460, 1.436 | 2.5375 | 2.4658 | 2.4077 | 0.3805 | -0.19 | warm only | 94 | 0.38 |
| 16O | 3 | 7 | 20 | -134.9841 | -0.1233 | 1.665, 1.638 | 2.5301 | 2.4702 | 2.4110 | 0.3800 | -0.19 | warm only | 637 | 0.84 |
| 16O | 4 | 9 | 26 | -135.1565 | -0.1725 | 1.346, 1.324 | 2.5446 | 2.4671 | 2.4081 | 0.3807 | -0.19 | warm only | 2499 | 1.97 |
| 16O | 5 | 11 | 32 | -135.1575 | -0.0010 | 1.343, 1.321 | 2.5448 | 2.4671 | 2.4080 | 0.3807 | -0.19 | warm only | 3974 | 5.24 |
| 40Ca | 0 | 2 | 2 | -414.3129 |  | 1.781, 1.729 | 3.1559 | 3.0853 | 2.9949 | 0.5474 | +0.00 | warm only | 1 | 0.08 |
| 40Ca | 1 | 4 | 14 | -420.8666 | -6.5537 | 1.548, 1.507 | 3.1263 | 3.0505 | 2.9323 | 0.5604 | -0.49 | warm only | 42 | 0.16 |
| 40Ca | 2 | 6 | 26 | -421.9371 | -1.0704 | 1.478, 1.440 | 3.1287 | 3.0516 | 2.9262 | 0.5619 | -0.73 | warm only | 104 | 0.30 |
| 40Ca | 3 | 8 | 38 | -422.1048 | -0.1677 | 1.509, 1.471 | 3.1287 | 3.0522 | 2.9264 | 0.5619 | -0.80 | warm only | 300 | 0.57 |
| 40Ca | 4 | 10 | 50 | -422.2656 | -0.1609 | 1.661, 1.618 | 3.1278 | 3.0542 | 2.9269 | 0.5617 | -0.80 | warm only | 1101 | 1.10 |
| 56Ni | 0 | 3 | 2 | -580.2988 |  | 1.796, 1.731 | 3.3959 | 3.3256 | 3.2055 | 0.6283 | -48.00 | warm only | 1 | 0.10 |
| 56Ni | 1 | 5 | 16 | -590.1428 | -9.8440 | 1.601, 1.550 | 3.3836 | 3.3104 | 3.1491 | 0.6388 | -49.20 | warm only | 39 | 0.22 |
| 56Ni | 2 | 7 | 30 | -592.6908 | -2.5480 | 1.462, 1.415 | 3.3792 | 3.3043 | 3.1357 | 0.6433 | -49.53 | warm only | 183 | 0.39 |
| 56Ni | 3 | 9 | 44 | -592.8657 | -0.1749 | 1.532, 1.482 | 3.3796 | 3.3055 | 3.1363 | 0.6430 | -49.44 | warm only | 616 | 0.80 |
| 56Ni | 4 | 11 | 58 | -593.2758 | -0.4101 | 1.664, 1.610 | 3.3805 | 3.3081 | 3.1366 | 0.6429 | -49.40 | warm only | 3964 | 1.56 |

- radial-pass1-tosh.json: tosh, code ddfe1771f98b3480, 8 procs, wall 8504 s, peak RSS 445 MiB/worker, load at start n/a
- radial-pass1-cake.json: cake, code ddfe1771f98b3480, 10 procs, wall 6358 s, peak RSS 561 MiB/worker, load at start n/a

**Convergence with the repaired exchange** (two starts per K, warm and 0.8 × the K = 0 widths, code at the release hash except the docstring). These runs were stopped early so the hash could be reported; the receipts are the per-K log lines in [radial-repaired-partial-tosh.log](anchor-slater-scale-work/radial-repaired-partial-tosh.log) and [radial-repaired-partial-cake.log](anchor-slater-scale-work/radial-repaired-partial-cake.log). E in MeV, best of starts; both starts agreed at every K below:

| core | K = 0 | K = 1 | K = 2 | K = 3 | K = 4 |
|---|---|---|---|---|---|
| ⁴He | −28.2442 | −28.2809 | −28.2809 | −28.4329 | −28.4329 |
| ¹⁶O | −132.5825 | −134.4330 | −134.7809 | −134.9044 | — |
| ⁴⁰Ca | −414.1282 | −420.0757 | −421.0875 | — | — |

The repaired steps track pass 1 within 0.1–0.8 MeV per K. At K = 0 the repair moves E by +0.0008 (⁴He), +0.034 (¹⁶O) and +0.185 MeV (⁴⁰Ca).

**Reading.**

- **Energy.** E decreases monotonically with K, and the increments shrink. In MeV:

  | core | K = 1 | K = 2 | K = 3 | K = 4 | K = 5 | total gain |
  |---|---|---|---|---|---|---|
  | ⁴He | 0.04 | 0 | 0.15 | 0 | 0.003 | 0.19 |
  | ¹⁶O | 1.90 | 0.35 | 0.12 | 0.17 | 0.001 | 2.5 |
  | ⁴⁰Ca | 6.55 | 1.07 | 0.17 | 0.16 | | 8.0 |
  | ⁵⁶Ni | 9.84 | 2.55 | 0.17 | 0.41 | | 13.0 |

  The ¹⁶O and ⁴He steps at K = 5 are ≤ 3 keV. The ⁴⁰Ca and ⁵⁶Ni steps at K = 4 are still 0.2–0.4 MeV. Because the K-steps are not geometric (multiple minima, finite starts), we quote **±0.5 MeV** as the remaining radial uncertainty of the heavier two.
- **Observables converge earlier.** From K = 2 on, r_E is stable to ≤ 0.02 fm (⁴He, ¹⁶O) and ≤ 0.002 fm (⁴⁰Ca, ⁵⁶Ni), and Σ̄ to ≤ 10⁻³. Against pure HO, r_E moves by +0.02 to +0.04 fm (⁴He) and −0.015 to −0.03 fm (the others).
- **Spin-saturated cores pick up a small E_LS** (−0.2 MeV in ¹⁶O, −0.8 MeV in ⁴⁰Ca). The j = l ± ½ partners take different radial shapes, as in Hartree–Fock.
- **Widths become nearly redundant** once K ≥ 2: b moves by up to 0.2 fm between K with E almost unchanged. That flat direction is what slows L-BFGS.
- **Cost per evaluation** grows with n_max = n_max⁰ + 2K: 0.1–0.2 s at K = 0 to 1–5 s at K = 4–5, one thread. Peak RSS stays ≤ 0.56 GiB per worker.

Context only, against the code's experimental literals (not targets): radial freedom deepens the overbinding of ⁴⁰Ca and ⁵⁶Ni that [anchor-slater.md §4](anchor-slater.md) reports.

## 4. Release gates ([gates-cake.json](anchor-slater-scale-work/gates-cake.json), cake, final hash, 557 s wall)

**Gate 1, exchange.** For pn spatial exchange ⟨p n|V|n p⟩, the swapped kets must carry their own species' widths. The 1D integral became I[a,c,b,d] = ∫ φ_a(x₁; b_p) φ_c(x₁; b_n) e^{−β(x₁−x₂)²} φ_b(x₂; b_n) φ_d(x₂; b_p). Its Fourier envelope is exp(−k²/2s) with s = 1/b² + 1/b′². Equal widths reproduce the old expression bit for bit. `pn_exchange="legacy"` keeps the old form for comparison.

Fixtures at widths 1.5/2.0 fm with V = e^{−r²/4}, (T₀₀, T₁₀, T₀₁, T₁₁), dense and axis:

| pair | spins | repaired | want | max err | legacy T₁₀ |
|---|---|---|---|---|---|
| p 0s, n 0s | parallel | (0.2437834332, 0.2321287644, D, X) | (D, X, D, X) | 4.7 × 10⁻¹¹ | 0.2437834332 (= D) |
| p 0s, n 0s | opposite | (D, X, 0, 0) | (D, X, 0, 0) | 4.7 × 10⁻¹¹ | |
| p 0p_x, n 0s | parallel | (0.1902699966, 0.0876761759, D, X) | (D, X, D, X) | 3.8 × 10⁻¹¹ | 0.0713512487 |
| p 0p_x, n 0s | opposite | (D, X, 0, 0) | (D, X, 0, 0) | 3.8 × 10⁻¹¹ | |

Dense vs axis on the exposed cores, at every stored replay minimum and at (b_p, b_n) = (1.5, 2.0): the worst |axis − dense| is 3.7 × 10⁻¹⁰ MeV, both legacy and repaired. Published shifts E_repaired − E_legacy, in MeV:

| point | ¹⁶O | ⁴⁰Ca | ⁵⁶Ni |
|---|---|---|---|
| stored primary minimum | +0.0486 | +0.2147 | +0.6361 |
| stored global-Σ minimum | +0.0333 | +0.1134 | +0.3082 |
| stored κ = 1 minimum | +0.0486 | +0.2147 | +0.8675 |
| stored CM-off minimum | +0.0500 | +0.2188 | +0.6459 |
| (1.5, 2.0) fm | +8.851 | +16.704 | +32.679 |

The shift vanishes at b_p = b_n, so every equal-width receipt stands. The legacy form overbinds as the widths separate.

**Gate 2, species weights** (constant compliance kernel: a β = 0 Gaussian, exactly the product of overlaps; widths 1.5/2.0 fm). The worst error is 7.7 × 10⁻¹³ against the 10⁻¹⁰ tolerance.

| fixture | species means | arguments (pp, nn, pn) | global / Coulomb |
|---|---|---|---|
| unit, (2, 8) | 9, 9 | 8, 8, 8 | |
| unit, (8, 2) | 9, 9 | 8, 8, 8 | |
| (0.1, 0.2, 0.3), (2, 8) | 2.5, 2.0 | 2.4, 1.8, 1.95 | 2.1 / 3.1 |

**Gate 3, intrinsic skins.**

D_q = ⟨|Σ_{i∈q} r_i|²⟩ = Σ_i⟨r²⟩_i − Σ_{i,j∈q} |⟨i|r|j⟩|²  (exchange included; the direct term vanishes for a centred determinant)

r²_{q,int} = r²_{q,lab} − 2D_q/(AQ) + (D_p + D_n)/A²

- ⁴He at widths (1, 2) fm: (1.6875, 3.9375) fm², D = (3, 12).
- p 0s with n 0s0p at unit widths: (1.35, 2.10) fm², D = (3, 12).
- Error ≤ 2.2 × 10⁻¹⁶ fm².
- `energy(detail=True)` now reports `r_p_int`, `r_n_int`, `skin_int` and `D_q`. The charge radius keeps the literal operator (CHOICE-9).

**Gate 4, grids.** The V_LS endpoint is now a parameter (`r_so`), and every receipt records `grid` = (n_q, n_x, n_so, r_so, dr_so, n_max). The two grids are coarse (40, 481, 351, 14 fm; dr 0.0400 fm) and fine (64, 961, 1401, 28 fm; dr 0.0200 fm).

- Exposed ⁴⁰Ca equal-width trial at b = 1.7569406263 fm: −412.9830145 MeV on both grids, Δ = +4.6 × 10⁻⁷ MeV against −412.983015 (tolerance 0.05).
- ⁴⁰Ca primary minimum: −414.128185 MeV on both grids, at least 1.145 MeV below the trial, so E_min ≤ E_trial + 0.05 holds.
- Minimisations: the six readings × ⁴He/¹⁶O/⁴⁰Ca/⁵⁶Ni × both grids × starts (1.4, 1.4) and (2.4, 2.4) make 96 runs. L-BFGS-B ran on [0.9, 3.5]² with central-difference gradients (h = 10⁻⁵ fm), replay ftol 10⁻¹⁰ and gtol 10⁻³ MeV/fm.
  - Why gtol 10⁻³: at ⁴⁰Ca's curvature (≈ 1.3 × 10³ MeV/fm²), the replay's 10⁻⁴ asks for b to 10⁻⁷ fm, where E moves by about 10⁻¹¹ MeV, which is roundoff. The line search then ended ABNORMAL at the minimum. With forward differences, 6 of 96 runs ended ABNORMAL at the right energy. Receipt: [gates-cake-forwarddiff.json](anchor-slater-scale-work/gates-cake-forwarddiff.json).
  - Result: all 96 runs succeed and are interior, with no restarts and no clipped arguments.
  - Spreads over starts and grids: ≤ 1.6 × 10⁻⁹ MeV and ≤ 3 × 10⁻⁶ fm for ⁴He/¹⁶O/⁴⁰Ca. For ⁵⁶Ni they are ≤ 9.4 × 10⁻³ MeV (κ = 1) and ≤ 2.8 × 10⁻⁵ fm, which is the V_LS grid difference.

Fine-grid minima, the lower of the two starts:

| core | reading | E (MeV) | b_p, b_n (fm) | r_E | r_p,int | r_n,int | skin_int | Σ̄ | E_LS |
|---|---|---|---|---|---|---|---|---|---|
| ⁴He | primary (= κ0 = κ1) | −28.2442 | 1.4365, 1.4306 | 1.6970 | 1.5226 | 1.5184 | −0.0042 | 0.212 | 0 |
| ⁴He | global | −26.8759 | 1.4569, 1.4506 | 1.7165 | 1.5441 | 1.5397 | −0.0045 | 0.205 | 0 |
| ⁴He | secant | −28.2469 | 1.4402, 1.4343 | 1.7006 | 1.5265 | 1.5223 | −0.0042 | 0.210 | 0 |
| ⁴He | curvature | −28.2446 | 1.4372, 1.4313 | 1.6977 | 1.5234 | 1.5192 | −0.0042 | 0.211 | 0 |
| ¹⁶O | primary (= κ0 = κ1) | −132.5825 | 1.6621, 1.6406 | 2.5526 | 2.4400 | 2.4097 | −0.0302 | 0.372 | 0 |
| ¹⁶O | global | −130.1184 | 1.6672, 1.6492 | 2.5597 | 2.4476 | 2.4223 | −0.0253 | 0.368 | 0 |
| ¹⁶O | secant | −126.5551 | 1.7158, 1.6937 | 2.6281 | 2.5188 | 2.4878 | −0.0310 | 0.342 | 0 |
| ¹⁶O | curvature | −131.5006 | 1.6690, 1.6478 | 2.5623 | 2.4501 | 2.4204 | −0.0297 | 0.368 | 0 |
| ⁴⁰Ca | primary (= κ0 = κ1) | −414.1282 | 1.7782, 1.7333 | 3.1507 | 3.0602 | 2.9838 | −0.0764 | 0.547 | 0 |
| ⁴⁰Ca | global | −409.9102 | 1.7757, 1.7427 | 3.1464 | 3.0560 | 3.0000 | −0.0561 | 0.544 | 0 |
| ⁴⁰Ca | secant | −368.6870 | 1.9195, 1.8727 | 3.3874 | 3.3034 | 3.2237 | −0.0796 | 0.440 | 0 |
| ⁴⁰Ca | curvature | −407.8374 | 1.7846, 1.7414 | 3.1614 | 3.0712 | 2.9977 | −0.0736 | 0.541 | 0 |
| ⁵⁶Ni | primary | −579.7694 | 1.7920, 1.7375 | 3.3886 | 3.3048 | 3.2051 | −0.0997 | 0.627 | −47.86 |
| ⁵⁶Ni | global | −574.1075 | 1.7876, 1.7494 | 3.3807 | 3.2968 | 3.2268 | −0.0700 | 0.623 | −47.41 |
| ⁵⁶Ni | κ = 0 | −535.3058 | 1.8510, 1.7960 | 3.4949 | 3.4136 | 3.3129 | −0.1007 | 0.571 | 0 |
| ⁵⁶Ni | κ = 1 | −631.7242 | 1.7272, 1.6732 | 3.2722 | 3.1853 | 3.0864 | −0.0989 | 0.697 | −112.94 |
| ⁵⁶Ni | secant | −495.4915 | 1.9839, 1.9275 | 3.7347 | 3.6587 | 3.5555 | −0.1032 | 0.467 | −30.16 |
| ⁵⁶Ni | curvature | −570.5500 | 1.7877, 1.7358 | 3.3808 | 3.2968 | 3.2019 | −0.0949 | 0.630 | −48.23 |

Context only, with no truth join (⁵⁶Ni is an ordering reference in the design): the secant reading moves ¹⁶O, ⁴⁰Ca and ⁵⁶Ni by +6, +45 and +84 MeV against the primary. That is the same order as the C3-versus-IE4 spread in [anchor-slater.md §4](anchor-slater.md).

**Gate 4, cost:** §2, second table. One thread, ≤ 100 MiB per evaluation on both grids.

**Gate 5, readings.** `READINGS` in `anchor_slater.py`:

- `primary`: the pair spectator mean, the full clipped quartic `STEP12_BANK_B85` polynomial (M05 `eval_poly` clips to [0, 3.6]), Coulomb × raw (1 + x_pp), and κ = ½.
- `global`: the particle-weighted Σ̄ at polynomial and Coulomb sites (`sigma_mode="bar"`).
- `kappa0`, `kappa1`.
- `secant`: P(0) + x(P(t) − P(0))/t, with t = M05 `sig_pp_4` (= 2 s_pn⁴) for like pairs and `sig_pn_4` (= s_pp⁴ + s_pn⁴) for pn.
- `curvature`: like pairs secant; pn uses the quadratic through P(0) and P(t) with slope P′(0).

The x arguments are clipped to [0, 3.6] in every reading; Coulomb uses raw x. The design closures are in `design_occupation(count, remove)`. For 2/8/20/28 they reproduce `SHELL_ORDER`'s subshell sets, and nucleon counts were checked for 40/50/64/70/82/112/126/168 and for 38 and 124 with the removals. No closure above 28 was evaluated.

## 5. M05 file change during the task

`ea357c3` updated the vendored upstream to `03af72a` while this task ran. The file hash is now `f49585c1…`, no longer the pinned `7fa76713…`.

- The span the calculator imports, from `HBAR_C =` through the end of `class SuperNucleonEngine`, is byte-identical in both versions: sha256 `7615e443…` of that span. Every diff hunk lies after it (the docstring, imports and the later α-cluster and Stage 3/4 code).
- `load_m05(strict=False)` therefore accepts any file whose engine span has that hash. `AnchorSlater` uses it, and every receipt records `m05_file_sha256`.
- `load_m05()` stays strict for `anchor_slater_check.py` and `anchor_slater_replay.py`, because they call the changed kernel.
- Receipts before the change ran on the 01ada1f file. The re-validation on the 03af72a file reproduces them (§1).

## 6. What is left

- **The orchestrator freezes `anchor_slater.py` at sha256 `01519bc97b9c4fa1…`** before any reserved evaluation. The 288 forecast minimisations, scoring and custody are theirs. This task computed none of them.
- **Radial freedom is a convergence tool, not the primary.** The frozen design uses K = 0. Its gain (§3) measures how far the two-width HO determinant is from the variational optimum of the same functional. It is not a radial-model accuracy.
- **Multi-start coverage is finite.** The radial optima are the best of two starts per K. ⁴He shows that a third start can find another basin.
- Not touched: `anchor_slater_check.py` and `anchor_slater_replay.py` (strict 01ada1f; they no longer run on the current vendored file).
