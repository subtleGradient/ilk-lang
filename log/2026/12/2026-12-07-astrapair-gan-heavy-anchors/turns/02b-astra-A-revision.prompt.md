You are side A (astra-A); the other side is astra-B.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-07-astrapair-gan-heavy-anchors.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Which heavy closed-shell forecast should the anchor-Slater calculator freeze, and how is it scored?

**Decision needed:** a preregistration design for
[task-nuclear-calc-anchor-slater-prereg](../../.tasks/task-nuclear-calc-anchor-slater-prereg.md).
The design is frozen before any reserved nucleus is computed. The code hash comes later, from the
scaling task.

**The calculator:**

- **What it is:** our implementation of Binyamin's #105 heavy-nucleus recipe, documented in
  [anchor-slater results](../theory/results/anchor-slater.md). Per species, a spherical HO
  Slater determinant with exact direct and exchange traces, `poly[ch](Σ)` from `STEP12_BANK_B85`,
  anti-screened Coulomb and V_LS, minimised over (b_p, b_n). It has no shape choice, which is
  why it can forecast where M05 can't.
- **Validated:** against M05's operators, ⁴He within 1.2 keV.
- **Results so far:** ¹⁶O −132.6, ⁴⁰Ca −414.3, ⁵⁶Ni −580.3 MeV, against converged M05 values of
  about −138/−141, −288/−299 and −515/−537.
- **Two choices the source leaves undefined:**
  1. the Σ each pair sees, and the expansion order: on ⁴⁰Ca, −122, −272 or −327 MeV depending on
     the reading
  2. the spin–orbit normalisation in the core's own energy: about ±50 MeV on ⁵⁶Ni

  Binyamin has been asked on #105; there is no answer yet.

**Reserved (unseen) nuclei:** ⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd, ²⁰⁸Pb. Some are in the
gap-loop lockbox; check with `nuclear/gap-loop/lockbox.py`.

