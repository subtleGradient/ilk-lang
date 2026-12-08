# Upstream 03af72a → 22b2b43: what changed and what it touches

Subtree pull `2208dff`/`a6512cc` (2026-12-08). Upstream commits 230f2e0 … 22b2b43, 04:17–10:27 UTC. The replies that
go with it are in [upstream-replies-2026-12-08](../upstream-replies-2026-12-08.md). Drivers and receipts are in
[`upstream-22b2b43-work/`](upstream-22b2b43-work/). All runs used cake (M4, macOS), each process on one thread
(`OPENBLAS/OMP/VECLIB_MAXIMUM_THREADS=1`, `M0xCORE_THREADS=1`), with at most three processes at a time. Everything
here is replay or fidelity unless marked otherwise. Nothing was compared with new measured data.

## Impact table

| Item | Affected? | Action |
|---|---|---|
| m05core `proj` (drop-in `su4_proj_alphasq`) | **No.** The function is unchanged, and the 22b2b43 `main()` with our kernel reproduces his new printout exactly (§1) | Keep. The drop-in offer to him stands. |
| `prep_su4_cfg` / P_tan | **Yes, physics.** `isobaric_surface_projector` ζ goes from a continuous coherence ratio to a unit step (ζ = 1 if \|∇Σ\| > 1e-8). E_LOCV4 rises by +1.6 (¹⁶O) to +32.4 MeV (⁵⁶Ni). Winners and r_E are unchanged | Goldens stay `03af72a`. Edge case drafted: [unit P_tan step](../../edge-cases/m05-unit-ptan-step.md) |
| m05core `rprep`/`rproj` goldens | **No.** The radius doesn't read P_tan, and all nine printed r_E are identical | None |
| Rotation dedup (`su4_proj_alphasq` key) | **No.** Unchanged, so the [rproj finding](m05-rproj.md) stands. The new `su2_pn_proj_alphasq` (Stage 2C) uses the same rounded-sum key with ad hoc weights 1.3 and 1.7 | Mention with the queued dedup note. Untested for 2C |
| [M05 scale grid / edge picks](m05-scale-sensitivity.md) | **Headline holds; numbers shift.** The grids and pick rule are unchanged, so the picks are the same (r_E identical). 7 of 9 picks are still on an edge. Every energy minimum moved **outward** by 0.02–0.12 fm (§1.2). The final-grid minima of ²⁸Si and ³²S now fall inside his grid | **Done:** 22b2b43 addendum to the scale note, with the 03af72a tables kept |
| His new % claims (²⁰Ne +0.04 %, ⁴⁰Ca −0.8 %, ⁵⁶Ni +1.0 %) | **Grid artefacts.** On euler(32) at the printed scales: ²⁰Ne −154.35, ⁴⁰Ca −318.19, ⁵⁶Ni −476.36 MeV. At the converged minima: −158.67 / −320.34 / −482.81 | Add one line to the digest. #112 already concedes the grid point for ¹⁶O |
| M05 Stage 2C ⁵⁶Fe (new, N ≠ Z) | New cell: E_LOCV4 −454.70 (exp −492.25), r_E 3.689. Stage 3B still prints a separate ⁵⁶Fe M/A | Chart: new UPSTREAM-EXACT candidate. Ask which ⁵⁶Fe is authoritative |
| M05 Stage 4B β | **Yes.** The typed Σ and \|M\|² are replaced by state-derived Σ_fi and overlaps. Band 0.93–1.07× | The audit's "typed in" item is answered. Replay only (all six transitions are exposed). See #114 in the replies file |
| m04core `slater` (C3 rewrite) | **Same function.** The cofactor tensor is replaced by a G⁻¹ expansion that returns 0 when s_min ≤ 1e-11. On every sampled `main()` call, C vs 22b2b43 Python agree to ≤ 3.9e-12 relative (§2) | Keep. Full-matrix check against the Python run: §2.3 |
| m04core `box` (`df_mats`, include_tan) | **Changed, no effect today.** Core-only subtraction, with dt only on core eigenvalues. This is identical when n_q = nc, the only case 22b2b43 `main()` uses (¹²C). It differs for valence systems | Update the binding's restated `df_mats` (Python, no C change) |
| m04core `gordon`, `r2` | No (≤ 7e-15) | None |
| m04core `q2` (B(E2)) | **Yes, physics (#115).** AMT weights become covariant ΔW_½ = (I+S⁺)^½ − I and ΔW_1, with CM-subtracted increments. Bare is algebraically equal (1e-14). AMT columns differ by 1e-3 to 7e-2 | **Proposed kernel change:** pass ΔW_½, ΔW_1 (cfg[13], cfg[14]) for bra and ket. Form the Jordan products on `yp_orb`/`rp_orb`, and add the c_pp, c_pn and tr·q_rcm2 terms (22b2b43 L795–834) |
| M04 printout (`trefoil_04_Output.txt`) | **Not a reference for 22b2b43.** Committed upstream (230f2e0, 04:17Z) *before* both M04 code commits (3eb88d1 05:36Z, 8f9b0ba 08:22Z). It equals our 03af72a run (rounding residuals only) | Use our 22b2b43 Python run (§2.3) as reference. Tell him gently |
| M04 physics (A = 8, 13, 14; ⁶Li B(E2); Hoyle) | **Yes** (§2.2). Soldner is removed and ⁸Be uses Helmholtz. ¹³C/¹⁴C/¹⁴N use `hie4`, no tangential box, and a matched-¹²C core shift. ¹³C is now bound (S_n +2.516). Hoyle Ex 8.371 | [m04-thresholds](../../edge-cases/m04-thresholds.md) is answered by the code |
| [c14-gt](c14-gt.md) | The frozen `03af72a` states are untouched, and 22b2b43 ¹⁴C states differ (hie4, no tan) | Keep frozen. New task: preregister his complex-basis test (#113) |
| A = 3 LOCV states ([gt-matrix](gt-matrix.md), [trinucleon-ff-locv](trinucleon-ff-locv.md), [a3-moments](a3-moments.md)) | No. Thresholds are identical, and the A = 3 code didn't change | None |
| ⁴He, ⁶Li gs, ⁷Li/⁷Be, ⁹Be, ¹⁰B, ¹²C gs ([he4-ff](he4-ff.md), [gamma-a7](gamma-a7-replay.md), [corr-variants](corr-variants-precision.md)) | No. Identical E and r_E. ⁶Li **B(E2)** changes (bare 8.90 → 9.98) because it now uses Helmholtz states | Mention B(E2) where quoted |
| [amt_chart](../../anytime/amt_chart.md) ladder rule | **Rule unchanged; inputs shift.** Stage 3A orbital energies are identical. All nine core E_LOCV4/E_C3 shift +1.6 to +32.4 MeV, so every OURS-ladder energy moves by its core's shift. Radii are unchanged. ⁸Be, ¹³C, ¹⁴C, ¹⁴N cells change. `amt_chart.py` refuses 22b2b43 (sha check) | Keep the committed chart labelled `03af72a`. A 22b2b43 rebuild is a separate task. Q4 (which core column) and Q8 (A = 12–15 overlap engine) are still unanswered |
| Pinned loaders (~20 drivers) | **Break.** `m05final_common.load_m05` and `m04core.load_upstream` sha-check the vendored file, which is now 22b2b43, so they exit. Affects `ilk check` of m05core/m04core and every replay driver | **Done (2026-12-08):** [`upstream_pin.py`](../machines/upstream_pin.py) plus tracked blob-identical copies in [`nuclear/upstream-pins/`](../../upstream-pins/README.md). On cake, `ilk check proto/m05core.ilk` and `ilk check proto/m04core.ilk` pass, and `amt_chart.py build --m04 live` writes a CSV byte-identical to the committed one. `m05core.py` is unedited |
| α-shape v3 validation + forecast (lane `alpha-v3`) | **Meaning intact as a 03af72a-model test; does not transfer.** Its objective is the 03af72a E_LOCV4. `fastsearch_records.py` hard-codes the old continuous ζ. Under 22b2b43 the same shapes cost +1.6 to +32 MeV more, and centred-α shapes jump by ~5 MeV under any move (§1.3) | Don't touch the lane. Label its results "M05 `03af72a`". A 22b2b43 variant would need a new prereg, and the P_tan step makes gradient search ill-posed near centred α |

## 1. M05

### 1.1 Replay (fidelity)

`replay05.py`: the 22b2b43 module loaded unmodified, with `m05core.install` replacing `su4_proj_alphasq`.
Printout vs his `trefoil_05_Output.txt` (hard-wrapped at 68 columns, so ours is wrapped the same way): **no
differences**, also identical with whitespace removed. Wall time 12.1 s, CPU 12.0 s, peak 202 MiB, load 4.0
([receipt](upstream-22b2b43-work/m05-c.json)). His capture reports 627 s.

What changed physically (from the diff):
- **P_tan (Eq. 77), L616–643.** `zeta_i` was |Σ_j ∇Σ_ij| / Σ_j |∇Σ_ij||r_ij| ∈ [0, 1]; now it is 1 wherever |∇Σ_i| > 1e-8. So
  the tangential box term `dt_tan` acts at full rank 2 on every non-stagnation α. The paper says this is
  "required for Rayleigh–Ritz variational upper-bound consistency". The same shift appears in E_C3 and
  E_LOCV4: ¹⁶O +1.63, ²⁰Ne +2.08, ²⁴Mg +5.02, ²⁸Si +5.36, ³²S +11.29, ³⁶Ar +12.16, ⁴⁰Ca +16.48, ⁵²Fe +18.46,
  ⁵⁶Ni +32.41 MeV. Winners, scales and r_E are unchanged. dE_2nd moves by at most 4.75 MeV (⁴⁰Ca 85.11 → 89.86).
- **Stage 2C (new, L1124–1567).** `prep_pn_cfg` + `su2_pn_proj_alphasq`, a 2(n_p + n_n)-fermion SU(2)_p × SU(2)_n
  kernel for N ≠ Z, with a four-candidate ⁵⁶Fe tournament on the O_h qualifier grid at fixed b_w = 1.43 fm and fixed
  hand-typed scales (2.58/2.68 fm). Winner D_3d icosahedron 1α+12α+2B_2n: E_LOCV4 −454.70 against exp −492.25, r_E
  3.689 against 3.738. Our kernels don't cover it; it ran in NumPy inside the 12 s.
- **Stage 4B (L2156–2265).** Described under #114 in the replies file. B_F = ⟨u_f\|u_i⟩², B_GT = j-factor × overlap². The j-factors
  1/3, 7/5, 3/5, 9/7 are the standard single-particle values, still typed. Σ_fi is a transition expectation
  value. ¹⁵O and ¹⁷F Σ match his comment; ³⁹Ca and ⁴¹Sc (0.3495 / 0.2731) don't match the comment (0.3326 / 0.2576).
- **Unchanged:** Stage 1, Stage 2A grids and pick rule, `su4_proj_alphasq`, Stage 2B, Stage 3A (all eleven
  orbital energies identical), Stage 4A, Stage 4C. Stage 3B M/A values change only through the core energies.

### 1.2 Scale minima at 22b2b43 (`scale22.py`, OURS sweep, his equations)

Same nine winners and sweep as [m05-scale-sensitivity](m05-scale-sensitivity.md): f = 0.60–1.40 by 0.02 plus his
three points, on his final grid and on euler(32,32,32). cake, 892 s, 90 MB
([data](upstream-22b2b43-work/scale22-cake.json)). The final-grid energies at his picks reproduce the printed E_LOCV4.
Parabolic vertex, in fm:

| core | his grid | pick | final-grid min 03af72a → 22b2b43 | euler(32) min 03af72a → 22b2b43 | euler(32) E at pick / at min (MeV) | printed |
|---|---|---|---|---|---|---|
| ¹⁶O | 1.45/1.60/1.75 | 1.60 | 1.580 → 1.598 | 1.581 → 1.599 | −130.81 / −130.81 | −130.79 |
| ²⁰Ne | 1.70/1.82/1.95 | 1.70 edge | 1.520 → 1.554 | 1.440 → 1.466 | −154.35 / −158.67 | −160.72 |
| ²⁴Mg | 1.85/1.98/2.15 | 1.98 | 2.012 → 2.068 | 1.915 → 1.961 | −181.91 / −181.93 | −186.22 |
| ²⁸Si | 2.00/2.18/2.35 | 2.35 edge | 2.077 → 2.145 | 1.951 → 2.006 | −205.18 / −213.19 | −218.12 |
| ³²S | 2.05/2.18/2.35 | 2.05 edge | 1.999 → 2.075 | 1.923 → 1.985 | −259.30 / −259.71 | −266.86 |
| ³⁶Ar | 2.18/2.32/2.48 | 2.18 edge | 1.914 → 2.002 | 1.795 → 1.851 | −292.35 / −305.72 | −309.01 |
| ⁴⁰Ca | 2.32/2.45/2.60 | 2.32 edge | 2.203 → 2.303 | 2.094 → 2.180 | −318.19 / −320.34 | −339.35 |
| ⁵²Fe | 2.55/2.68/2.82 | 2.55 edge | 2.310 → 2.387 | 2.210 → 2.280 | −458.36 / −471.75 | −486.34 |
| ⁵⁶Ni | 2.68/2.75/2.85 | 2.68 edge | 2.411 → 2.531 | 2.375 → 2.485 | −476.36 / −482.81 | −488.76 |

- Each curve still has exactly one interior minimum on both grids.
- Unit P_tan stiffens small scales, so every minimum moves outward. The edge picks (same seven) are still edge picks.
  The ²⁸Si (3,3,3) qualifier was not swept, but the printed r_E shows it still picks 2.35.
- ⁵²Fe and ⁵⁶Ni need euler(40) for 0.1 MeV ([audit](m05-final-audit.md)), so their N = 32 column is good to a few
  tenths of an MeV.
- His new paper quotes ²⁰Ne at +0.04 % and ⁴⁰Ca at −0.8 %. These come from (6,5,6)/(6,6,6) grids that sit 4–21 MeV
  below euler(32) at the same scale. At the converged minimum, ²⁰Ne is −1.2 % and ⁴⁰Ca −6.3 % against his E_exp.
  (This only compares his own printed E_exp column; it is not a new test.)

### 1.3 Unit P_tan is a step (`ptan_step.py`)

⁵²Fe I_h winner, central α moved by δ along a fixed direction, final grid. At 22b2b43, E_LOCV4 is −486.337 for δ ≤ 1e-7 fm and
**−481.215 at δ = 1e-6 fm**, with ζ_centre going from 0 to 1. At 03af72a the change is < 1e-10 MeV up to 1e-6 and −0.007 MeV at
0.1 fm ([data](upstream-22b2b43-work/ptan_step-cake.json)). Drafted as an [edge case](../../edge-cases/m05-unit-ptan-step.md).

## 2. M04

### 2.1 Per-function check (`funcs04.py`)

Every kernel call that the 22b2b43 `main()` makes, recorded with `m04core.call_list` on the new module. Calls are grouped by
(n_p, n_n, flag); we took the first and last call of each group, on ≤ 48 rotations spread across its grid, and
compared the C kernel with the 22b2b43 Python ([data](upstream-22b2b43-work/funcs04.json)):

| kernel | groups | worst relative difference |
|---|---|---|
| `slater_ie_covariant` | 18 (A = 2–14) | N 1.3e-14, H_C3 3.9e-12, H_IE4 2.7e-12. V_LS 5e-16 absolute (one 8Be value is ~4e-16, which is where the relative 1.3 in the JSON comes from) |
| `delta_t_box_unified` | 14 (incl. ¹²C include_tan) | 1.8e-14 |
| `delta_t_gordon_perp` | 9 | 6.8e-15 |
| `r2_ilam_cov` | 15 | 1.5e-14 |
| `q2_slater_batch` | 3 | bare 1.2e-13; **AMT_sqrt 3.6e-4 – 3.6e-2, AMT_full 1.2e-3 – 7.2e-2** |

So the C3 rewrite is the same function on every sampled call. The `s_min ≤ 1e-11 → 0` branch is not hit there,
and `q2_slater_batch`'s AMT columns are the only physics change that our kernels miss.

### 2.2 `main()` with our kernels (`replay04.py c`)

Wall time 134.6 s on one thread, peak 111 MiB ([printout](upstream-22b2b43-work/m04-c.txt)). Lines that differ from the 03af72a
printout (his posted file):

| line | 03af72a | 22b2b43 (C kernels) | cause |
|---|---|---|---|
| Q2_CM check | 9.78e-15 | **4.16e+00** | our q2 ignores ΔW (expected failure, see §2.1) |
| ⁶Li B(E2; 3⁺→1⁺) bare / Plebański / AMT_sqrt | 8.90 / 7.98 / 10.29 | 9.98 / 8.97 / 11.52 (old weighting; Python **11.15**) | Helmholtz states (Soldner dropped); AMT covariant weighting (#115) |
| ⁸Be E, r_E | −56.574 (Soldner), 3.320 | −56.226 (Helm), 3.590 | Soldner dropped |
| ⁸Be WKB V_min, Γ | −2.405, 18.9 eV | −1.921, 17.8 eV | V_BO from Helmholtz |
| Hoyle E, Ex | −87.530, 4.758 MeV | −83.917, **8.371 MeV** (exp 7.654) | V_BO from Helmholtz |
| ¹³C E, r_E, S_n | −90.814, 2.488, −1.474 | −94.805, 2.450, **+2.516** | hie4, no tan box, 6th config, core match |
| ¹⁴C E, r_E, S_2n | −99.006, 2.478, +6.718 | −103.409, 2.439, +11.121 | hie4 (#113), no tan box, core match |
| ¹⁴N E, r_E, S_d | −100.891, 2.445, +6.458 | −103.433, 2.441, +9.000 | no tan box, core match |
| ¹⁴N*(1⁺₂) | 4179.0 keV | 3931.0 keV (exp 3947.5) | no tan box |
| ¹²C(n,γ₀) / (2n,γγ) | −1473.9 / 6716.3 keV | 2516.1 / 11115.8 keV | from the S values above |

All other lines (⁴He, ⁶Li gs, ⁷Li, ⁷Be, ⁹Be, ¹⁰B, ¹²C, thresholds) are identical to 03af72a.

### 2.3 Against the 22b2b43 Python (`replay04.py py`)

The unmodified 22b2b43 `main()` on cake, one thread: 2518 s wall, 5.3 GiB peak
([printout](upstream-22b2b43-work/m04-py.txt), [receipt](upstream-22b2b43-work/m04-py.json)). This is the reference his
posted file is not. Diffed against our C-kernel run:

- **Identical:** every energy, radius, threshold, S value, gamma line, Hoyle, ¹³C, ¹⁴C and ¹⁴N, and both bare
  and Plebański B(E2). So the C3 rewrite's `s_min ≤ 1e-11 → 0` branch changes nothing in `main()`, and §2.2's
  physics column is his 22b2b43 output.
- **Different, as expected:** ⁶Li AMT_sqrt 11.15 (Python) vs 11.52 (our stale `q2`), also in the Table 10 note, and
  the Q2_CM check, 4.04e-14 (Python) vs 4.16 (ours).
- **Rounding only:** the U(N_q) and Herm checks, 2.9e-13 / 1.9e-13 (Python) vs 7.7e-13 / 1.1e-12, and Recip.

So exactly one function no longer matches: **`q2_slater_batch`, its AMT_sqrt and AMT_full columns.** The fix is
in the table above; it is proposed, not applied. A side note for him: the new AMT_sqrt, 11.15 e² fm⁴, is outside the
9.3–10.9 band his printout quotes. The typed gamma-ledger note says "8.9-11.5", while the computed range is
8.97–11.15 (Plebański–AMT) or 9.98–11.15 (bare–AMT).

## Runs

| run | host | wall | peak memory |
|---|---|---|---|
| `replay05.py` (M05 + m05core) | cake | 12.1 s | 202 MiB |
| `replay04.py c` (M04 + m04core) | cake | 134.6 s | 111 MiB |
| `replay04.py py` (M04 reference) | cake | 2518 s | 5.3 GiB |
| `funcs04.py` | cake | 24.7 s | 3.7 GiB |
| `scale22.py` | cake | 892 s | 90 MB |
| `ptan_step.py` | cake | < 20 s | — |

Each process ran on 1 thread; at most three ran at once ([`run.sh`](upstream-22b2b43-work/run.sh)). Lanes
`upstream-22b2b43`, `-scale` and `-ptan` were removed after fetching. The M05 driver bypasses the pinned `setup()` sha
check by loading the vendored file directly and calling only `m05core.Kernel`/`install`. `m05core.py` is unedited.
