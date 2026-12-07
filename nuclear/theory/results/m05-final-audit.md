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