**The prior.** The heavy forecast will probably miss binding badly. The light cores already
differ from M05 by tens of MeV, and the open choices move results by 50–200 MeV. Radii and
neutron skins, and *differences* such as S₂ₙ, the ⁴⁸Ca–⁴⁰Ca shift and the ²⁰⁸Pb skin, may be
more informative than absolute binding. The symmetry-energy claim (J ≈ 32–38 MeV from the A=2
bank, #105) is the distinctive physics claim and needs N ≠ Z anchors.

**Constraints:**

- Follow the [gap-loop](../gap-loop/README.md) and [calculator gates](../decision-records/calculator-planning-gates.md) rules.
- Choose the open choices by principle, the most literal reading of NG and #105, *without*
  consulting light-core agreement. Other readings become labelled variants, scored alongside and
  never swapped in after scoring.
- Comparators: a liquid drop (fixed and refit), plus at least one published microscopic table
  (Skyrme/Gogny/RMF) from `nuclear/cards/data/models/`.
- Cost: cake or tosh at ≤ 8 GiB per evaluation.

**The answer must contain:**

- the target list and the observables (with measurement sources and uncertainty)
- the primary reading of each open choice, with its justification, and the variants
- the comparators
- the numeric pass/fail rules per observable, including what a "useful even if wrong in absolute
  terms" result would be
- what to report for each nucleus, and the stop rule



===== CONTEXT FILE nuclear/theory/results/anchor-slater.md =====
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



===== CONTEXT FILE nuclear/theory/upstream-replies-2026-12-07.md =====
# Binyamin's replies of 7 December 2026: what each changes

Read in full on 2026-12-07 (UTC) from [asymmetric-tensor #103–#110](https://github.com/lilalittle/asymmetric-tensor/issues/103).
#103 and #105 each carry a formatting-only repost. **#104 (moments) and #107
(decay/fission) are unanswered.** Upstream code is at `01ada1f`. These are the
author's statements. Our checks of them are tracked as tasks; none is verified
here.

| Issue | What he says | What we do with it |
|---|---|---|
| [#103](https://github.com/lilalittle/asymmetric-tensor/issues/103) | NG V3.4 is authoritative for A ≥ 2; the M0x scripts at `d2bda8d` lag it. Drop Soldner α_s¹ everywhere, keeping Helmholtz α_s² = (1+Σ)⁻¹. Freeze (G_S, C_FB) = (144.80, +41.61), G_B ≡ 0, G_M = 15.171 "MeV/fm". M02 is only a topological scaffold. *Cavitation Mechanics* is the **newer** zero-parameter A = 1, 2 derivation, but must not be mixed with NG's A ≥ 3 bank. LOCV block energies are α −28.243249, t −8.287, h −7.419 MeV; M03's −25.951/−8.117/−7.346 MeV are pre-LOCV values. | Trinucleon prereg documents the lag and the energies. **G_M units:** (9/10)√α·ħc is MeV·fm, not MeV/fm (M05 task checks the code). Our earlier reading of CM as a simplified note was wrong; fix in [assumptions](assumptions.md) when next touched. |
| [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105) | Rigid 4.20 fm bond counting is not the method. Build each nucleus from the nearest 0⁺ anchor ⊕ particles / ⊖ holes, choosing the channel variationally. Anchor list runs ⁴He…²⁰⁸Pb; protons and neutrons close separately. Gives Σ̄ formulas, with values 0.213/0.37/0.43/0.46 for ⁴He/¹⁶O/⁴⁰Ca/⁵⁶Ni. **Heavy-nucleus prescription:** a nonlocal Slater determinant, direct + exchange traces with `poly[ch](Σ)` from `STEP12_BANK_B85`, V_LS and anti-screened Coulomb, minimizing E(b_p, b_n). He says the symmetry energy (32–38 MeV) follows from the A = 2 bank. M05 does not loop over the chart. | This is the first target-independent heavy-nucleus rule we have: new tasks `calc-anchor-slater-*`. M05's named anchor scales (DISSENT) remain replay. Anchors past ⁵⁶Ni were never computed upstream, so they can be preregistered. |
| [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106) | The Coulomb join and K = 2 were bugs. Hoyle +0.372 vs +0.3795 MeV "confirms" (our label: exposed replay). Helmholtz changes V_BO at five radii. χ₁/χ₂ for α, t, h and 2N tables; Σ_crit(2n) = 0.1621, Σ_crit(2p) = 0.3647. Compact cores (¹⁶O–⁵⁶Ni) need the full 4N_α-fermion SU(4) kernel (M05 Stage 2) and come with energies. The 5–7α collapse comes from a missing Pauli floor ΔK = +4·max(0, N_α−4). Explicit 3-body and 4-body nucleon-level values and an α-level spectator term ΔV_spec. | Sent to the M04, M05 and α-gas-3b workers as published variants to test alongside our own. The relayed review's α-response mismatch (−34.26 vs −34.07 MeV at 0.75) stays open until the M05 trace settles it. |
| [#108](https://github.com/lilalittle/asymmetric-tensor/issues/108) | Get odd-A spins from h_rel(μ±) roots over the Pauli-orthonormalized core density; don't hard-code the order. M05 Stage 3A gives ⁴¹Ca 7/2⁻ and ³⁹K 3/2⁺. In ¹⁶O, 1s½/0d5/2 are inverted (a residual he asks us to report). Spherical seniority-1 only; deformed mid-shell needs Nilsson/K projection. | New task `calc-odd-spins`, after the anchor cores exist. Conventional comparators get these spins cheaply, so the bar is high. |
| [#109](https://github.com/lilalittle/asymmetric-tensor/issues/109) | Use reduced mass everywhere. QED/Lamb and hyperfine terms are outside the theory. Finite nuclear size from the theory's own r_E is optional. The (1s)² formula holds across Z; He 79.0085 vs 79.0052 eV. | Our choices stand. **His own expansion gives 0.15390625 against the exact Hylleraas constant 0.15766643**, so the formula approximates the 1/Z series and does not reproduce it exactly; our He-sequence result already treats it that way. ILK worker told to confirm reduced mass in the port. |
| [#110](https://github.com/lilalittle/asymmetric-tensor/issues/110) | Primary gamma test: ¹¹B (2α+t) and mirror ¹¹C bound states. In the 6.7–6.8 MeV region, the 7/2⁻ vs 1/2⁺ assignments are told apart by whether companions to 1/2⁻₁ (~4.6 MeV) or 5/2⁻₁ (~2.3 MeV) are present. Secondary: ¹⁰B 1⁺ vs 2⁺ by relative branch to 0⁺₁(T=1), with a double-escape coincidence trap (1021.80 vs 1022.00 keV). He supplies an exposure ledger and lists what is untouched upstream: ¹¹B, ¹¹C, ¹³N, ¹⁸F, ¹⁹F, ²⁰Ne…³⁹K excited states. | **Untouched upstream ≠ blind to us:** our ENSDF snapshot already holds 76 A = 11 gamma rows, and dossier `nuc-6-5` (¹¹C) exists. Neither has been used by any model, so label it "model-unseen, publicly evaluated", not blind. Its evaluated assignments are public, so the test is whether the model reproduces them, not an open assignment. Feeds `calc-gamma-pattern-design`, then `calc-b11-gamma`. |

## Later replies (same day)

- [#112](https://github.com/lilalittle/asymmetric-tensor/issues/112), 13:44 UTC:
  - He confirms the M05 scale collapse and fixes it, pending push: a coordinate-symmetric Eq. (77) proximity operator replaces `w_co_4`. He reports convex minima, e.g. ¹⁶O at sc ≈ 1.6 fm.
  - He confirms the Euler grid is unconverged: ¹⁶O converges to −130.95 MeV at (6,6,6)–(10,10,10) on the fixed kernel.
  - Box-free thresholds are Σ_crit(2n) = 0.0698 and Σ_crit(2p) = 0.3408, consistent with our 1/R extrapolation (≈ 0.07 / 0.33).
  - Box-free ¹⁷O d3/2 resonance at +0.563 MeV vs +0.941 MeV measured, Γ 85 vs 96 keV.
  - The LOCV A=3 wavefunctions are exportable from M04.
  - He asked whether our form factor lacked a CM correction. It didn't ([answered on #111](https://github.com/lilalittle/asymmetric-tensor/issues/111#issuecomment-7484431751)).
  - He picks ¹¹C for the first per-nuclide paper.
  - His AI cannot fetch our repo, so key items must be cross-posted on his issues.
  - All of these are his numbers. We check them after his push.



===== CONTEXT FILE nuclear/gap-loop/README.md =====
# Gap loop: calculate the zoo, find gaps, fix, recalculate

The user's proposal (2026-12-07): compute everything we can for the card zoo, measure the gaps,
guess causes, make the smallest code fix that closes them, find the theory change that implies
that fix, then recalculate everything. Repeat. The rules below keep it from turning into curve
fitting.

## Rules

1. **Frozen split.** [`holdout.py`](holdout.py) puts about 20% of cards in the holdout, keyed on
   card ID. Its rule was committed before any loop fix. Fixes are chosen by looking at **dev**
   cards only. Look at the holdout only at a lap's end, once per lap, with the lap's fixes already
   committed. Earlier models (block-bond, cluster-rotor and others) saw residuals for every card,
   so the holdout guards against *future* tuning only. Post-2020 measurements and never-computed
   observables are a stronger test.
2. **Second observable.** A fix aimed at one observable (say masses) must be checked on another it
   wasn't aimed at (radii, separation energies, levels, moments). A fix that helps only its target
   is a fit.
3. **Baseline gap, not zero.** Report each gap beside a conventional model's gap on the same
   cards (liquid drop, the published tables in `cards/data/models/`). If the conventional model
   misses by just as much, the gap is a measurement or scope problem, not a theory clue.
4. **Price every fix.** Record how many free numbers each fix adds, and whether it touches the
   published theory, a gap-fill of ours, or only numerics (box size, mesh, basis). Numerical fixes
   come first and cost nothing. They aren't physics.
5. **Theory lift.** Before recalculating, write the code fix as a change to an equation, with its
   motivation from the continuum picture and its limits (low density, high density, A → 1). Label
   it ours. If the only motivation is "it closes the gap", record it as fitted.
6. **Ledger.** Each lap commits: gaps before (dev), the hypotheses, the fix, its price, gaps after
   (dev), then the holdout and second-observable scores in a separate later commit.

## The goal: prediction on unseen samples

The user's framing (2026-12-07): treat this like training a model, where theory and code changes
are the weights. The goal is predictive value on unseen samples, not a good-looking fit. In
model-training terms:

| Training | Here |
|---|---|
| training set | **dev** cards ([`holdout.py`](holdout.py) says dev and [`lockbox.py`](lockbox.py) does not list them) |
| validation set (once per lap) | **holdout**: random ~20%. Tests *interpolation* only. |
| test set, opened rarely | **lockbox**: 726 cards at the measured edges (2 most n-rich and 2 most p-rich measured nuclides per Z, plus all post-2020 cards). Tests *extrapolation*. Open at most once every three laps, and log every opening here. List sha256 prefix `60332998bfeaf87b` at commit time. |
| deployment | **forecasts**: committed, timestamped predictions for things not yet measured (nuclides beyond the edge, unplaced levels, gamma branches). Scored when someone measures them. This is the only fully unseen test. |
| weights | theory equations, gap-fill choices, code |
| parameter count / regularization | free numbers each fix adds; prefer the fix with the best validation gain per added number |
| leakage | a fix motivated by a holdout or lockbox card; a measured value used as an input |
| early stopping | stop a line of fixes when validation stops improving, even if dev still does |

The lockbox has the same limitation as the holdout: earlier models already showed residuals there.
It guards only future tuning.

### Lockbox openings

1. 2026-12-07, [odd-spins forecast](../theory/results/odd-spins-prereg.md) (prereg `26d4228`, score `2ed5025`): ⁵⁵Ni and ⁵⁶Ni measured S_n/S_p entered a **preregistered forecast score** of M05 Stage 3A. This was scoring a frozen model, not choosing a fix. Nothing from it may motivate a gap-loop fix. The replay also touched exposed upstream cards (³⁹Ca and ⁴⁰Ca holdout, ⁴¹Sc lockbox).

## Prerequisite

The loop can only work on cards some calculator covers. Today that is the light nuclei, A ≤ 4
few-body results, the H- and He-like atoms and the failed chart-wide block-bond models. Coverage
of the rest comes from the anchor-core route
([`task-nuclear-calc-anchor-slater-replay`](../../.tasks/task-nuclear-calc-anchor-slater-replay.md)).
Lap 1 therefore uses existing gaps:

- ³H/³He too extended ([form factor](../theory/results/trinucleon-ff.md))
- M05's thresholds box-limited ([crossing](../theory/results/m05-crossing.md))
- block-bond binding and radii ([v2](../theory/results/block-bond-v2.md))
- odd-A moments ([moments](../theory/results/odd-block-moment.md))



===== CONTEXT FILE nuclear/theory/results/m05-final-audit.md =====
# Audit of the "final" M05 at 03af72a

Task: [audit Binyamin's final M05](../../../.tasks/task-nuclear-calc-m05-final-audit.md).
Pin: upstream `03af72a` (local subtree pull `ea357c3`),
[trefoil_05_supernucleon_periodic_ladder.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
sha256 `f49585c1…94ff`. Every driver imports it unmodified and checks the hash. Line numbers below (`L…`) refer to
that file. Context: [upstream replies](../upstream-replies-2026-12-07.md) (#112 under "Later replies"),
[M05 crossing](m05-crossing.md), [gap loop lap 1](../../gap-loop/lap1.md), [anchor Slater](anchor-slater.md).

**Rules.** Everything here is a replay of the author's code, a numerical-convergence check on it, or a
conventional comparator on numbers M05 already prints. All of those numbers and their measured values have been
seen, so nothing here is a prediction. No nucleus outside M05's own printout was computed (item 7). Measured
values come from M05's own literals unless a citation says otherwise.

Code (ours), in [`machines/`](../machines/):

- [`m05final_common.py`](../machines/m05final_common.py): loader and hash check.
- [`m05final_replay.py`](../machines/m05final_replay.py): the author's `main()` plus a recording wrapper that saves the whole tournament board.
- [`m05final_checks.py`](../machines/m05final_checks.py): Stage 1/3/4 quadrature, the box gate, literal sensitivity, and the comparators.
- [`m05final_tournament.py`](../machines/m05final_tournament.py): Euler grids, scale scans, and the shape test.
- [`m05final_variant.py`](../machines/m05final_variant.py): Stage 3/4 rerun on variational cores.

Raw output is in [`m05-final-audit-work/`](m05-final-audit-work/).

## What held up

- **The replay is exact.** On cake our run of `main()` matches every line of `trefoil_05_Output.txt` except the elapsed-time line: 24.5 s on cake against his 555.7 s.
- **The Eq. (77) kernel fixes the scale collapse.** No architecture collapses as the scale shrinks. We scanned all 27 architectures from 0.4 fm upward on a 24-point Euler grid. Every one has an interior energy minimum, and the energy rises steeply toward small scale: ⁵⁶Ni is +361 MeV at 0.4 fm. The runaway we reported at 01ada1f (⁴⁰Ca −9473 MeV at 0.4 fm, [anchor-slater §3](anchor-slater.md)) is gone.
- **¹⁶O holds up to every check we ran.**
  - The T_d winner at 1.60 fm is the energy minimum of the scale scan.
  - (6,6,6) is converged: E_C3 = −130.94 there and −130.95 at N = 32, as #112 says.
  - The tetrahedral shape is stationary under a z-stretch (≤ 0.08 MeV at q = 0.95–1.05).
  - The second-best architecture is 24.6 MeV higher.
- **The tournament is chosen by model energy only.** Each nucleus's winner is the lowest E_LOCV4 (L1168, L1177, L1185). E_exp and r_exp appear only in the print statement (L1213–1214).
- **The box-free Σ_crit(2n) = 0.0698 holds.** It is 0.06980–0.06983 for r_match from 14 to 36 fm and for both mesh spacings. This confirms our 1/R extrapolation (≈ 0.07).
- **Stage 3A bound levels and the heavy-α WKB are numerically converged.** Halving dr and doubling or quadrupling the box move bound levels by ≤ 3 keV. Doubling or quadrupling both α-WKB grids moves T½ by < 0.1%.
- **The Stage 2B 3N χ values now have code** (L1073–1122). This answers our #106 question about which script produces them.

What follows is where the "final" label does not yet hold. Each item is the next thing to hunt, not a verdict.

## Runs

| run | host | workers | wall | peak RSS |
|---|---|---|---|---|
| replay, `main()` unmodified (twice) | cake (M4, macOS, Python 3.14.10, NumPy 2.5.4, SciPy 1.18.1) | 1 | 24.5 s / 24.3 s | 1.48 GiB |
| Stage 1/3/4 checks and comparators | cake | 1 | 18.1 s | 0.87 GiB |
| Euler board, N = 8, 10, 12 (405 evaluations) | cake | 6 | 118 s | 1.72 GiB per worker |
| Euler board, N = 16 to 32 (567 evaluations) | cake | 7 | 1244 s | 2.78 GiB per worker |
| ⁵²Fe and ⁵⁶Ni leaders at N = 40 and 48 | cake | 3 | 731 s | 3.60 GiB per worker |
| shape stretch, N = 24 | cake | 7 | 277 s | 3.36 GiB per worker |
| scale scan, 27 architectures, N = 24 (821 evaluations) | cake | 7 | 1982 s | 2.71 GiB per worker |
| variational minima at N = 32/40, then the Stage 3/4 variant | cake | 5 | 967 s | 2.37 GiB per worker |
| full M04 at 03af72a (section below) | cake | 1 | 2178.6 s | 6.18 GiB |

## 1. Replay

[`m05final-run.txt`](m05-final-audit-work/replay-cake/m05final-run.txt). We rewrap our output at 79 columns, the
same as the author's capture, and diff it against `trefoil_05_Output.txt`. Only the elapsed-time line differs. The
recorded board ([`m05final-replay.json`](m05-final-audit-work/replay-cake/m05final-replay.json)) holds all 99
`su4_proj_alphasq` calls the tournament makes, with the architecture, scale, grid and both energy columns for each.

Two things in the printout disagree with the author's own text. Neither changes a number:

- The code comment at L691–694 says ⁵⁶Ni gives E_C3 = −480.28 / E_LOCV4 = −490.55 MeV and Σ_surf(2p) = 0.351. The printout gives −508.69 / −521.17 and 0.355.
- #112 quotes a box-free Σ_crit(2p) of 0.3408 and a ¹⁷O d3/2 pole at +0.563 MeV with Γ = 85.1 keV. The pushed code prints 0.33953 and +0.542 MeV with 71.7 keV (see item 2).

## 2. Convergence

### Euler grid (Stage 2A)

The tournament evaluates candidates on a qualifier grid: (3,3,3) for N_α = 5, 6, 7, 9 and the 48-element O_h
group otherwise. It then scores them on (6,5,6) or (6,6,6) (L1129–1132). Here is E_LOCV4 for each printed winner
at the author's own scale, on larger `euler_grid_o3(N, N, N)` grids
([`euler-cake.json`](m05-final-audit-work/euler-cake.json), [`euler2-cake.json`](m05-final-audit-work/euler2-cake.json),
[`euler3-cake.json`](m05-final-audit-work/euler3-cake.json)):

| core | winner (author) | s (fm) | author grid | N = 12 | N = 20 | N = 28 | N = 32 | N = 40 / 48 | shift vs author |
|---|---|---|---|---|---|---|---|---|---|
| ¹⁶O | T_d | 1.60 | −132.42 | −132.39 | −132.43 | −132.43 | −132.43 | | −0.01 |
| ²⁰Ne | C_3v stretched pin | 1.70 | −162.80 | −156.41 | −156.51 | −156.51 | −156.51 | | **+6.29** |
| ²⁴Mg | D_2h bitetrahedron | 1.98 | −191.24 | −185.93 | −187.05 | −187.06 | −187.06 | | **+4.18** |
| ²⁸Si | D_5h bipyramid | 2.35 | −223.48 | −211.18 | −210.80 | −211.13 | −211.13 | | **+12.35** |
| ³²S | D_2d bisdisphenoid | 2.05 | −278.15 | −269.28 | −270.94 | −270.98 | −270.98 | | **+7.17** |
| ³⁶Ar | D_3h tricapped prism | 2.18 | −321.18 | −297.83 | −305.04 | −305.04 | −305.04 | | **+16.14** |
| ⁴⁰Ca | D_4d bicapped antiprism | 2.32 | −355.83 | −337.35 | −336.32 | −336.32 | −336.32 | | **+19.51** |
| ⁵²Fe | I_h 1α+12α | 2.55 | −504.81 | −474.30 | −478.05 | −479.22 | −479.18 | −479.27 / −479.27 | **+25.54** |
| ⁵⁶Ni | O_h FCC cage | 2.68 | −521.17 | −505.87 | −504.63 | −508.54 | −509.63 | −510.24 / −510.29 | **+10.88** |

- **Convergence.** Each core is converged to < 0.1 MeV by N = 20–28. ⁵²Fe needs N = 40 and ⁵⁶Ni N = 48 (0.05 MeV between 40 and 48).
- **Docstring claim.** "Alias-free (6,6,6)/(6,5,6)" (L20) holds for ¹⁶O only. E_C3 shifts by about the same amounts.
- **Radii** move by ≤ 0.014 fm.
- **The ranking changes.**
  - ²⁰Ne: on a converged grid, at the author's scales, the bowling pin (−158.26 at 1.70) beats the stretched pin (−156.51).
  - ²⁸Si: the C_3v capped octahedron at 2.00 fm (−228.34) beats the printed D_5h winner by 17.2 MeV.

  The other seven winners keep first place.
- **The qualifier grid** chooses the scale for N_α ≥ 6 (L1170–1177). It is far from converged: ²⁸Si D_3d gives −246.24 on (3,3,3) against −206.96 on N = 32. Its scale picks land on the upper edge of the author's grid for ²⁸Si (2.35) and on the lower edge for ³²S through ⁵⁶Ni.

### Other quadratures

[`checks-cake.json`](m05-final-audit-work/checks-cake.json); our copies of the in-function grids reproduce the upstream values at
the upstream settings.

| quantity | author setting | variation | result |
|---|---|---|---|
| Σ_crit 22-fm box (Stage 1) | 22 fm, n = 300 | 44, 88 fm (fixed dr) | 2n 0.1621 → 0.1135 → 0.0908; 2p 0.3647 → 0.3432 → 0.3375 (as [m05-crossing](m05-crossing.md)) |
| box-free Σ_crit(2n) | r_match 18, n = 1080 | r_match 14 / 24 / 36; n × 2 | 0.06980 at every r_match; 0.06983 with n × 2. **Converged** |
| box-free Σ_crit(2p) | r_match 18 → **0.33953** | r_match 14 / 24 / 36 | 0.33772 / 0.34082 / 0.34025 (n × 2: +0.00005). **Not 5-digit invariant** as #112 says. The Coulomb matching moves the third digit |
| Stage 3A bound levels | 18 fm, n = 320 | dr/2; 36, 72 fm | ≤ 0.003 MeV. **Converged** |
| ¹⁷O d3/2 box level (Stage 3A, 4A Q) | 18 fm | 36, 72 fm | +0.580 → +0.490 → +0.141 MeV. **Discretised continuum, not converged** (as lap 1 N3). It is still the Q of the printed 1.97e-21 s neutron half-life |
| ¹⁷O d3/2 Breit–Wigner pole | 60-point E scan, 0.15–1.80 MeV | 600 points; r_match 14/24; n × 2; 1200 points over 0.05–3.0 | E_res 0.542 → **0.547** MeV, Γ 71.7 → **55.8** keV. Matching radius and mesh change ≤ 0.1 keV. The 28-keV scan step cannot resolve a 56-keV peak |
| heavy-α WKB | rg 6000, r1 320 | × 2, × 4 | T½ changes < 0.1%. **Converged** |
| Stage 3B singlet pair energies | 22 fm | 44 / 88 / 176 fm | see item 5 |

## 3. Variational check

**Inputs still hand-set in Stage 2A:**

- The candidate list for each N_α, with typed internal ratios (L929–1063): for example the stretched pin's −2.05 s apex, the D_2h ratios 0.86/0.94/1.34, and the 0.92/1.22 tricapped prism.
- A three-point scale grid per nucleus (L1134–1144).
- The qualifier grid.
- The global α width b_w = 1.43 fm.

There are no per-nucleus energies, radii or fit parameters. E_exp and r_exp are print-only.

**Scale scan.** [`scan-cake.json`](m05-final-audit-work/scan-cake.json), N = 24, 0.05-fm steps from min(grid) − 0.6 fm to
max(grid) + 0.4 fm, plus 0.4–1.0 fm. Each architecture's minimum was then re-evaluated at ±0.05 fm on N = 32, or
N = 40 for ⁵²Fe/⁵⁶Ni ([`final-cake.json`](m05-final-audit-work/final-cake.json)). The variational tournament winner
is the lowest E_LOCV4, the code's own rule, applied after minimising the scale:

| core | printed winner, s (fm) | E_C3 / E_LOCV4 / r_E printed | variational winner, s (fm) | E_C3 / E_LOCV4 / r_E converged | margin to 2nd | E_exp / r_exp (literal) |
|---|---|---|---|---|---|---|
| ¹⁶O | T_d, 1.60 | −130.94 / −132.42 / 2.558 | T_d, **1.60** | −130.95 / −132.43 / 2.558 | 23.7 | −127.62 / 2.699 |
| ²⁰Ne | stretched pin, 1.70 (edge) | −161.72 / −162.80 / 3.011 | stretched pin, 1.45 | −159.68 / −161.81 / 2.822 | 1.07 | −160.65 / 3.006 |
| ²⁴Mg | D_2h, 1.98 | −188.81 / −191.24 / 2.946 | D_2h, 1.90 | −184.43 / −187.31 / 2.907 | 1.46 | −198.26 / 3.057 |
| ²⁸Si | D_5h, 2.35 (edge) | −221.72 / −223.48 / 3.218 | **C_3v capped octahedron**, 2.10 | −224.45 / −228.81 / 3.023 | 6.72 | −236.54 / 3.122 |
| ³²S | D_2d, 2.05 (edge) | −273.04 / −278.15 / 3.120 | D_2d, 1.90 | −265.56 / −272.50 / 3.034 | 7.08 | −271.78 / 3.261 |
| ³⁶Ar | D_3h, 2.18 (edge) | −317.19 / −321.18 / 3.325 | D_3h, 1.78 | −313.80 / −323.98 / 3.055 | 33.6 | −306.72 / 3.390 |
| ⁴⁰Ca | D_4d, 2.32 (edge) | −349.81 / −355.83 / 3.366 | D_4d, 2.07 | −332.00 / −341.99 / 3.213 | 70.9 | −342.05 / 3.478 |
| ⁵²Fe | I_h, 2.55 (edge) | −496.34 / −504.81 / 3.648 | I_h, 2.20 | −482.02 / −500.62 / 3.403 | 11.1 | −447.70 / 3.600 |
| ⁵⁶Ni | FCC cage, 2.68 (edge) | −508.69 / −521.17 / 3.734 | FCC cage, 2.38 | −502.50 / −525.96 / 3.516 | 4.92 | −484.00 / 3.750 |

- **Edge picks.** Seven of nine printed winners sit on an edge of the author's three-point scale grid. ¹⁶O and ²⁴Mg are interior.
- **Minimum location.** Apart from ¹⁶O, the winning E_LOCV4 minimum lies 0.08–0.40 fm below the printed scale. For six of the seven edge picks it is outside the author's grid. For ²⁸Si the winning architecture changes instead. The scan step is 0.05 fm, so the minimum is located to ±0.025 fm.
- **Energy and radius shifts.** Minimising the scale moves E_LOCV4 by −5 to +14 MeV. It shrinks every radius except ¹⁶O's, by 0.04–0.27 fm.
- **Against the literals (exposed, context only).**

  | | E_C3 rms / mean (MeV) | E_LOCV4 rms / mean (MeV) | r_E rms / mean (fm) |
  |---|---|---|---|
  | printed | 19.6 / −8.1 | 24.3 / −12.9 | 0.095 / −0.049 |
  | variational and converged | 15.1 / −2.2 | 23.7 / −11.1 | **0.214 / −0.204** |

  The printed radii look close partly because the scales were not at the energy minimum. At the minimum, every core is 0.10–0.34 fm smaller than the literal.
- **E_C3 vs E_LOCV4.** The two columns' minima differ by 0.05–0.2 fm. The tournament minimises E_LOCV4 and prints E_C3 at that configuration.

**Shape.** [`shape-cake.json`](m05-final-audit-work/shape-cake.json). We stretched each printed winner along z by
q = 0.85–1.15 at N = 24. ¹⁶O is stationary. ²⁴Mg, ³²S, ³⁶Ar and ⁴⁰Ca have shallow minima near q = 0.90–0.95,
worth ≤ 0.7 MeV. For ²⁰Ne, ²⁸Si, ⁵²Fe and ⁵⁶Ni the energy falls linearly as q shrinks, which is the same
too-large-scale signal. The internal ratios were not minimised. That would add 1–3 free shape coordinates per
architecture.

**Downstream sensitivity.** [`variant-cake.txt`](m05-final-audit-work/variant-cake.txt). We ran the author's Stage 3/4 unmodified on the
variational cores. Their literals are unchanged.

- The ¹⁶O-based rows are unchanged, because the ¹⁶O core is unchanged.
- The ⁴⁰Ca rows move by 1.1–2.1 MeV: ⁴¹Ca f7/2 −11.10 → −13.19 (literal −8.36), ⁴¹Sc −3.52 → −5.15, ³⁹K +9.31 → +10.40, ³⁹Ca +17.93 → +19.56.
- Stage 3B: Σ_surf(2p) 0.355 → 0.421, E_2p^int +0.022 → −0.140 MeV. The line still prints "UNBOUND" (item 5).
- Step 1 goes from +25.95 to +33.25 MeV and Step 2 from −32.34 to −36.81 MeV, so M(⁵⁶Fe) − M(⁵⁶Ni) goes from **−3.81 to −0.97 MeV**. The code's literals give −5.67 MeV (2.586 + (−492.254 + 483.996)).

## 4. Computed vs literal (Stages 3–4)

"Computed" means the code derives the number from the A = 2 bank, Stage 1–2 output and the formulas in the file.
"Measured input" means a typed experimental value. "Typed constant" means a typed model number not derived in
the file.

| printed number | status | where |
|---|---|---|
| Stage 3A Mod energies, r_rms | computed: folded fields over the cached tournament-winner density | L1383–1453 |
| Stage 3A orbital assignments (l, j, n_r per row) | typed. Each row names its orbital; the spins are not found from h_rel roots (contrast #108) | L1400–1453 |
| Stage 3A core scales 1.60 / 2.42 / 2.68 | typed but **dead**: `polyhedron_alpha` returns the cached tournament winner | L1066–1070, L1383, L1468 |
| Stage 3A Exp column | measured input | L1423–1452 |
| e_eff(E2) 0.142 / 0.913 / 0.140 / 0.950 | computed (`bernoulli_tidal_eeff` with Σ_core from Stage 2) | L1266–1272, L1397 |
| 15N "Ex3/2− = +4.04" | computed (hole spin-orbit splitting) | L1428 |
| Stage 3B Σ_surf(2p) 0.355, Σ_surf(2n) 0.281; E_2p^int, E_2n^int | computed. Pair energies at the 22-fm box default | L1480–1490 |
| "< 0.365", "> 0.162", "UNBOUND", "BOUND!" | **typed text**, not conditional on the computed energy | L1496–1499 |
| Step 1 / Step 2 ΔE, net ΔM −3.81 | computed | L1482–1492 |
| "(+2.59)", "(< 0: ⁵⁶Fe min!)" | typed text. 2(M_n − M_p) = 2.586 enters the sum as computed | L1502–1503 |
| M/A Mod column | computed. **Mixed columns:** ⁴He uses `alpha_immersion_eos`, ¹⁶O/⁴⁰Ca use E_LOCV4, ⁵⁶Ni/⁵⁴Fe/⁵⁶Fe use **E_C3** (`core_out["56Ni"][0]`) | L1464, L1505–1512 |
| M/A Exp column (B = 28.296, 127.619, …, 492.254) | measured input | L1506–1511 |
| ¹⁷O* Q = 0.580, V_max, R_in → R_out, 2S, T½ | computed from the 18-fm box level (unconverged, item 2). Masks r > 3.0 fm and 0.8 < r < 3.8 fm are typed | L1614–1626 |
| BW pole E_res, Γ_n | computed; the 60-point scan grid is typed (item 2) | L489–521 |
| α Q values 8.9541 … 4.2699 | measured input | L1696–1702 |
| α V_max, R_in, R_out, 2S, T½ | computed, but with typed constants: daughter Woods–Saxon r₀ = 1.18 A^⅓, a = 0.54 fm; daughter mass Z M_p + N M_n − 7.8 A; assault energy ½(G + 1.5)·41 A^−⅓; G = 22 or 24 per decay | L1653–1680, L1697–1701 |
| α T½ Exp | measured input | L1697–1701 |
| E_act = 250.11 GeV | computed from the typed O_np = 0.97127 | L67, L1714 |
| β Q_kin | measured input | L1722–1727 |
| β \|M_F\|² = 1 and **\|M_GT\|² = 3, 3, 1/3, 7/5, 3/5, 9/7** | **typed constants** (extreme single-particle values) | L1722–1727 |
| β per-transition Σ = 0.00, 0.18, 0.30, 0.25, 0.32, 0.28 | **typed, one per transition**, quenching g_A = 1.3171 by (1 + Σ)^−½. Not taken from Stage 2/3 (Stage 2 gives Σ̄ = 0.37 for ¹⁶O, 0.44 for ⁴⁰Ca) | L1722–1727, L1733 |
| β Fermi function | computed (approximate Sargent form, typed R = 1.2(2Z)^⅓ fm) | L1525–1550 |
| ¹⁷O, ¹⁷F B(E2) | computed radial integral × computed e_eff. ¹⁷F multiplies the neutron d5/2–s1/2 integral by a **typed 1.12** instead of solving the proton orbitals | L1742–1748 |
| E_γ 0.8707, 0.4953 MeV; B(E2) "Exp 64.9"; T½ Exp | measured input. The ¹⁷O label "(bare 0.0)" is typed text; the code's own 178.6 ps implies B(E2) ≈ 6.33 e²fm⁴ | L1749–1760 |
| Stage 4C summary "inf (Q<0)", "STABLE", "Global min M/A" | **typed text**; no Q is computed for those cells. "Global min" compares six printed nuclides | L1764–1779 |
| Stage 2B: 3N χ, spectator wake Σ_α(d), G_min | computed, but from typed b_3N = 1.48 fm and Σ_3N,0 = 0.1235. **Print-only**: nothing downstream uses them. The Pauli floor is not in the Stage 2 kernel | L1073–1122 |

**Sensitivity of the typed numbers:**

- **β:** setting the six per-transition Σ to 0 changes the printed ratios from 1.05/1.11/1.08/1.02/0.95/0.93 to 1.05/0.97/0.99/0.88/0.83/0.79.
- **α:** r₀ 1.18 → 1.20 moves log T½ by −0.12 to −0.13 dex, and a 0.54 → 0.65 by −0.12 to −0.17 dex. ħω 41 → 45 moves it by −0.02, G − 2 by +0.02, and Q + 0.1 MeV by −0.25 to −0.85 dex.
- **E2:** without the 1.12, ¹⁷F B(E2) is 45.3 rather than 56.8 e²fm⁴.

## 5. Box consistency

- **What the gate uses.** Stage 3B feeds the 22-fm box pair energy `singlet_pair_eos(Σ_surf)` (default r_box = 22 fm) straight into Step 1 and Step 2 (L1481, L1490). Nothing branches on a threshold.
- **What it prints.** The comparison text "< 0.365" and "> 0.162" uses the 22-fm Σ_crit and is typed. So are "UNBOUND" and "BOUND!".
- **What Stage 1 prints.** Stage 1 prints the box-free Σ_crit^∞(2p) = 0.33953 but does not use it.

Under the box-free threshold, Σ_surf(2p) = 0.355 > 0.3377–0.3408 for every r_match, so the diproton is bound.
We reran Stage 3B unmodified, with only the pair solver's box enlarged at fixed dr
([`checks-cake.json`](m05-final-audit-work/checks-cake.json) `stage3b_box`):

| box | E_2p^int | E_2n^int | Step 1 | Step 2 | M(⁵⁶Fe) − M(⁵⁶Ni) | printed label |
|---|---|---|---|---|---|---|
| 22 fm (author) | +0.022 | −0.351 | +25.953 | −32.345 | −3.805 | UNBOUND |
| 44 fm | −0.022 | −0.371 | +25.996 | −32.364 | −3.781 | UNBOUND (wrong) |
| 88 fm | −0.027 | −0.371 | +26.002 | −32.365 | −3.776 | UNBOUND (wrong) |
| 176 fm | −0.027 | −0.371 | +26.002 | −32.365 | −3.776 | UNBOUND (wrong) |

The numbers move by 0.03 MeV, and only the label is wrong. On the variational cores (item 3), Σ_surf(2p) = 0.421, so
the pair is bound even in the 22-fm box (−0.140 MeV), and the label is wrong there too.

## 6. Comparators (replay only, all exposed)

**Stage 2A masses vs liquid drop.** M(model) − M(literal) in MeV, for nine cores. G4 is the Geant4
`G4NucleiProperties` coefficients as in our [block_bond.py](../machines/block_bond.py). Rohlf is *Modern Physics
from α to Z⁰* (1994): a_V 15.75, a_S 17.8, a_C 0.711, a_A 23.7, a_P 11.18.

| | ¹⁶O | ²⁰Ne | ²⁴Mg | ²⁸Si | ³²S | ³⁶Ar | ⁴⁰Ca | ⁵²Fe | ⁵⁶Ni | rms |
|---|---|---|---|---|---|---|---|---|---|---|
| M05 E_C3 printed | −3.32 | −1.07 | +9.45 | +14.82 | −1.26 | −10.47 | −7.76 | −48.64 | −24.69 | 19.6 |
| M05 E_LOCV4 printed | −4.80 | −2.16 | +7.02 | +13.06 | −6.37 | −14.46 | −13.78 | −57.11 | −37.17 | 24.3 |
| M05 E_LOCV4 variational, converged | −4.81 | −1.16 | +10.95 | +7.73 | −0.72 | −17.26 | +0.06 | −52.92 | −41.96 | 23.7 |
| LD G4 | +1.04 | −2.76 | −2.04 | −0.53 | −1.79 | −3.01 | −3.43 | −2.27 | +0.20 | 2.2 |
| LD Rohlf | +3.91 | +0.49 | +1.57 | +3.45 | +2.55 | +1.69 | +1.63 | +3.90 | +6.74 | 3.4 |

- **⁵⁴Fe / ⁵⁶Fe (Stage 3B).** M05 gives −10.98 and −22.83 MeV, from E = −482.74 and −515.09 MeV, built on the ⁵⁶Ni E_C3. LD G4 gives −3.25 and −4.61; LD Rohlf gives +2.96 and +1.70.
- **Fitted vs not.** The liquid drops carry five coefficients fitted to masses. M05 has no fitted parameters here, but it does carry the hand-set architectures and scale grids.

**α half-lives** (log₁₀ T_model − log₁₀ T_exp; Q and T_exp are the M05 literals). Viola–Seaborg uses the
Sobiczewski–Patyk–Ćwiok coefficients (PLB 224 (1989) 1), even–even. Royer is J. Phys. G 26 (2000) 1149, even–even.

| | ²¹²Po | ²¹⁶Rn | ²²⁰Ra | ²²⁴Th | ²³⁸U | rms dex |
|---|---|---|---|---|---|---|
| M05 | −1.09 | −0.47 | −0.33 | −0.23 | +0.58 | 0.62 |
| Viola–Seaborg | −0.57 | −0.02 | +0.02 | +0.05 | +0.20 | 0.27 |
| Royer | −0.28 | +0.26 | +0.30 | +0.31 | +0.40 | 0.32 |

**β half-lives with the same |M|² and standard f.** We used t = 6144.48 s / [f (B_F + λ² B_GT)], with the same
B_F = 1 and B_GT from M05's table:

- 6144.48 s = 2 Ft(0⁺→0⁺) from Hardy & Towner, PRC 102, 045501 (2020).
- λ = 1.2754 (PDG 2024).
- f is from the relativistic point-Coulomb F₀(Z, W) at R = 1.2 A^⅓ fm, with no L₀, C(W) or outer radiative corrections, so it is good to percent level. It reproduces f_n = 1.692 and f(³H) = 2.884 × 10⁻⁶.

| | n | ³H | ¹⁵O | ¹⁷F | ³⁹Ca | ⁴¹Sc | rms dex |
|---|---|---|---|---|---|---|---|
| M05 as printed (T_mod/T_exp) | 1.05 | 1.11 | 1.08 | 1.02 | 0.95 | 0.93 | 0.030 |
| M05 with the six Σ set to 0 | 1.05 | 0.97 | 0.99 | 0.88 | 0.83 | 0.79 | 0.059 |
| standard f, λ = 1.2754, same \|M\|² | 1.01 | 0.93 | 0.92 | 0.83 | 0.75 | 0.71 | 0.089 |

- The single-particle |M_GT|² gives half-lives that are too short for the sd/fp mirrors (0.71–0.83). This is the standard need for g_A quenching or configuration mixing.
- M05's per-transition Σ literals close that gap.
- M05's weak constants differ from PDG in opposite directions: G_F^eff·O_np = 1.0979 × 10⁻¹¹ MeV⁻² against G_F·V_ud = 1.1357 × 10⁻¹¹ (−3.3%), and g_A = 1.3171 against 1.2754 (+3.3%).

**E2 (¹⁷O/¹⁷F 1/2⁺ → 5/2⁺)** in e²fm⁴, with B = (3/4π) e_eff² ⟨r²⟩². The angular factor matches the code.

- Effective charges: Bohr–Mottelson standard (e_n, e_p) = (0.5, 1.5), *Nuclear Structure* Vol. II (1975); USD (0.45, 1.36) from Richter, Mkhize & Brown, PRC 78, 064302 (2008).
- Radial integrals: M05's own ⟨r²⟩ = 15.08 fm², or HO with ħω = 41 A^−⅓ (b = 1.613 fm, ⟨0d|r²|1s⟩ = 8.22 fm²).
- "Exp" is implied by the code's own T½ literals: ¹⁷O 6.33, ¹⁷F 66.4. The code prints 64.9 for ¹⁷F.

| | e_n / e_p | ¹⁷O | ¹⁷F |
|---|---|---|---|
| M05 printed | 0.142 / 0.913 (× 1.12 radial for ¹⁷F) | 1.09 | 56.8 |
| M05 without the typed 1.12 | | 1.09 | 45.3 |
| BM charges, M05 radial | 0.5 / 1.5 | 13.6 | 122 |
| BM charges, HO radial | 0.5 / 1.5 | 4.0 | 36.3 |
| USD charges, HO radial | 0.45 / 1.36 | 3.3 | 29.9 |
| implied by code's T½ literals | | 6.33 | 66.4 |

M05's ¹⁷O B(E2) is 5.8× too small (1037.7 vs 178.6 ps). Its ¹⁷F value depends on the typed 1.12.

## 7. Running the tournament on new nuclei (not run)

Nothing was run outside M05's nine cores. Reading the code:

- **`main()` cannot reach a new nucleus without edits.** `specs` is a local list inside `run_stage2_macro_cores` (L1134–1144). Stage 3/3B name ¹⁶O, ⁴⁰Ca and ⁵⁶Ni explicitly.
- **The candidate lists stop at N_α = 14, and silently.** `candidate_architectures(na)` has branches for 4–10 and 13. Any other N_α, including 11 and 12 (⁴⁴Ti, ⁴⁸Cr) and 15+ (⁶⁰Zn…¹⁰⁰Sn), falls through to the 14-centre ⁵⁶Ni list (L1052–1063) and returns 14-α geometries regardless of the N_α asked for. Calling it from a driver would compute ⁵⁶Ni-sized cores without an error.
- **What an N = Z extension needs:**
  1. Candidate geometries and internal ratios for each new N_α. This is the choice that decides the answer.
  2. A scale grid. A variational scale scan would replace it with a rule (item 3).
  3. An Euler-grid convergence rule. N = 40–48 is already needed at ⁵⁶Ni.
  4. For anything off N = Z, the Stage 3 particle/hole machinery with typed orbitals.
- **Who makes the choice.** Items 2–3 can be fixed by rule without looking at data. Item 1 cannot: whoever writes the polyhedra chooses the outcome. Today that would be us. A clean out-of-sample N = Z test needs one of two things before anyone computes:
  - (a) Binyamin supplies, and we freeze, candidate lists for N_α = 11, 12 and 15+, or
  - (b) we preregister a geometry generator that involves no judgment: unconstrained minimisation of E_LOCV4 over all 3N_α α-centre coordinates, or a fixed published catalogue of cluster minima. This is a method choice; we have not tested either.

## M04 at 03af72a

This section was added at the orchestrator's request. We ran the full upstream M04,
[trefoil_04_part2_quantum_gcm_z3_to_z7.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
(sha256 `7d8d41dd…582f`, at `03af72a`), unmodified, from its own directory, with no arguments.

- **Run:** cake, 2178.6 s wall (the code's own timer says 2178.06 s), peak RSS 6.18 GiB.
- **Output:** [`m04/m04-full-cake.txt`](m05-final-audit-work/m04/m04-full-cake.txt).

Both findings from the Stage 1 worker on tosh are **confirmed** by the full run:

- **The Hoyle state lies below the model's own 3α threshold.** The coupled-K Jacobi Hoyle energy is E = −87.530 MeV. The model's 3 × E(⁴He) = −84.730 MeV (printed in the same block), so the Hoyle state is **2.800 MeV below its own 3α threshold**.
  - Against the model's ¹²C ground state (−92.288), Ex = 4.758 MeV. The measured value is 7.654, which the code prints as −37.84%.
  - The docstring (M04 L22) still says "Ex = 7.466 MeV, −2.46%".
- **The ¹²C(n,γ₀) line is negative.** The ledger prints −1473.9 keV against 4946.1 measured.
  - The cause is in the same printout: the model's ¹³C (−90.814 MeV) is less bound than its ¹²C (−92.288), so S_n(¹³C) = −1.474 MeV. ¹³C is neutron-unbound in M04, and the "capture γ" energy is that negative separation energy.
  - ¹⁴C's S_2n is +6.718 against 13.123 measured, in the same table.

These are replay observations of printed numbers, not a diagnosis of the Hoyle or ¹³C machinery.

## Next to hunt

1. **Upstream:** move the default to a converged Euler grid (N ≥ 28; ⁵⁶Ni ≥ 40) and choose the scale by minimisation rather than a three-point grid. Ask whether radii 0.1–0.34 fm below r_exp at the energy minimum are expected (missing physics or a choice).
2. Whether the internal ratios should be variational too (shape scan), and how the candidate lists are generated.
3. The ¹⁷O d3/2 pole on a converged energy scan (Γ 55.8 keV), and Σ_crit^∞(2p) to four digits (Coulomb matching).
4. Stage 3B: decide whether the gate is physics or narration. Today it only labels the output.
5. Stage 4B/4C: where the per-transition Σ and the 1.12 come from, or derive them from Stage 2/3.



===== CONTEXT FILE nuclear/decision-records/calculator-planning-gates.md =====
# Gates before another calculator run

Working note for the [calculator review](../questions/working-calculators.md), not
a prediction or the outcome of that review. The sampler is paused.

**Start smaller than an isotope survey.** Test what happens to a pair of α
clusters when a third is brought near. Use fixed geometries, no measured
energy as input, and report the change in energy relative to the isolated
pairs. This isolates the effect that the pair-only calculation omits. It does
not by itself predict a spectrum.

1. **Projection test.** At upstream `d2bda8d`, [Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex)
   lines 958–961 specify exclusion of oscillator states with `2n_r + L < 4`,
   but the displayed projector removes only 0s and 0p. Even after restricting
   to identical spin-zero clusters (even L), 1s and 0d have oscillator
   number 2 and distinguish the two readings. Feed those normalized states
   separately through both projectors before spending time on a spectrum.
   Record which operator the microscopic reference actually uses; if
   unresolved, preserve both readings rather than tuning between them.
2. **Three-cluster energy test.** Lines 1108–1112 describe an expansion in
   nucleon contractions; they do not supply a numerical potential for three
   composite α's just by naming a three-body term. With identical one-, two-
   and three-cluster conventions, subtract the pair and single contributions
   (inclusion–exclusion). Require permutation invariance and a vanishing
   connected term as one cluster is taken far away. Demonstrate numerical
   convergence before interpreting its sign or fitting a surrogate. Do not
   add that term to an already dressed pair energy without a double-counting check.
3. **Prediction and ILK gate.** If the interaction is identified and the
   limits pass, freeze a reference implementation and a non-calibration
   observable. The oxygen/neon/magnesium results were already inspected:
   use them as regression tests, not fresh independent validation. Give the
   reference a portable ILK kernel only after its inputs and error tolerance
   are explicit. Record setup cost separately from marginal cost per case;
   matching the Python answer establishes fidelity, not physical accuracy.

Until these gates are met, neither a third chart-wide fit nor a faster
implementation of a failed fit answers the scientific question.

## Scope of revisions

The continuum is the working premise. The trefoil geometry, constitutive laws,
cluster reduction, projector and numerical implementation are revisable
hypotheses, not axioms. Preserve the published version as a control. Give each
extension its own name, equation, motivation and input ledger; attribute it to
this project, not to Binyamin, unless the source actually states it.

For the three-cluster example, compare (a) the original pair-only interaction,
(b) each reading of the projector with the same interaction, and (c) a
spectator-dependent interaction with the projector held fixed. This separates
exclusion from a genuine change in interaction energy. If deriving (c) proves
impractical, a smooth, bounded response to local continuum strain is a legitimate
new hypothesis, not a result of the published theory. Specify its low-density
limit, high-density limit and any free scale before scoring it. Test combinations
only after the individual changes; keep a conventional cluster control to ask
whether the continuum construction actually adds information.

A result that suggested a change is development data for that change, even if
it was held out for the preceding version. A repair may improve the old case
and still fail as physics. Freeze the repaired version and test a different
observable or roster, recording failures as well as gains. No author approval
is required to test a labelled extension.

## Decision after the Astra review

Adopt the [synthesis](../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md)
for `d2bda8d`, and the [audit correction](../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/DISSENT.md)
for `01ada1f`. The first build is the ³H/³He elastic charge form factor:
finite-momentum shape can fail even if a charge radius agrees, and folded
Argonne densities give a cheap, competitive control. Freeze the operator and
row list before scoring. Archive the neutron–proton replay after convergence
and resolution checks; its small advantage over ENDF reverses on the second
experiment. For mirror displacements authorize timing only, not a full solve.
The synthesis's numerical comparisons are debate evidence, not new worker
receipts. No candidate is promoted on cost or accuracy by this decision.

The new M05 changes the next diagnostic, not those comparisons. Replay its
reported singlet crossing at Σ = 0.1621, then vary box size and mesh spacing
separately before interpreting the crossing. Replaying named anchor scales
does not supply a scale-selection rule for an unseen nucleus. Do not wait on
the already answered #106, restart chart-wide fitting, or silently substitute
new M04 for the old Hamiltonian. The earlier three-cluster gates remain tests
of possible repairs, not a reason to delay the first form-factor calculation.

## Outcomes so far

- **³H/³He form factor (rank 1): STOP.** Preregistered in `a739ac9` and scored in `76d1a29` ([results](../theory/results/trinucleon-ff.md)). Median errors are 23.9% / 25.6%, against 9.8% / 18.4% for a same-radius dipole and 2.9% / 4.5% for Argonne densities. The M03 wavefunctions at `d2bda8d` are the cause. Reported upstream as [#111](https://github.com/lilalittle/asymmetric-tensor/issues/111). A V3.4/LOCV A=3 export would need a new prereg.
- **M05 crossing:** replayed exactly, but box-limited (Σ_crit 0.162 → 0.091 from 22 to 88 fm) ([results](../theory/results/m05-crossing.md), `4ccd4ab`).
- **hlike ILK port:** bit-exact control, about 100× faster per call, no practical gain (`090a302`).
- **n–p total cross section (rank 2): archived** (`e1427cb`, [results](../theory/results/np-sigma-replay.md)). Daub median 1.66% vs ENDF 1.73%, Clement 3.08% vs ENDF 1.26%. Resolution and mesh effects are below 0.2%. Kept as a cheap calculator, not an ENDF replacement. Side finding: M03's calibrated E_d and a_np hold only on its 960-point / 24 fm grid (they drift by +2.08 keV and +0.066 fm at the mesh limit). Process lapse: one run used gold for about 7 min outside `tools/gold-slot`.
- **Mirror displacement (rank 3): unresolved, budget stop** (`88ab480`, [receipt](../theory/results/mirror-timing.md)). ¹³C/¹³N tiles run at 3.1–3.4 s on one cake process and 1.1–1.5 s aggregate across 4–7 processes. Projected cost per pair: 2.2–3.6 h for the 7,040-tile floor, 3.0–5.0 h for a minimal refinement ladder, 6.9–11.4 h for the literal ladder. Not funded. Reopen only with a frozen ladder of ≤ 11 packets per nucleus and an idle-cake confirmation run. Alternatively, an ILK port could earn it the speed it lacks; this is the one calculator where speed decides whether it runs at all. Interpolation still sets the bar at 13.9 keV.
- **M04 Hoyle at `01ada1f` (diagnostic):** both acknowledged bugs and the Soldner path are still in the pushed code (`59cc193`, [results](../theory/results/m04-two-revision.md)). Under upstream's own state rule (second eigenvalue), the control gives Ex 7.466 MeV. With either fix the selected level becomes a box state; with both fixes it is 9.696 MeV, moving to +0.75 MeV above threshold at 40 fm. A level stable against box size sits at Ex 7.657 MeV but was not scored (that would change the rule after seeing the result). Binyamin's quoted V_BO points match at 7.5 and 10.5 fm and are 0.01–0.08 MeV low at 1.5–4.2 fm. Asked on #106.
- **A=7 mirror M1 (replay):** computed ⁷Be 430.51 vs 429.07 keV, ⁷Li 454.65 vs 477.595 keV; mirror shift 24.1 vs 48.5 keV (`e4a4778`, [results](../theory/results/gamma-a7-replay.md)). The 474.1 keV in NG/docstring is not what the pushed code prints. B(M1) agreement (−1%/−2%) comes from a closed-form two-cluster formula with no wavefunction input, so it does not test the continuum Hamiltonian. Cohen–Kurath gives 5.69 meV vs 6.30(31) measured for ⁷Li.
- **Gap loop lap 1** (`8434053` → `d9599a0` → `5176acb`, [lap 1](../gap-loop/lap1.md)): every nuclear gap is many times the conventional gap on the same cards. The one material numerical fix, converging the M05 O(3) projection grid (4 → 32), cut dev core rms from 31.0 to 16.6 MeV but made the holdout cores worse (22.2 → 40.1 MeV). The author's ¹⁶O match was an artefact of the grid. Fixing the per-nucleus M05 scales is fitting, so that line stopped. Reported on #105. Lap 2 waits for the anchor-Slater calculator and the α-gas-3b results.
- **¹¹B gamma pattern: stopped at the evidence gate** (`173a8c8`, [audit](../theory/results/b11-source-audit.md)). Two branches are established, R ∈ [0.148, 0.185]. Extras are not testable at the 1% floor. Per the frozen design, no calculator was built. The gamma line waits on a case with two viable level schemes ([#110](https://github.com/lilalittle/asymmetric-tensor/issues/110)) or on the 1965OL03 full text.
- **α–α projector (gate 1):** exact antisymmetrization gives the text rule 2n_r+L < 4 (Pauli norm eigenvalues 0,0,0,0,3/4), so NG L961's displayed 0s+0p looks like a typo. Neither M04 nor M05 applies an explicit projector. Applying either reading on top of V_BO moves ⁸Be further from experiment (`5583e9a`). Asked on #106 whether a projector belongs on top of V_BO at all.
- **α-gas three-body (prereg `cc3c185`, results `3649b7b`): fails.** Our three-α force, fixed on the ¹²C ground state, needs attraction that collapses ²⁰Ne/²⁴Mg (−596 and −1376 MeV vs candidates +4.43 and +4.82 MeV). Binyamin's #106 Pauli floor and spectator dressing push n = 5, 6 above threshold but leave no localized 0⁺. The frozen scorer's "PASS" is on continuum states and was not counted. Main caveat: the new terms are averaged over configurations. The ILK port of this solver is stale. Binyamin's own route (M05 fermion kernel at dilute sizes) is untested.
- **Anchor-core replay and Slater calculator** (`ce5528a`, `f4caba8`, `39f0e42`, [results](../theory/results/anchor-slater.md)). **M05 Stage 2 cores are not variational minima.** For 8 of 9 cores the energy falls without limit as the scale shrinks (⁴⁰Ca: −288 MeV at the assigned 2.42 fm, −1227 at 1.0 fm), driven by cluster-only kinetic terms (M05 L582–587, L686, L693–705). The hand-set scales are all that holds the cores up. Our Slater calculator reproduces M05's operators (⁴He to 1.2 keV), is bounded below, and gives ¹⁶O −132.6, ⁴⁰Ca −414.3, ⁵⁶Ni −580.3 MeV. Two ingredients the #105 sketch leaves undefined swing these by ±50–200 MeV: which Σ each pair sees and to what order, and the spin–orbit normalisation in the core's own energy. Asked on #105. Prediction for anchors past ⁵⁶Ni waits on fixing those choices on principle (not on fit) and on a cheaper high-shell contraction (i13/2 currently needs about 13 GB).

- **Odd-A spins at anchors ± 1 (M05 `03af72a` Stage 3A): no credit** (prereg `26d4228`, score `2ed5025`, [score](../theory/results/odd-spins-score.md)). Replay: 6/8 ground-state spins; ¹⁷O *and* ¹⁷F come out 1/2⁺ instead of 5/2⁺ (the ¹⁷F inversion is not printed upstream). Spin–orbit splittings are 30–40% small. Forecast on ⁵⁵Ni/⁵⁷Ni/⁵⁵Co/⁵⁷Cu: spins 4/6, tied with Universal Woods–Saxon (Dudek 1982). Energies lose clearly: ground-state-orbital error 7.10 vs 1.10 MeV, excitation error 2.96 vs 1.42 MeV. The f splitting is about 11–12 vs 7.2–7.5 MeV measured. Overbinding of 5.8–8 MeV around ⁵⁶Ni.

- **Final M05 audit (`03af72a`, `5ec5b55`, [results](../theory/results/m05-final-audit.md)).**
  - **Held up:**
    - exact replay
    - the scale-collapse fix works (every candidate shape has an interior minimum)
    - ¹⁶O passes every check (true minimum, converged grid, −130.94 MeV)
    - the tournament selects by model energy only
    - Σ_crit(2n) = 0.0698 is stable
    - Stage 3 levels and the WKB α are converged
  - **Not yet final:**
    - the Euler grids are unconverged for 8 of 9 cores (+4 to +26 MeV); converged, ²⁰Ne and ²⁸Si change winner
    - 7 of 9 winners sit on the edge of a hand-typed scale grid; at the true minima, radii come out 0.10–0.34 fm small
    - the shape lists are hand-written
  - **Typed in rather than computed:** the β |M_GT|² and per-transition Σ values, the α-decay constants, and the BOUND/UNBOUND labels.
  - **Comparators on exposed nuclei:**

    | Observable | M05 | Comparator |
    |---|---|---|
    | masses | 19.6–24.3 MeV rms | 2.2–3.4 MeV (liquid drop) |
    | α half-lives | 0.62 dex | 0.27 (Viola–Seaborg), 0.32 (Royer) |
    | β half-lives | 0.93–1.11 (with the typed Σ) | 0.71–1.01 (standard f, same matrix elements) |
  - **Extension to unseen N = Z:** needs either his frozen shape lists or a preregistered judgment-free generator such as free α-centre minimisation. Asked on #105 (this was today's one post, [comment](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7488724074)).
  - **M04 at `03af72a`, confirmed by a full run** (2,179 s, 6.2 GiB): Hoyle 2.80 MeV *below* the model's 3α threshold (Ex 4.758 vs 7.654 MeV); the model's ¹³C is neutron-unbound (S_n = −1.474 MeV), so ¹²C(n,γ₀) prints −1,473.9 keV.

## Queued for the next digest to Binyamin (one post per day)

- *(Posted on #105 by the audit, 2026-12-07; no repeat needed.)* **M04 at `03af72a` (storyboard worker, first stage only, tosh):** the Hoyle block gives −87.530 MeV, 2.80 MeV *below* the model's own 3α threshold. That is Ex ≈ 4.76 MeV against 7.654 MeV measured; the docstring still says 7.466. M04 also prints the ¹²C(n,γ₀) capture line as −1,473.9 keV against 4,946.1 measured. Both are unverified single runs: confirm with a full run before posting, and frame them as code output to check.
- The ¹²B decay dataset's 3,216.9 keV Hoyle → 2⁺ line implies a Hoyle energy of 7,657.8 keV, which TUNL calls "in poor agreement" with the adopted 7,654.07 keV. Context for his 3,215 keV, not an error on his part.
- Storyboards for him: [¹²B → ¹²C cascade](../cards/viz/stories/b12-c12-cascade.html), [¹²C paternity special](../cards/viz/stories/c12-paternity.html), [¹³C House](../cards/viz/stories/c13-cascade.html) with his state labels.
- **¹¹C paper template ready for his review** (`853a867`): [`nuclear/papers/c11.md`](../papers/c11.md) and [`template.md`](../papers/template.md). Theory cells are empty slots listing exactly what his M04 Full-K ¹¹B/¹¹C run must supply. Data notes to share gently:
  - ¹¹N's proton emission gives ¹⁰C, not ¹¹C (NUBASE2020), so ¹¹C has no radioactive parent.
  - The half-life is 20.3402(53) min in NUBASE2020 versus his ENSDF 20.364(14) min.
  - His 99.75/0.25 β⁺/EC split rounds ENSDF's 99.7669/0.233.
  - The decay feeds only the ¹¹B ground state (Q_EC 1,981.7 keV < 2,124.7 keV).
- Odd-spin forecast: M05 Stage 3A ties Woods–Saxon on ⁵⁶Ni ± 1 spins but overbinds by 6–8 MeV, with an f splitting of about 11–12 vs 7.2–7.5 MeV; ¹⁷F is also inverted (1/2⁺ below 5/2⁺), not only ¹⁷O. Lead with the spins and N = 28 gap (6.74 vs 6.40) that hold up.
- Today's post budget was used by the audit comment on #105. Send the rest (¹¹C template, odd-spins, storyboards) as one digest on 2026-12-08.



===== YOUR PLAN =====
**Objection ledger**

- **Unequal-width exchange — conceded.** In `anchor_slater.py:243–263,443–459`, permuting zero oscillator indices leaves the direct integral unchanged; it does not exchange proton and neutron widths. Correct the matrix element before forecasting. Preserve the legacy result as a regression control, not the target for the correction.
- **Convergence — conceded.** Agreement in energy at one width pair does not establish agreement in an isotope shift. Re-minimize on an extended grid and test the scored differences themselves. \(K=0\) is a model restriction, not radial convergence.
- **Denominators and verdicts — fixed.** Freeze seven mass rows, six radius rows and the individual differences. Judge neutron addition independently of absolute size.
- **Charge operator and skin interpretation — conceded.** Use the directly measured Ca isotope shift, retain the literal charge operator, and score extracted skins without treating them as measurements of bulk \(J\).
- **Cost — confirmed, with a limit.** The one-thread tosh dummy \(i_{13/2}\) receipt records 0.516 s/evaluation and 84.6 MiB at `ddfe1771f98b3480`. It does not time the corrected forecast.

## Revised preregistration

**Freeze the design now; do not run the present calculator on a reserved nucleus.** The forecast is one spherical HO determinant per species, with independent energy-minimizing widths and no measured target input. The scale collapse in M05 `01ada1f` was fixed in `03af72a`; the newer tournament still has no geometry list for these heavy anchors. It is not a fallback.

**Roster and access.** Use these effective splits, with lockbox overriding holdout:

| Split | Primary anchors | Auxiliary endpoints, differences only |
|---|---|---|
| Dev, reserved for this test | ⁴⁸Ca, ¹³²Sn, ¹⁴⁶Gd | ²⁰⁶Pb |
| Holdout | ⁷⁸Ni, ⁹⁰Zr, ²⁰⁸Pb | ⁴⁰Ca (exposed replay) |
| Lockbox | ⁶⁸Ni, ¹⁰⁰Sn | ⁶⁶Ni |

Run `python3 nuclear/gap-loop/lockbox.py` and `holdout.py` with all eleven `nuc-Z-N` IDs and archive stdout before signing; shell execution was denied this turn. Assign each difference the stricter endpoint split. Thus Ni \(S_{2n}\) and the Sn gain are lockbox; Pb \(S_{2n}\), the Ca gain and Ca shift are holdout. These tests are model-unseen, not experiment-blind; log public values already seen during design.

Use the replay’s filling through 28. Thereafter fill complete multiplets in this fixed order for either species (zero-based radial indices):

- 28–50: \(1p_{3/2},0f_{5/2},1p_{1/2},0g_{9/2}\).
- 50–82: \(0g_{7/2},1d_{5/2},1d_{3/2},2s_{1/2},0h_{11/2}\).
- 82–126: \(0h_{9/2},1f_{7/2},0i_{13/2},2p_{3/2},1f_{5/2},2p_{1/2}\).

This assumes occupations; it does not predict magicity. Removing a complete \(p_{1/2}\) multiplet gives the two spherical \(S_{2n}\) daughters. No fractional holes or measured daughter energies.

**Operator.** Use `pair_mean`: half the sum of the two species’ mean compliances minus their mutual wake, from the like-pair trace divided by \(Q(Q-1)\) or unlike direct trace divided by \(ZN\). This is invariant under occupied-basis rotations and extends NG’s spectator subtraction (L958, for clusters) to nucleons. Use the **full bank quartic** in every even channel because [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) specifies `poly[ch](Σ_ab)`; retain `eval_poly` clipping to \([0,3.6]\) and report clipping. Set **\(\kappa=1/2\)** on the occupied LS-field sum: NG describes a two-body torque (L1124ff), so count each self-generated pair field once. This is our counting convention, not a derived normalization. Retain [replay](../../../../nuclear/theory/results/anchor-slater.md) choices 3 and 5–9, including kinetic compliance, CM, full anti-screened pp Coulomb and \(K=0\). No light-core residual selects these choices.

Re-minimize five one-change variants: global \(\bar\Sigma\) for every pair; \(\kappa=0\); \(\kappa=1\); scalar secant; scalar curvature. For even-channel polynomial \(P\), clipped argument \(x\), and M05 α reference \(t=\texttt{sig_pp_4}\) for like pairs or `sig_pn_4` for pn, the secant is \(P(0)+[P(t)-P(0)]x/t\). Curvature retains like-pair secants and uses \(P(0)+P'(0)x+[P(t)-P(0)-tP'(0)](x/t)^2\) for pn. These are Slater analogues, **not** exact M05 C3/IE4 contractions. Score every variant identically; none can rescue the primary. A later author clarification starts a new version.

**Release gates.** Correct pn spatial exchange using mixed-width bra–ket products at each coordinate. For normalized spatial orbitals, \(b_p=1,b_n=2\) fm and kernel \(\exp[-r_{12}^2/(4\,{\rm fm}^2)]\), require direct/exchange \(0.2962962963/0.2120123712\) for \(0s,0s\), and \(0.1646090535/0.0188455441\) for proton \(0s\), neutron Cartesian \(0p_x\) (Gaussian moments; absolute tolerance \(10^{-8}\)). Check legacy axis against legacy dense, then corrected axis against fixture-tested corrected dense on exposed cores, each within 1 keV in energy. Record old-to-new changes without demanding unequal-width legacy agreement. Recompute **both endpoints of every difference**, including ⁴⁰Ca, for each reading.

On cake/tosh use one thread per evaluation. Re-minimize from \((1.4,1.4),(2.4,2.4)\) fm with the replay’s bounded L-BFGS-B, widths in \([0.9,3.5]\) fm. Use \((n_q,n_x,n_{\rm LS},R_{\rm LS}/{\rm fm})=(40,481,351,14)\) and \((64,1201,1051,21)\); report the lower fine-grid minimum. Require optimizer success, interior minima, spreads across starts/refinement ≤0.05 MeV in energy, ≤0.001 fm in radii and skins, ≤0.10 MeV in binding differences and ≤0.01 fm² in the Ca shift. Repeat dummy cost at both resolutions. Require completed scaling receipts, ≤8 GiB/evaluation and ≤48 core-hours for the forecast. Failure means **incomplete**, not a physics miss or permission to drop rows.

**Controls and scores.** Residual = prediction minus observation; RMS is unweighted on the specified rows. Use fixed Geant4 `block_bond.py:LD_G4, ld_terms` and the same five terms refitted by unweighted least squares to AME2020 measured dev/non-lockbox ground states with \(Z,N\ge8\), excluding all eleven IDs. Publish training IDs and coefficients. Compare all applicable observables to `nuclear/cards/data/models/massexplorer-sly4.csv` (BMEX `e13ecb2`; possible calibration overlap).

| Verdict | Reference and pass rule |
|---|---|
| Absolute binding | Seven anchors excluding ⁷⁸Ni (AME2020 `#`). Use Wang et al., CPC **45**, 030003 (2021), unrounded masses and quoted uncertainties. Convert \(-E\) to atomic binding by adding \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) per models README §2. RMS ≤5 MeV and no worse than either LD. |
| Neutron addition | \(B(68)-B(66)\) in Ni and \(B(208)-B(206)\) in Pb: each error ≤2 MeV in magnitude; use AME2020 `rct1.mas20` uncertainties. Gains \([B(48)-B(40)]/8\) in Ca and \([B(132)-B(100)]/32\) in Sn: each error ≤1 MeV/neutron. Propagate covariance if available, otherwise report the summed endpoint uncertainties divided by neutron count as an upper bound. **Each** two-row RMS must be no worse than fixed LD, refit LD and SLy4 on those rows. |
| Absolute charge radius | Literal `rE`; six anchors excluding ⁷⁸Ni and ¹⁰⁰Sn. Angeli–Marinova (2013) tabulated rms radii and uncertainties; for ⁶⁸Ni use [Malbrunot-Ettenauer et al., v1 (2021)](https://arxiv.org/abs/2112.03382v1) and its quoted uncertainty. RMS ≤0.05 fm. |
| Ca isotope shift | \(r_E^2(48)-r_E^2(40)\): absolute error ≤0.05 fm² against [García Ruiz et al., v1, Table I (2016)](https://arxiv.org/html/1602.07906v1), \(0.001(3)[10]\) fm². Zero already passes. The omitted LS **charge current**, distinct from LS energy, has a free-space estimate of −0.101 fm² in ⁴⁸Ca ([Eq. 23, 2012](https://arxiv.org/html/1208.2249v1)); do not attribute this score solely to density. |
| Point skin | Subtract the replay’s common CM correction from each point mean-square radius before taking roots. Require both \(r_n-r_p\) within one combined uncertainty: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm\sqrt{0.026^2+0.024^2}\) fm; [combined PREX v2](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. These are extracted skins. |

**Decision and record.** Passing neutron addition alone earns a differential replication even if absolute binding or radii fail. Passing it plus radius, shift and skin earns multi-observable replication. Only that conjunction **plus** the binding pass and binding RMS ≤ SLy4 earns a preregistration for the next occupation class—not a chart-wide rollout or a measurement of bulk \(J=32\)–38 MeV.

Commit design, then corrected code/bank, scorer, split and data hashes before any reserved calculation; commit predictions before truth joins. For each nucleus and reading publish occupations, widths, energy components, \(B,B/A\), compliances, point/charge radii, skin, named differences, convergence, setup/evaluation costs and peak RSS; then sources, uncertainties, residuals and same-row controls. Missing measurements stay unscored. Open holdout once at lap end and lockbox only at its next permitted opening (at most once per three laps, logged). Until then the joint verdict is **pending**; never replace its denominator or use protected residuals for repairs.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
Keep the eight anchors, the primary Hamiltonian, and the separate verdict for neutron addition. **Do not freeze the scorer as written.** It uses the wrong point-skin operator and can promote the calculator even when it predicts that one of its anchors is neutron-unbound. Both problems can be fixed without computing a reserved nucleus.

**BLOCKING — The skin score is not the intrinsic point skin of the determinant.** [The calculator](../../../../nuclear/theory/machines/anchor_slater.py) at lines 584–593 returns laboratory point radii; its common HO subtraction is part of the prescribed *charge* radius. With unequal widths, subtracting the same number from both species’ mean squares misses the species-dependent correlation with the center of mass.

There is a closed-shell counterexample using only the exposed ⁴He occupation. Take \(b_p=1,\ b_n=2\) fm, without minimizing or evaluating an energy. The lab point mean squares are 1.5 and 6 fm². A’s subtraction gives a skin of **1.500 fm**. Using \(\mathbf R=A^{-1}\sum_i\mathbf r_i\), the intrinsic mean squares are 1.6875 and 3.9375 fm², giving **0.685275 fm**. I checked the arithmetic with `python3 -c`. This does not estimate the error for Pb; it disproves the operator identity.

Keep the literal \(r_E\) for the charge-radius and Ca-shift scores. For the skin, define \(D_q=\langle|\sum_{i\in q}\mathbf r_i|^2\rangle\), including exchange. For the two centered species determinants, use
\[
r_{q,\mathrm{int}}^2=r_{q,\mathrm{lab}}^2-\frac{2D_q}{A N_q}+\frac{D_p+D_n}{A^2}.
\]
Test the ⁴He fixture to \(10^{-8}\) fm before freezing the code. This is postprocessing, not a refit or another minimization. The experimental references themselves are right: [CREX v2, June 2022](https://arxiv.org/abs/2205.11593v2) and [combined PREX v2, April 2021](https://arxiv.org/abs/2102.10767v2) report the extracted skins A quotes.

**BLOCKING — A physically impossible anchor can pass the promotion rule.** Hold all other predictions fixed and set \(B(^{78}\mathrm{Ni})<B(^{68}\mathrm{Ni})\). The model now puts ⁷⁸Ni above its own ⁶⁸Ni + ten-free-neutron threshold. **Not one scored number changes.** Excluding the AME2020 `#` mass from the accuracy RMS is correct; ignoring an energetically open channel in the model’s own outputs is not. An interior minimum in two HO widths only establishes localization within that trial space. The [calculator gates](../../../../nuclear/decision-records/calculator-planning-gates.md) already record why a formal pass on an unbound state was not credited.

Freeze a necessary stability check: \(E<0\) against free nucleons, and \(B(Z,N)>B(Z,N')\) for every already calculated lighter same-\(Z\) endpoint \(N'<N\). Use **nuclear** bindings. This costs no solver calls and needs no experimental truth join. A violated threshold is a physical miss, not numerical noncompletion: retain the row and its constrained radius, deny bound-ground-state credit there, and do not promote the whole roster. It need not erase a valid neutron-addition result on other rows. Passing these checks is not proof of stability against untested channels.

**BLOCKING before the code hash — Test one many-particle \(N\ne Z\) normalization, not just unequal widths.** I independently reproduced all four of A’s finite-Gaussian direct/exchange fixture values. Those are good tests of the repaired matrix element. But each tests *one pair*, all four exposed physical cores have \(N=Z\), and the asymmetric high-shell dummy discards its energy unread. For example, dividing the pn mutual trace by \(Z^2\) instead of \(ZN\) would pass every equal-population check; corrected dense and axis energies would also agree if they shared the same denominator. This is a hole in the release tests, not an allegation that the current denominator is wrong.

Use a small nonphysical asymmetric occupation and inject a constant spin-independent compliance \(c\) as an analytic identity tensor—not `beta=0` into `gauss_1d`, which divides by beta. The unlike trace from either species must be \(ZNc\); each like trace must be \(Q(Q-1)c\); each occupied species mean must be \((A-1)c\); all three spectator arguments must be \((A-2)c\). Require agreement to \(10^{-10}\) for \(c=1\), including after exchanging species labels. This directly checks the bookkeeping at lines 496–520 on which the neutron-excess interpretation depends.

**MINOR — Clarify what the global-\(\bar\Sigma\) variant measures.** In the replay, `sigma_mode="bar"` changes both the polynomial arguments **and** the pp Coulomb multiplier (`anchor_slater.py:517–520,570–575`). That is a coherent alternative, but its energy shift is not solely sensitivity of the even-channel polynomial. Say explicitly that the substitution applies at both sites and report the change in the Coulomb term separately. [The author’s #105 reply, 7 Dec 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) explicitly calls for the bounded quartic and names \(\Sigma_{pp}\) for Coulomb; it does not derive the species-pair mean or the half-field LS normalization.

**What survives the audit.** I reproduced the 726-card lockbox digest `60332998bfeaf87b` and all eleven effective splits from the scripts’ rules and membership metadata; direct CLI execution was denied. I also verified that the SLy4 table has mass, charge-radius and point-skin keys for every endpoint, without scoring any of them. The seven/six denominators, separately minimized daughters, unchanged primary after variant scoring, and deferred lockbox verdict are sound. The [tosh receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/cost-tosh.json) supports 0.516 s and 84.6 MiB for the **old** \(i_{13/2},K=0\) dummy—not a timing promise for the corrected fine-grid solver. Keep the proposed rerun and hard stop. No reserved Slater output was inspected or computed.

VERDICT: BLOCKING