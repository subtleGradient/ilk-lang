# Anchor cores: M05 Stage 2 replay and the #105 spherical Slater calculator

Task: [replay M05's anchor cores and build the heavy-anchor Slater calculator](../../../.tasks/task-nuclear-calc-anchor-slater-replay.md).
Pin: upstream `01ada1f`. [trefoil_05_supernucleon_periodic_ladder.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py)
(sha256 `7fa76713…`) is imported unmodified; every driver checks the hash. Context:
[upstream replies](../upstream-replies-2026-12-07.md), [M05 crossing](m05-crossing.md),
[gap loop lap 1](../../gap-loop/lap1.md) (Euler-grid finding).

Code (ours):

- [`anchor_slater_replay.py`](../machines/anchor_slater_replay.py): Stage 2 replay, scale scan and Euler-grid convergence.
- [`anchor_slater.py`](../machines/anchor_slater.py): the calculator.
- [`anchor_slater_run.py`](../machines/anchor_slater_run.py): variational runs and variants.
- [`anchor_slater_check.py`](../machines/anchor_slater_check.py): the Brink-limit cross-check against M05's kernel.

Raw output is in [`anchor-slater-work/`](anchor-slater-work/).

**Rules.** Everything here is a replay of M05 or a fidelity check against it. Fidelity (agreeing with M05) is not physical accuracy. **No nucleus outside M05's own cores was computed.** ⁴⁸Ca, ⁶⁸Ni, ⁹⁰Zr, Sn, Gd and ²⁰⁸Pb are reserved for the preregistered test. Experimental energies below are the literals in M05's `specs` table (M05:846–854). We use them only as context, never as targets.

## Bottom line

1. **Stage 2 is a replay of per-nucleus inputs, not a variational calculation.** Each core gets a hand-assigned polyhedron and scale (M05:793–855). In M05's own Hamiltonian, none of the nine assigned scales is an energy minimum. For eight of the nine cores, E(scale) falls without bound as the scale shrinks (⁴⁰Ca: −311 MeV at the assigned 2.42 fm, −1302 at 1.0, −9473 at 0.4). The runaway comes from the cluster-only kinetic terms df/dt (M05:582–587, 671–705).
2. **The author's O(3) grid is not converged.** We confirm the gap-loop finding independently, to the digit. Converged values are below. **His quoted numbers mix the two energy columns:** ¹⁶O −128.20 is E_IE4, while ²⁴Mg −203.06, ²⁸Si −239.94 and ³⁶Ar −304.91 are E_C3. **All four are values from the 4-point grid.** Converged, ¹⁶O is −137.70 (C3) or −140.75 (IE4), against −127.62 in the code's table.
3. **The calculator is implemented and bounded below.** It is a spherical HO Slater determinant per species, with exact nonlocal direct + exchange traces in all spin/parity channels, `poly[ch](Σ_pair)`, Σ from #105's folding, the M05 compliance kinetic term (1+S)⁻¹, the V_LS fold of `fits["l_*"]`, and (1+Σ_pp)V_Coul, minimised over (b_p, b_n).
   - Its two-body traces match M05's own kernel in the Brink limit: ¹⁶O to 1 keV, ⁴⁰Ca to 0.3–0.4 MeV, which is within the extrapolation noise.
   - ⁴He reproduces M05's −28.2432 MeV to 1.2 keV at b = 1.43. Its free minimum is b ≈ 1.43–1.44.
4. **Fidelity against converged M05 holds only for ¹⁶O.** Residuals (ours − M05 converged) are:
   - ¹⁶O: +5.1 (C3) / +8.1 (IE4) MeV
   - ⁴⁰Ca: −126 / −115 MeV
   - ⁵⁶Ni: −65 / −44 MeV

   That is a wavefunction difference (a variational spherical determinant vs assigned α polyhedra) plus an operator difference, the Σ expansion (§4). The calculator is more compact than M05's cores (⁴⁰Ca r_E 3.16 vs 3.50 fm) and has a larger Σ̄ (0.55 vs 0.43).
5. **The sketch is underdetermined at the level that matters.** The open choices (§5) move ⁵⁶Ni by up to ±50 MeV (the V_LS normalisation). Σ_ab is not defined, nor is the Σ truncation, and on the same ⁴⁰Ca determinant the readings differ by 200 MeV. Posted to #105 (§7).

## 1. Stage 2 replay at the author's grid (`euler_grid_o3(4, 4, 4)`)

tosh (i7-7700K, Linux, Python 3.12.16, NumPy 2.5.5). Engine build 0.34 s. Nine cores 10.95 s in total, peak RSS 888 MiB. GCM mode (`--gcm`, 2×2 scale pairs) took 35.8 s, peak 889 MiB. Another lane job shared tosh. [JSON](anchor-slater-work/m05-stage2-tosh.json), [GCM JSON](anchor-slater-work/m05-stage2-gcm-tosh.json).

**Inputs assigned per nucleus** (M05:793–855): the polyhedron (shape and its internal ratios) and the scale. In GCM mode, the scale pair. Shared by all cores: b_w = 1.43 fm, the A = 2 bank and the Euler grid. E_exp and r_exp only enter the residual printout.

| core | N_α | polyhedron (M05) | scale (fm) | E_C3 | E_IE4 | E in code | r_E / code | Σ̄ | ζ | rot. reps | wall (s) | GCM scales | GCM E_C3 | GCM E_IE4 | GCM wall (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ¹⁶O | 4 | regular tetrahedron | 1.60 | −125.33 | **−128.20** ◆ | −127.62 | 2.579 / 2.699 | 0.370 | 0.82 | 4 | 0.01 | 1.45, 1.80 | −126.35 | −130.11 | 0.04 |
| ²⁰Ne | 5 | D3h trigonal bipyramid (axial 1.18 s) | 1.85 | −175.54 | −179.01 | −160.65 | 2.825 / 3.006 | 0.363 | 0.76 | 10 | 0.05 | 1.70, 2.05 | −178.00 | −183.06 | 0.22 |
| ²⁴Mg | 6 | octahedron, axial 1.28 s / equatorial 0.92 s | 1.98 | **−203.06** ◇ | −208.14 | −198.26 | 2.929 / 3.057 | 0.392 | 0.74 | 2 | 0.03 | 1.80, 2.15 | −204.00 | −210.18 | 0.22 |
| ²⁸Si | 7 | centre + puckered hexagon (1.18 s, z = ±0.32 s) | 2.18 | **−239.94** ◇ | −247.51 | −236.54 | 3.213 / 3.122 | 0.401 | 0.65 | 7 | 0.37 | 2.00, 2.35 | −241.89 | −251.54 | 3.54 |
| ³²S | 8 | D4d square antiprism (z = ±0.62 s) | 2.18 | −300.59 | −306.64 | −271.78 | 3.262 / 3.261 | 0.381 | 0.65 | 4 | 0.41 | 2.00, 2.35 | −305.97 | −315.62 | 2.06 |
| ³⁶Ar | 9 | centre + cube (0.72 s) | 2.32 | **−304.91** ◇ | −313.50 | −306.72 | 3.420 / 3.390 | 0.395 | 0.65 | 2 | 0.27 | 2.15, 2.50 | −310.14 | −323.15 | 0.98 |
| ⁴⁰Ca | 10 | tetrahedron 0.58 s + octahedron 1.22 s | 2.42 | −310.90 | −322.18 | −342.05 | 3.490 / 3.478 | 0.428 | 0.58 | 2 | 0.46 | 2.25, 2.60 | −325.94 | −342.74 | 1.52 |
| ⁵²Fe | 13 | centre + icosahedron (1.22 s) | 2.62 | −516.00 | −531.17 | −447.70 | 3.704 / 3.600 | 0.426 | 0.58 | 3 | 3.66 | 2.45, 2.80 | −529.41 | −553.19 | 11.32 |
| ⁵⁶Ni | 14 | octahedron 0.88 s + cube 0.76 s | 2.68 | −557.24 | −579.71 | −484.00 | 3.739 / 3.750 | 0.462 | 0.58 | 2 | 5.35 | 2.50, 2.85 | −569.32 | −603.93 | 15.07 |

The quoted values in #106 are marked: ◆ quoted from the E_IE4 column, ◇ quoted from the E_C3 column. The #105 radii (3.262, 3.490, 3.739 fm) and Σ̄ values (0.37, 0.43, 0.46) are read off this table. #106 says the cores are "deeply bound by 14.4–88.0 MeV below the N_α α breakup threshold". Those two figures reproduce only from the **experimental** energies: ¹⁶O gives 127.62 − 4·28.296 = 14.43, and ⁵⁶Ni gives 484.00 − 14·28.296 = 87.9. They are not model output.

**Which column?** Neither column is a variational total energy. Both are ⟨H⟩ of one assigned configuration, and they differ only in how the Σ dependence of the pn even channels is expanded:

- **C3** uses the linear complete-3B secant (M05:777).
- **IE4** adds a 3-body slope and a 4-body curvature term (M05:778–779, `build_ie4_ext` M05:482–496).
- The pp/nn treatment is the same in both.

The calculator evaluates `poly[ch]` at the pair Σ to all orders. Structurally that is closer to IE4, but it is not identical to either column. We therefore always name the column and report residuals against both.

## 2. Converged O(3) grid

Criterion (ours): |E(N) − E(N−8)| < 0.1 MeV in both columns, where the grid is `euler_grid_o3(N, N, N)` (2N³ rotations). We computed ¹⁶O, ⁴⁰Ca and ⁵⁶Ni ourselves on cake: the rotation grid is split over 4 processes, and the chunked sum reproduces N = 4 exactly. Wall time was 3426 s, with peak RSS 2.8 GiB per worker. [JSON](anchor-slater-work/m05-stage2-euler-cake.json). For the other six cores we cite the [gap-loop N = 32 table](../../gap-loop/lap1.md) (commit `d9599a0`, printout [`m05-e32-p22-s18.txt`](../../gap-loop/lap1-work/m05-e32-p22-s18.txt)). Our N = 32 values agree with it to every printed digit.

| core | E_C3 N=4 | E_C3 converged | E_IE4 N=4 | E_IE4 converged | r_E converged | status |
|---|---|---|---|---|---|---|
| ¹⁶O | −125.33 | **−137.70** | −128.20 | **−140.75** | 2.558 | converged by N = 16 (ours) |
| ²⁰Ne | −175.54 | −162.32 | −179.01 | −165.56 | 2.837 | gap loop: < 0.01 by N = 28 |
| ²⁴Mg | −203.06 | −197.00 | −208.14 | −202.12 | 2.936 | gap loop: < 0.01 by N = 28 |
| ²⁸Si | −239.94 | −219.00 | −247.51 | −226.09 | 3.230 | gap loop: < 0.01 by N = 28 |
| ³²S | −300.59 | −263.54 | −306.64 | −269.02 | 3.288 | gap loop: < 0.01 by N = 28 |
| ³⁶Ar | −304.91 | −292.75 | −313.50 | −301.09 | 3.427 | gap loop: 0.08 (N 28 → 32) |
| ⁴⁰Ca | −310.90 | **−288.14** | −322.18 | **−299.09** | 3.502 | ours: N = 24/32/40 → −286.77/−288.08/−288.14; converged (0.06) |
| ⁵⁶Ni | −557.24 | **−515.1 ± 1** | −579.71 | **−536.6 ± 1** | 3.754 | ours: N = 24/32/40 → −510.53/−514.29/−515.12; **not** converged (0.83 at 32 → 40; geometric tail ≈ 0.25) |
| ⁵²Fe | −516.00 | −483.57 | −531.17 | −498.09 | 3.718 | gap loop: 0.08 (N 28 → 32) |

Converged, M05's cores against the code's own experimental literals are: ¹⁶O +10.1 MeV overbound (C3), ⁴⁰Ca 54 MeV underbound, ⁵⁶Ni 31 MeV overbound. This is context only (a replay of assigned scales).

## 3. Are the assigned scales variational? (M05's own energy)

Single-scale E_C3 and E_IE4 on a 0.1-fm grid from 0.4 to 3.4 fm, at the author's 4-point grid, on cake (148 s, peak 1.5 GiB). [JSON](anchor-slater-work/m05-stage2-scan-cake.json). The `peak_rss_MiB` field in that file is mislabelled: it holds KiB, a darwin units bug that is fixed in the driver.

| core | assigned | interior minima of E_C3 | slope dE_C3/ds at assigned (MeV/fm) | E_C3 at 1.0 / 0.4 fm |
|---|---|---|---|---|
| ¹⁶O | 1.60 | 1.30 (−126.5) | +9 | −125.0 / … (minimum 1.30) |
| ²⁰Ne | 1.85 | none | +16 | −254.6 / −1108.8 |
| ²⁴Mg | 1.98 | 1.90 (−203.1) | +3 | −282.7 / −1622.9 |
| ²⁸Si | 2.18 | none | +6 | −356.6 / −1464.2 |
| ³²S | 2.18 | none | +37 | −515.6 / −4546.6 |
| ³⁶Ar | 2.32 | none | +38 | −1130.8 / −16597.9 |
| ⁴⁰Ca | 2.42 | none | +72 | −1301.9 / −9472.7 |
| ⁵²Fe | 2.62 | none | +92 | … / −77851 |
| ⁵⁶Ni | 2.68 | none | +87 | … / −116577 |

E_IE4 has no interior minimum for any core. The ¹⁶O minimum in E_IE4 lies at the 1.0-fm scan edge.

**Where the runaway comes from.** We zeroed M05's cluster-only kinetic corrections in a copy of the configuration tuple, never in the upstream file. These are df = F_ext − F_orb (M05:582–585, used at 671–673 and 686) and dt with the tangential projector P_tan (M05:586–588, used at 688–705). [JSON](anchor-slater-work/anchor-slater-check-cake.json), key `cluster_term_split`.

E_C3 in MeV, at the author's grid:

| point | as published | df off | dt and P_tan off | both off |
|---|---|---|---|---|
| ²⁰Ne @1.0 | −254.6 | −194.8 | −199.9 | −140.1 |
| ⁴⁰Ca @1.0 | −1301.9 | −1000.1 | −523.7 | −221.8 |
| ⁵⁶Ni @1.0 | −6491.0 | −4916.6 | −1732.5 | −158.1 |
| ⁴⁰Ca @2.42 (assigned) | −310.9 | −312.5 | −309.4 | −311.0 |
| ⁵⁶Ni @2.68 (assigned) | −557.2 | −572.7 | −558.6 | −574.0 |

Both families diverge as the α centres merge, and they are harmless at the assigned scales. They have no meaning without α centres, so the calculator omits them (CHOICE-3).

**The runaway is not a grid artefact.** We repeated selected points at `euler_grid_o3(24, 24, 24)` on tosh, 4 processes, 4.7 ks wall. [JSON](anchor-slater-work/m05-stage2-scan-euler24-tosh.json).

| core | scale (fm) | E_C3 | E_IE4 |
|---|---|---|---|
| ²⁰Ne | 1.4 | −172.8 | −180.7 |
| ²⁰Ne | 1.0 | −216.3 | −229.8 |
| ⁴⁰Ca | 2.0 | −339.0 | −363.7 |
| ⁴⁰Ca | 1.6 | −481.4 | −532.8 |
| ⁴⁰Ca | 1.0 | −1227.3 | −1351.8 |
| ⁴⁰Ca | 0.45 | −7013.2 | −7202.5 |
| ⁵⁶Ni | 2.2 | −546.3 | −607.1 |
| ⁵⁶Ni | 1.6 | −761.8 | −932.4 |
| ⁵⁶Ni | 1.0 | −5864.5 | −6198.5 |

At the converged grid, the assigned ⁴⁰Ca scale (2.42 fm) gives −288.1 MeV; shrinking it to 2.0 fm already gives −339. If R_scale were chosen variationally, the second question in our earlier #105 comment, Stage 2 as published would have no minimum.

## 4. The calculator

**What it computes.** For each species, one Slater determinant of HO spin-orbitals filled in spin-orbit order:

- ⁴He: (0s)²
- ¹⁶O: + 0p
- ⁴⁰Ca: + 1s0d
- ⁵⁶Ni: + 0f7/2

The two species have their own widths b_p and b_n. The basis is Cartesian HO functions up to N_max, and 0f7/2 is selected by diagonalising 10L² + l·s inside the N = 3 shell.

Each Gaussian two-body term factorises into x, y, z factors. Each 1D factor is a Fourier integral, done exactly by Gauss–Hermite quadrature.

**Energy:**

E = T₁ + T₂ + V_pp + (1+Σ_pp)V_Coul + V_nn + V_pn + κ·E_LS

- **T₁** = Σ_q ħ²(1/2m_q − 1/2M) Tr[½(F_q K_q + K_q F_q)], with F_q = (1 + S_q)⁻¹. S_q is the compliance mean field in the occupied orbitals (#105 Q12, M05:575–578).
- **T₂** = +ħ²/2M · f̄ · Σ_q Σ_{ij∈q} |⟨i|∇|j⟩|². This is the exchange part of ⟨P²⟩/2M, weighted by f̄ as in M05:677.
- **V terms.** Σ_{i,j} ⟨ij| V_{πS} P_π P_S |ij⟩ in every allowed (parity, spin) channel:
  - like pairs: (even, S=0) with `poly[V0_qq_ev](Σ_qq)`, and (odd, S=1) with `odd_sog[V1_qq_od]`
  - pn pairs: (e,1) `poly[VC_pn_ev]`, (e,0) `poly[V0_pn_ev]`, (o,1) `odd_sog[VC_pn_od]`, (o,0) `odd_sog[V0_pn_od]`

  Built from the four traces ⟨V⟩, ⟨VP_r⟩, ⟨VP_σ⟩ and ⟨VP_rP_σ⟩ of the spin-resolved density matrices.
- **E_LS** = Σ_i ⟨i| 3ħ²/2m₀ · (1/r) dλ_q/dr · l·s |i⟩. Here λ_q is the #105 fold of `l_qq` with (1 − ½P_ex), plus `l_pn` (M05:973–978, 1017–1018). κ is CHOICE-4.

**Checks**

- **⁴He at b = 1.43** (M05's b_core): −28.24205 MeV against M05 `alpha_immersion_eos(0)` −28.24325 MeV. Σ̄ is 0.212707 in both, and r_E is 1.68990 fm in both.

  The 1.2-keV gap comes from CHOICE-2. We put ½(s_pp⁴ + s_nn⁴) + s_pn⁴ on pn pairs; M05:288 uses s_pp⁴ + s_pn⁴.
- **Brink limit, compliance off.** The s-fits are zeroed in a copy of the engine, and the polyhedron is shrunk at fixed b_w = 1.43 fm. M05's kernel at scales (0.2, 0.3, 0.45), extrapolated in s² and s⁴, against our HO determinant at b = 1.43:
  - ¹⁶O: −62.472 vs **−62.471** MeV
  - ⁴⁰Ca: −94.06 (cake) / −94.18 (gold) vs **−93.77** MeV

  The ⁴⁰Ca extrapolation is noisy: the s = 0.2 point differs by 0.06 MeV between hosts. This validates the kinetic, CM and direct/exchange channel traces.
- **Brink limit, compliance on.** Σ̄ is 0.539 (M05, s = 0.2) vs 0.542 (ours) for ¹⁶O, and 0.956 vs 0.963 for ⁴⁰Ca. Same determinant, so the Σ fold matches.

  The energies differ by construction: ours (poly at the pair Σ) vs M05 C3 and IE4, both with df/dt off. In MeV:

  | core | ours | M05 C3 | M05 IE4 |
  |---|---|---|---|
  | ¹⁶O | −110.6 | −107.2 | −119.0 |
  | ⁴⁰Ca | −271.5 | −122.4 | −327.1 |

  At Σ ≈ 1 the secant (C3) and quadratic (IE4) expansions of the same polynomial differ by 200 MeV. The many-body truncation of Σ is therefore the dominant operator difference between M05 Stage 2 and the #105 sketch.
- **Quadrature.** nq 40 → 64, x-grid 481 → 6001 and SO grid 351 → 1400 change E at the minimum by < 0.005 MeV in every case. **The calculator has no angular or projection quadrature.** The determinant is spherical (closed j-shells), so it is already 0⁺. It also has no radial box, so the 22-fm hard-wall issue in [m05-crossing.md](m05-crossing.md) does not apply.

### Variational results (cake, 4 processes)

Code hash `a2f6ddc4e2d3bd3e` (sha256 prefix of `anchor_slater.py` + `anchor_slater_run.py`). The 22 jobs ran in 175 s wall, peak RSS 321 MiB per process. [JSON](anchor-slater-work/anchor-slater-run-cake.json).

| core | E (MeV) | b_p, b_n (fm) | r_E (fm) | Σ̄ | f̄ | T₁ | T₂ | V_pn | V_pp + V_nn | (1+Σ)V_C | E_LS | evals × s/eval |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ⁴He | −28.245 | 1.439, 1.428 | 1.700 | 0.212 | 0.825 | 37.5 | 0 | −51.4 | −15.2 | 0.83 | 0 | 60 × 0.6 |
| ¹⁶O | −132.617 | 1.666, 1.636 | 2.559 | 0.372 | 0.730 | 188.6 | 4.2 | −285.0 | −59.1 | 18.7 | 0 | 39 × 0.5 |
| ⁴⁰Ca | −414.313 | 1.781, 1.729 | 3.156 | 0.547 | 0.651 | 513.3 | 6.6 | −912.3 | −141.1 | 119.2 | 0 | 27 × 0.5 |
| ⁵⁶Ni | −580.299 | 1.796, 1.731 | 3.396 | 0.628 | 0.618 | 787.4 | 8.0 | −1383.5 | −176.8 | 232.7 | −48.0 | 27 × 2.1 |

The curvature at the minimum (E rise for +0.05 fm in b_p or b_n) is 0.09 (⁴He), 0.48 (¹⁶O), 1.6 (⁴⁰Ca) and 2.5 MeV (⁵⁶Ni).

**Fidelity residuals.** ΔE = E_ours − E_M05 (converged) in MeV, and Δr_E = ours − M05 in fm:

| core | vs E_C3 | vs E_IE4 | Δr_E | Σ̄ ours / M05 |
|---|---|---|---|---|
| ⁴He | −0.002 (vs −28.243) | — | +0.010 | 0.212 / 0.213 |
| ¹⁶O | **+5.08** | **+8.13** | +0.001 | 0.372 / 0.370 |
| ⁴⁰Ca | **−126.2** | **−115.2** | −0.346 | 0.547 / 0.428 |
| ⁵⁶Ni | **−65.2 ± 1** | **−43.7 ± 1** | −0.358 | 0.628 / 0.462 |

At the author's 4-point grid the residuals would read differently: ¹⁶O −7.3 / −4.4, ⁴⁰Ca −103 / −92, ⁵⁶Ni −23 / −0.6. The near-zero ⁵⁶Ni IE4 residual at the author's grid is a coincidence of two errors and should not be cited.

**Reading.** ¹⁶O agrees in size and Σ̄, and its radius agrees to 1 mfm. Beyond ¹⁶O the calculator is not a faithful reimplementation of M05 Stage 2, and nothing in the sketch says it should be. M05 uses assigned α polyhedra with secant Σ expansions; the sketch uses a variational spherical determinant with poly(Σ) to all orders.

The spherical determinant finds a denser state: r_E is 0.35 fm smaller, and Σ̄ is larger by 0.12 (⁴⁰Ca) and 0.17 (⁵⁶Ni). At that density the kinetic compliance F = (1+S)⁻¹ removes about 35% of the kinetic energy (f̄ = 0.65 for ⁴⁰Ca and 0.62 for ⁵⁶Ni). That outweighs the weakening of `poly[ch]` with Σ and the anti-screened Coulomb.

For context only: against the code's experimental literals this overbinds ⁴⁰Ca by 72 MeV and ⁵⁶Ni by 96 MeV. Σ̄ rises with A (0.21, 0.37, 0.55, 0.63) instead of saturating near the 0.43–0.46 that #105 states.

**Cost.** Per energy evaluation: 0.5 s (N_max ≤ 2) and 2.1 s (N_max = 3) on one cake core. A variational minimum takes about 15–60 s. The dense spatial tensor scales as n_cart⁴ × 33 Gaussians, with n_cart = (N_max+1)(N_max+2)(N_max+3)/6.

Memory and cost were extrapolated by formula only; nothing was computed for these anchors.

| N_max | needed for | n_cart | memory per width pair |
|---|---|---|---|
| 3 | ⁴⁸Ca | 20 | as for ⁵⁶Ni |
| 4 | 0g9/2 | 35 | ≈ 0.4 GB |
| 5 | 0h11/2 | 56 | ≈ 2.6 GB |
| 6 | 0i13/2 | 84 | ≈ 13 GB |

The prereg anchors above N_max = 3 therefore need the axis-factorised contraction (not yet written) or a spherical Talmi–Moshinsky implementation.

## 5. Where the prescription left a choice open (ours, labelled)

The #105 sketch names the ingredients. These are the points where it does not fix the operator. Effects are on E at the variational minimum, in MeV, for ¹⁶O / ⁴⁰Ca / ⁵⁶Ni.

| # | open point | our choice | alternative tried | effect |
|---|---|---|---|---|
| CHOICE-1 | `SHELL_ORDER` (named in #105, not present at 01ada1f) | standard spin-orbit order up to 0f7/2 | — | none for N = Z ≤ 28 closed shells |
| CHOICE-2 | **Σ_ab**, the Σ argument of `poly[ch]` for a pair. Per orbital pair it is not invariant under rotations of the occupied space | species-pair spectator mean ½(Σ̄_q + Σ̄_q′) − mutual wake (reproduces M05's α bookkeeping, M05:282–288) | Σ̄ for every pair | +2.5 / +4.3 / +5.9 |
| CHOICE-3 | Kinetic compliance and CM. The sketch names only V terms | M05's F = (1+S)⁻¹ symmetric trace; exact ⟨P²⟩/2M with f̄ on the two-body part; M05's cluster-only df/dt terms omitted (they need α centres and cause the §3 runaway) | two-body CM off | −4.2 / −6.6 / −8.0 |
| CHOICE-4 | **V_LS normalisation** in an energy. M05 uses the fold only as a one-body potential for a valence nucleon (M05:1017–1018). Two-body spin-orbit appears in M03/M04 (M04:306–309) | κ = ½ (field generated by the same nucleons) | κ = 0 / 1 | ⁵⁶Ni: +44.6 / −52.1 (¹⁶O, ⁴⁰Ca: 0, spin-saturated) |
| CHOICE-5 | P_ex width in the λ fold; M05 Stage 3's extra 0.75 b² smearing (an α-internal fold) | b_core = 1.43 (M05:971); no extra smear | — | not varied |
| CHOICE-6 | Coulomb anti-screening factor | (1+Σ_pp) with the pp spectator Σ on the full pp Coulomb (direct + exchange, even + odd) | — | not varied (the anti-screening part is +6 / +41 / +81) |
| CHOICE-7 | Explicit tensor | none: the LOCV effective central `VC_pn_ev` carries it, as in M05 | — | — |
| CHOICE-8 | Radial freedom | pure HO orbitals, two widths (the sketch allows "HO or Gaussian-packet") | b_p = b_n | +0.12 / +1.33 / +3.32 |
| CHOICE-9 | Charge radius | point-proton HO ⟨r²⟩ − 1.5 b̄²/A + λ(R²_p + (N/Z)R²_n) (M05:883–884) | — | — |

The two choices that matter are CHOICE-2 and CHOICE-4. CHOICE-2 matters together with the deeper question of whether Σ enters to all orders (poly) or truncated (M05's C3/IE4). At ⁴⁰Ca-like Σ̄ these readings differ by 100–200 MeV (§4 checks).

## 6. Box and grid sensitivity

- The calculator has no radial box and no surface-pairing step, so the Σ_crit box dependence in [m05-crossing.md](m05-crossing.md) does not enter.
- Stage 2 has no radial box. Its sensitivity is the Euler grid (§2).

## 7. Posted to #105

[#105 comment of 2026-12-07](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7481565054) (text: [anchor-slater-work/comment-105.md](anchor-slater-work/comment-105.md)). It asks three things:

1. The Σ_ab definition, and whether Σ enters `poly` to all orders or truncated.
2. The V_LS normalisation in a core energy.
3. The df/dt-driven runaway, as context for the open "is R_scale variational?" question in the earlier comment.

The Euler-grid finding was already posted (#105, 10:11Z) and is not repeated.

## 8. What is left

- **Before the preregistered anchors:**
  - Freeze CHOICE-2/4 (or get them from the author).
  - Write the axis-factorised (or Talmi–Moshinsky) contraction for N_max ≥ 4.
  - Add radial freedom: HF iterations, or a few HO widths per l.
  - Then freeze the code hash in the prereg before computing ⁴⁸Ca, ⁹⁰Zr, ¹³²Sn or ²⁰⁸Pb.
- **Not tested:** the #105 claim that the symmetry energy comes from the A = 2 bank. It needs N ≠ Z anchors, and all of those are reserved.
