# Upstream inventory: asymmetric-tensor @ cb149d3

| | |
|---|---|
| Upstream repo | https://github.com/lilalittle/asymmetric-tensor |
| Revision | `cb149d3ba7d35b41749ba769be4ae56bf76b13db` (vendored at `repos/asymmetric-tensor/`) |
| Inventory date | 2026-12-06 |
| Method | Static reading only. No upstream script was run. The only code executed was a Python syntax check (`ast.parse`), decoding of the embedded base-85 parameter bank, and arithmetic spot-checks. |
| Provenance marking | Statements that are my own arithmetic are marked "(my arithmetic)" or "by my arithmetic". Statements from outside the snapshot are marked "(my knowledge, not in the source)". Inferences are marked "Inference". Everything else is read from the cited file and line. |
| Later upstream state | Upstream `main` moved to `d2bda8d` the same day. See [`changes-cb149d3-to-d2bda8d.md`](changes-cb149d3-to-d2bda8d.md) in this directory. This file describes `cb149d3` only. |

**Class legend** (used in section B)

| Code | Meaning |
|---|---|
| IN | Calibration target or restated input |
| FIT | Tuned to data |
| PRED | Computed from declared inputs, no tuning visible in code |
| PRED\* | Computed, but depends on empirical inputs or hand-set values outside the declared ledger |
| MATH | Exact geometry or identity |
| INT | Internal quantity with no experimental counterpart |

The three-way classification asked for by the benchmark maps onto these as: (a) conditional mathematics = MATH and the Lean theorems in section D; (b) fitted = FIT and IN; (c) prediction route from declared inputs = PRED, with PRED\* marking routes that are not clean.

---

# Inventory of atomic/nuclear content in the vendored `asymmetric-tensor` snapshot (cb149d3)

I read everything statically and ran no scripts; the only code executed was a syntax check, decoding the embedded parameter bank, and arithmetic spot-checks. Where I infer or use outside knowledge, it is labelled.

**Path shorthand**
- `NG.tex` = `repos/asymmetric-tensor/Nuclear Geometry/Nuclear Geometry.tex`
- `M00`…`M04` = `repos/asymmetric-tensor/Nuclear Geometry/trefoil_00…04_*.py`; `temp.py` is in the same folder
- `AT/` = `repos/asymmetric-tensor/AsymmetricTensor/`; `Preprint.tex` = `AT/Asymmetric Tensor Preprint.tex`
- `Cheat` = `repos/asymmetric-tensor/Continuum Mechanics/Cheat Sheet - Condensed.tex` (local copy of the monograph's ref [24])

**Bottom line**
- Roster items 1–3 (H/D/He⁺ 1S–2S, isotope shifts, He ionization energy): no route to a number anywhere in the snapshot.
- Roster item 4: routes exist only in the Nuclear Geometry monograph and scripts. The deuteron binding energy is a calibration input in both parts. Triton, ³He, ⁴He energies and the p/d/³He/⁴He radii are computed downstream.
- The Lean code has no nuclear content and produces no atomic or nuclear number.

## A. Roster observables

| Roster item | Route? | Detail |
|---|---|---|
| H, D, He⁺ 1S–2S | No route | Nearest: `Preprint.tex:2266` (Table 16.2, "Rydberg Series") gives proportionalities only (r_n ∝ n², v_n ∝ 1/n, E_n ∝ 1/n²). Lean `rydberg_energy_quantization` (`AT/FutureTargets.lean:589-604`) assumes `r_n = n²·r_1` and `r_n·v_n = n·r_1·v_0` with `n : ℝ`, and concludes `P_dyn(v_n) = P_dyn(v_0)/n²`. No R∞, reduced mass, QED or nuclear-size term. |
| H–D and He isotope shifts | No route | No mass-shift or field-shift formula exists. The nuclear radii below could feed a conventional field-shift calculation, but that would be our construction, not the framework's. |
| ⁴He ionization energy; ³He–⁴He difference | No route | Helium appears in the preprint only in bibliography entries. |
| Deuteron binding energy | Input, not prediction | Part I root-finds the coupling scale on `E_d = -2.22457` (`M01:1196-1199`). Part II root-finds `G_S` on the same value (`M00:416`). The "3D CG" −2.225 (`NG.tex:691`) is a solver cross-check. Module 04's GCM uses its own deuteron at −2.122 MeV as an internal threshold (`NG.tex:1509`). |
| Triton | Route | Part I: −6.116 MeV, r_E 2.089 fm. Part II: −8.117 MeV, r_E 1.821 fm. Source's experimental values: −8.482, 1.759 (`NG.tex:930, 1474`; `M03:937-940`). |
| ³He | Route | Part I: −5.475, 2.346 fm. Part II: −7.346, 2.006 fm. Experiment: −7.718, 1.966 (`NG.tex:931, 1450`; `M03:950-954`). |
| ⁴He | Route | Part I: −13.853, 2.126 fm. Part II CG: −25.951, 1.646 fm. Part II GCM/LOCV: −28.242, 1.690 fm. Experiment: −28.296, 1.676 (`NG.tex:932, 1451, 1508, 1539`; `M03:1038-1039`; `M04:1085-1088`). |
| r_E(p) | Route | 0.8195 fm "bare+Foldy" from the 1080-panel Laplace BEM, vs 0.84075(64) (`NG.tex:572`; `M01:469-504, 545`). Other variants and the inverse-fitted 0.8408 are in B and E. |
| r_E(d) | Part I fitted; Part II computed | Part I: 2.128, tuned via `g_B` to 2.1280 (`M01:1213-1225`). Part II: 2.208 vs 2.128 (`NG.tex:1468`; `M03:311-312`). |
| Light unstable nuclides | Partial | Energies and thresholds for ⁵He, ⁸Be, ⁷Be and excited states (see B). The only lifetime in the monograph is τ(⁷Li* 478 keV) = 107.1 fs. No β half-lives (n, ³H, ¹⁴C) are computed; ¹⁴C→¹⁴N is energetics only. `temp.py:2385` prints a ⁸Be WKB width (docstring: 18.9 eV vs "Exp 5.57 eV"), but that file is not runnable. |

**How the nuclear numbers are produced (roster item 4)**
- **Declared inputs:** ħc, α, M_p, M_n, M_e (`NG.tex:131`).
- **Part I potential:** four kernels `V = −g_S·S_2π − g_M·M_1π + g_B·B_4 + c_FB·(…)` plus Coulomb (`NG.tex:660-668`).
- **Part I fit:** `g_S=265.97, g_M=506.16, g_B=21.82, c_FB=+37.92`, fitted to (E_d, Q_d=0.2859, r_d=2.1280, a_np=−23.74) (`NG.tex:678, 703`; `M01:1186-1250`).
- **Part II potential:** `g_B` is replaced by a "shear-ceiling spring"; `G_M = 0.9·√α·ħc = 15.171 MeV/fm` is set by formula (`M00:58`).
- **Part II fit:** `G_S=144.80` to E_d and `C_FB=+41.61` to a_np (`M00:416, 436`). I decoded the embedded bank: `[1.001749, 144.7996, 41.6089, 15.17091]`.
- **Solvers:** A=3,4 use correlated-Gaussian diagonalization with a "pocket" kinetic operator (`M03:543-574, 888-1076`). The −28.24 ⁴He value is a single (0s)⁴ Gaussian configuration at `b_core=1.43` fm with "LOCV healing" (`M04:275-453, 1085-1088`).
- **Radii:** `r_E² = ⟨r_p²⟩ + r_Ep² + (N/Z)·⟨r²⟩_n`, with r_Ep = 0.8195 and ⟨r²⟩_n = −0.11699 hard-coded (`M03:67-68`; `M04:64, 962`).

## B. All numerical claims, with classification

Classes:
- **IN** — calibration target or restated input
- **FIT** — tuned to data
- **PRED** — computed from declared inputs, no tuning visible in code
- **PRED\*** — computed, but depends on empirical inputs or hand-set values outside the declared ledger
- **MATH** — exact geometry or identity
- **INT** — internal quantity with no experimental counterpart

Format is model / source's comparison value.

**B1. Single nucleon and mesons (Part I, `M01`; pion in `M03`)**

| Claim | Values | Class | Reason / location |
|---|---|---|---|
| Knot geometry (R₀=3/5, a=2/5, b_n=√2/3, b_p=√2/6, 90°/109.47°) | — | MATH | Theorem, `NG.tex:165-187`. Choosing b_p as half of b_n is a model choice. |
| L_n=8.1083, L_p=8.1195 fm; r_t=ħc/(√3·M) | — | INT | Self-contact ratio 0.014954337 by Nelder–Mead on geometry (`M01:225-254`). The 1/√3 is a stated constitutive choice (`NG.tex:133`). |
| r_e = αħc/M_e = 2.8179 fm; shells R₁..₃ = 0.9437, 1.6225, 2.2901 fm | — | MATH + postulate | Classical electron radius; roots of tan x = x times ħc/M_n (`NG.tex:294-300`). |
| "Pion scale" U_Hooke = α³M_n³/(9M_e²) | 137.150 MeV / m̄_π 138.04 | PRED (formula) | `NG.tex:303, 1257`. The cited derivation is not in the vendored Cheat (see E12). |
| m_π± = 2M_e/α; m_π0; Δm_π; r_E(π±) | 140.05 / 139.57; 136.00 / 134.98; 4.05 / 4.59; 0.669 / 0.659 fm | PRED (formula) | `M03:254-269`. Uses `L_mes = (2/3)·L_n` and a `+6·r_t²` dressing. |
| μ_p, μ_n | +2.9814 / +2.792847 (+6.75%); −1.7683 / −1.913043 (−7.57%) | PRED | `NG.tex:531-532`. Fixed choices: σ=±1, Dirac Q, 1/√3. |
| μ_p−μ_n; μ_p+μ_n; μ_p/μ_n | 4.7497 (+0.93%); 1.2131 (+37.9%); −1.686 (+15.5%) | PRED | `NG.tex:533-535`. The headline table quotes only the isovector row (`NG.tex:95`). |
| r_E(p), four variants | induced bare 0.8195, induced dressed 0.9090, uniform bare 0.7189, uniform dressed 0.8195 / 0.84075 | PRED, variant-selected | `NG.tex:572-573`. The headline uses the two that equal 0.8195. |
| ⟨r_E²⟩_n | −0.11699 / −0.1155(17) fm² | PRED | Equals the Foldy term (3/2)·r_c²·μ_n with the model μ_n (`M01:545-546`). |
| r_M(p); r_M(n) | 0.7834 (bare 0.6440) / 0.776(34); 0.7215 (bare 0.5477) / 0.780 | PRED | `NG.tex:575-576`. |
| G_E, G_M at 0.05–6 GeV² vs Kelly | table | PRED | `NG.tex:592-598`. Model G_E^p goes negative at ≥1 GeV²; the source states this. |
| ΔU_EM(n−p) Cottingham | −0.8659 / −1.00(16) MeV (BMW) | PRED | `M01:615-626`. |
| ΔU_mech = +2.1592 MeV | — | Residual | Experimental ΔM minus ΔU_EM; the source calls computing it "open" (`NG.tex:619`). |
| Overlaps O_np, M_⊥ | 0.97127 ("Cabibbo", vs 0.9737); 0.78140 | PRED | `NG.tex:91, 624`. |
| g_A/g_V = √(γ_pγ_n)·M_⊥ | 1.3171 / 1.2754(13) (+3.27%) | PRED | γ's solved so the wake energy equals ½Mc² (`M01:2401-2421`). Bare M_⊥ alone is −38.7%. |
| H 21 cm "null surfaces" | 36.01 fm, ±45.37 fm | INT | Field-null positions only, no hyperfine frequency (`NG.tex:604`; `M01:610-613`). |
| Inverse "Full A=1 model": μ_p+μ_n 0.8798, ratio −1.4599, r_E(p) 0.8408, ⟨r²⟩_n −0.11550 | exact | **FIT** | Four shape parameters solved from experimental μ_p, μ_n, r_E=0.84075, −0.1155 (`M01:2432-2433, 2476-2482, 2519-2520`). The "+0.00%" residuals are literal strings (`M01:2623-2627`). |
| Inverse-model "untuned" outputs | r_M(n) 0.7802 / 0.780; r_M(p) 0.8438 / 0.851(26); G_E^n(0.5) 0.0605 / 0.0565; ΔU_EM −0.9697 | PRED conditional on the fit | Also depends on a chosen closure Θ_opt and propagator r_⊥=√2·r_t (`NG.tex:1204, 1224-1227`). |
| "Mach limit" η=∓√α | μ_p 2.8192, μ_n −1.9260 (sum +1.52%, ratio +0.27%) | PRED (ansatz) | `M01:2424-2430`. |

**B2. Two-nucleon**

| Claim | Values | Class | Reason / location |
|---|---|---|---|
| Part I E_d, Q_d, r_d, a_np | −2.225, +0.2858, 2.128, −23.74 | IN/FIT | Four couplings to four data (`NG.tex:691-693, 703`). |
| Part I P_D; η_D/S; μ_d | 5.04%; 0.0233 / 0.0256(4); +0.8511 (empirical μ_p,n) or +1.1592 (model μ_p,n) / 0.85744 | PRED | The headline −0.74% uses the empirical nucleon moments (`M01:1235-1236`). |
| Part I r_0s; a_nn; a_pp | 3.11 / 2.75; −28.5 / −18.9; −38.0 / −17.3 | PRED | `NG.tex:705-707`. |
| Part II G_S, C_FB | 144.80, +41.61 | FIT | To E_d and a_np. |
| Part II r_E(d); r_0s | 2.208 / 2.128; 2.80 / 2.75 | PRED | `NG.tex:1468`. |
| Part II Q_d^SRG (P_D 3.72%) | +0.2181 / +0.2859 fm² | PRED | About −24% by my arithmetic; the text gives no residual (`NG.tex:1420`; `M03:1264`). |
| E_virt(¹S₀) | +66.0 / +66.0 keV | ≈IN | Function of calibrated a_np; my arithmetic gives 66.5–65.3 keV for r_0 = 2.6–3.1 fm. |
| σ_th ¹H(n,γ) | 321.4 / 332.6 mb | PRED\* | Uses empirical (μ_p−μ_n)² plus calibrated E_d and a_np (`M03:386-391`). |
| Capture γ line | 2223.3 / 2223.2 keV | IN | Restates E_d. |
| ³P phase at 25 and 50 MeV | −0.34° / −0.30°; −1.16° / −1.20° | PRED | (2J+1)-average. Without the parity projector: +30.73°, +51.21°. |
| Part II a_nn, a_pp | −21.1, −18.3 / −18.9, −17.3 | PRED | After adding OPEP Δm_π and a "writhe mismatch" term (`M03:360-384`). |
| f²_πNN/4π = (9/10)√α; G_M | 0.07688 / 0.0755; 15.171 MeV/fm | PRED (formula) | Derivation not in the snapshot (E12). |

**B3. A = 3–5** (A=3,4 energies and radii are in table A)

| Claim | Values | Class | Reason / location |
|---|---|---|---|
| ³He–³H "mirror split" | Part I +0.641 MeV; Part II ΔE_γ +769.2 / +763.8 keV | PRED\* | Recoil-corrected difference (`M03:956-960`). Raw model difference is 771 keV. |
| ⁴He RMS pair-distance order | d_pp > d_nn > d_pn | Ordering only | `NG.tex:933`. |
| ⁵He − ⁴He | +0.40 / +0.798 MeV (−7.29 without projector) | PRED\* | Compared against a 16-state subspace threshold E_sub(⁴He) = −22.42, not the −25.95 ground state (`NG.tex:1452`). |
| A=3,4 Part II values generally | — | PRED\* | No refit beyond A=2, but they inherit empirical μ's (`M00:372-377`), hard-coded r_Ep and ⟨r²⟩_n, and for the GCM ⁴He a fixed `b_core`. |

**B4. Part I static minima (`M01`, `M02`)**

These are classical potential minima, not binding energies. Class: INT / qualitative.

- Contact spectrum, 21 modes, e.g. coaxial triplet p–n −265.04 MeV (`NG.tex:785-818`).
- V_2N: ³H −388.51, ³He −395.88, ⁴n −472.53, ⁴He −566.3490 (`NG.tex:961`).
- ⁸Be −657.88, ⁹Be −743.02, ¹²C −919.53, ¹⁶O −1401.60 / −1005.15 / −1000.37 (`NG.tex:1055-1060`).
- ¹¹Li architecture 1A −2409.2 vs 1B −1998.3 (`NG.tex:1084-1087`). The S_2n = 0.369 MeV quoted there is the experimental value.
- "100.1% wake saturation" is offered as matching the absence of bound A=5.

**B5. A = 4–14 GCM (`M04` `main()`; `NG.tex:1539-1557`)**

Class for all: PRED\* (no Hamiltonian retuning, but a hand-set `b_core`, hand-picked generator meshes and truncations).

| Nuclide | E model / exp (MeV) | r_E model / exp (fm) |
|---|---|---|
| ⁴He | −28.24 / −28.30 | 1.690 / 1.676 |
| ⁶Li | −30.50 / −32.00 | 2.629 / 2.589 |
| ⁷Li | −37.47 / −39.25 | 2.468 / 2.444 |
| ⁷Be | −35.63 / −37.60 | 2.601 / 2.647 |
| ⁸Be | −55.60 / −56.50 | 3.223 (resonance) |
| ⁹Be | −55.62 / −58.17 | 2.533 / 2.519 |
| ¹⁰B | −60.40 / −64.75 | 2.521 / 2.428 |
| ¹²C | −89.28 / −92.16 | 2.581 / 2.470 |
| ¹⁴C | −104.42 / −105.28 | 2.499 / 2.500 |
| ¹⁴N | −104.83 / −104.66 | 2.522 / 2.558 |

Breakup thresholds, model / exp in MeV (`M04:1403-1411`; `NG.tex:1541-1557, 1618`):

| Channel | Model | Exp |
|---|---|---|
| ⁶Li → α+d | +0.132 | +1.474 |
| ⁸Be → 2α | −0.884 | −0.092 |
| ⁹Be → ⁸Be+n | +0.022 | +1.665 |
| ¹⁰B → ⁸Be+d | +2.68 | +6.027 |
| ¹²C → 3α | +4.55 | +7.275 |
| ¹⁴C → ¹²C+2n | +15.14 | +13.123 |
| ¹⁴N → ¹²C+d | 13.42 (lower end of the GCM class range `NG.tex:1618`; exact value not printed) | +10.272 |

The "9/9 stability signs" claim rests on these. ⁷Li and ⁷Be thresholds are given only as a range.

**B6. Spectroscopy and EM (`NG.tex:1573-1593, 1609`)**

| Claim | Model / exp | Class | Note |
|---|---|---|---|
| ⁷Li* ½⁻→3/2⁻ | 486.6 / 477.6 keV (+1.9%) | PRED\* | |
| ⁷Be* | 468.3 / 429.1 keV (+9.1%) | PRED\* | |
| ⁶Li* 3⁺ | 1837.5 / 2185.8 keV (−15.9%) | PRED\* | Basis truncated at r ≤ 4.65 fm (`M04:1138`). |
| ¹⁰B* 1⁺ | 1583.3 / 718.3 keV (+120.4%) | PRED\* | Only the 3⁺ < 1⁺ ordering is claimed. |
| ¹²C 2⁺ | 1969.1 / 4438.0 keV (−55.6%) | PRED\* | |
| Hoyle 0₂⁺ | 12.76 / 7.65 MeV | PRED\* | Stated failure (`NG.tex:1609`). |
| ⁸Be 2⁺ | 3112 / 3029 keV (+2.7%) | PRED\* | 4-state sub-basis (`M04:1220`). |
| ¹⁴N* doorway | 4300.3 / 3947.5 keV (+8.9%) | PRED\* | |
| ¹²C(2n,γγ)¹⁴C sum | 15127.7 / 13119 keV (+15.3%) | PRED\* | |
| A=3 capture lines | 5117 and 5886 keV | PRED\* | Only the split is given a residual (E8). |
| B(E2; ¹²C 2⁺→0⁺) | 7.92 / 7.80(16) e²fm⁴ | PRED\* | Bare 9.54 times (5/(5+2Σ̄))², Σ̄ = 0.245 computed (`M04:1667-1672`). |
| B(E2; ⁶Li) | 4.39 (bare 4.92) / 9.3–10.9 | PRED\* | Stated failure. |
| μ(⁷Li), μ(⁷Be) | +3.2214 / +3.2564; −1.3416 / −1.3995 | **Semi-empirical** | Computed as empirical μ_p + 3/7 and empirical μ_n + 4/7 (`M04:1167-1169`). The model-moment versions would be +3.410 and −1.197 (my arithmetic). |
| B(M1; ⁷Li*) → τ | 4.875 μ_N² → 107.1 / 105.2 fs | PRED\* | Uses model μ_p and the **experimental** energy 0.47761 MeV (`M04:1170-1173`). With the model 486.6 keV it would be about 101 fs (my arithmetic). |
| B(M1; ⁷Be*) | 3.078 / 3.71(48) | PRED\* | Uses **empirical** μ_n (`M04:1171`). |
| "ΔT_drag" variant | ¹²C −91.19; ⁶Li* 2161.0; ¹⁰B* 940.0; ⁸Be flips to +0.034 | Alternative operator | Not adopted in the tables (`NG.tex:1646`). |
| "13α → ⁵²Fe / ⁵⁶Fe" | — | Qualitative | Text argument (`NG.tex:1618`); I found no corresponding computation in the scripts' function lists. |

**B7. Parent-framework numbers (preprint and Cheat)**

All are formula substitutions or identities.

- Force hierarchy `F(r) = ħc/r²` at l_p, ħ/(m_W c), αħ/(m_e c), and the Bohr radius: 1.21e44 N, 5.25e9 N, 3980 N, 1.13e−5 N (`Cheat:4713-4731`; `Preprint.tex:2057-2083`).
- F_Coulomb(a₀) = αħc/a₀² = 8.23e−8 N: an identity with the definition of α (`Cheat:4769-4778`).
- a_e = α/2π, asserted by a "phase distribution" argument (`Cheat:728-729, 4208-4216`).
- m_π± = 2m_e/α = 140.04 MeV and "strong range" r_e ≈ 2.81 fm (`Cheat:1881-1892`).
- M = M_P/√2 (`Preprint.tex:1192`).
- Λ = 2/R_h² = 1.06e−52 m⁻² vs 1.1e−52 (`Preprint.tex:308-316`), off-roster.

## C. Scripts

All five numbered modules need only numpy and scipy, take no CLI arguments, read no data files, and run via `python <file>`. The system `python3` on this host has no numpy. Each defines the five constants at the top.

| Script | Purpose | Inputs beyond the five constants | Output | Tuning signals |
|---|---|---|---|---|
| `M00` (572 lines) | Builds the 385-float Part II bank: knot strings, virial γ's, 16-state cone-averaged kernels, 28-Gaussian fit | `R_EP=0.8195`, `RE2_N=-0.11699` (copied Module 01 outputs, `:51-52`); empirical μ_p, μ_n (`:53`); `G_M_FIXED` (`:58`) | Prints diagnostics and the base-85 bank string to stdout | `brentq` on E_d = −2.22457 (`:416`) and a_np = −23.74 (`:436`). The first Gaussian fit point is weighted 1e4 for tensor channels (`:356-357`). |
| `M01` (2678 lines) | All of Part I: geometry, Kelvin and Laplace BEM, A=1 ledger, A=2 calibration, flat-kinetic A=3,4, contact spectrum, static clusters, ¹¹Li, inverse target | None for sections 1–3. A=2 fit targets and inverse-target experimental values are embedded. | Stdout only | Nested `brentq` on E_d, Q_d, r_d (`:1194-1225`) and a_np (`:1246-1250`). Section 11 fits four shape parameters to four A=1 data. Many Nelder–Mead geometry minimizations (`:1692-2015`). |
| `M02` (882 lines) | Static cluster "tournaments", graph min-cuts, scission paths | Frozen Part I couplings and `RST_N` hard-coded (`:40-48`) | Stdout, and **writes `trefoil_part2a_memory.json` to the CWD** (`:875`); nothing reads it | No new fits; multi-start local minimizations. |
| `M03` (1288 lines) | Part II A=1..5: virial check, pion, A=2 scattering/capture/³P, ³H, ³He, ⁴He, ⁵He gate | Embedded bank (`:71`); `R_EP`, `RE2_N`, empirical μ's (`:67-69`); `RST_N` (`:60`) | Stdout | Factor `0.68` in the ⁴He basis-selection heuristic (`:801, 1044`). Seeded RNG `default_rng(20261125)` proposes basis states (`:847`). Basis width lists are hand-chosen. |
| `M04` (3591 lines) | GCM for A=4..14; `__main__` runs `main()`, `run_be2_amt_probe()`, `run_section19_covariant_suite()`, `run_section20_covariant_closure()` (`:3586-3591`) | Embedded bank; `b_core=1.43`; empirical and model μ's (`:65-66`); experimental E_γ 0.47761 (`:1172, 3150`) | Stdout | Hand-picked generator meshes and halo widths; ⁹Be special case `bh_list = (1.95,) if abs(r - 2.70) < 1e-6 else …` (`:1234`); norm cutoffs 5e-3 and 2e-3 (`:942, 948`); hard-coded `-56.574` ⁸Be energy inside a ⁹Be S_n print (`:3575`). |
| `temp.py` (2493 lines) | A later "V3.4" rewrite of Module 04 | Same bank | **Does not run** | Fails to parse at line 2477 because a console log and traceback are pasted after `main()`. It also has a real `NameError`: `sp7_b` is used at `:2295-2300` but only `sp7_bz` and `sp7_bx` are defined (`:2289`). |

- **File dependencies:** none at runtime. The pipeline is chained by copy-paste: `M00` prints the bank, and `M03`, `M04` and `temp.py` embed a byte-identical copy.
- **Cost:** not measured. The monograph claims about 20 minutes total on one CPU (`NG.tex:1153`). The `M04` comment says Section 20 alone takes about 4 minutes (`:3587`). The log pasted in `temp.py` shows 1636 s elapsed by stage 3 of 4 before the crash.
- **Upstream coverage:** the repo's README, docs, CI and tests never mention the Nuclear Geometry folder or these scripts.

## D. Lean content touching atomic/nuclear observables

`c`, `l_p`, `hbar` are numeric SI definitions (`AT/Model.lean:38-40`). `α`, `m_e`, `m_W` are free real variables (`AT/Applications/WavesForces.lean:389`). There are no nucleon masses, and no trefoil, proton, neutron, deuteron or helium declarations in any Lean file, including the v6.1 draft.

| Theorem | Hypotheses | Conclusion | Number? |
|---|---|---|---|
| `interaction_hierarchy_gravity` (`WavesForces.lean:400`) | definitions only | `F_fund l_p = c⁴/G` | Identity |
| `interaction_hierarchy_weak` (`:409`) | `R_W = ħ/(m_W c)` | `F = m_W²c³/ħ` | Symbolic |
| `interaction_hierarchy_strong` (`:427`) | `L_crit = αħ/(m_e c)` | `F = m_e²c³/(α²ħ)` | Symbolic |
| `interaction_hierarchy_em` (`:447-467`) | `a_0 = ħ/(α m_e c)`, `L_crit` as above, `m_e ≠ 0`, `α ≠ 0` | `F(a_0) = α²m_e²c³/ħ`; `α·F(a_0) = α³…`; ratio `= α⁴` | Symbolic |
| `action_constant_identity` (`:~340`) | `mc² = κc/(2πr)`, `r = ħ/(mc)` | `κ = 2πħ` | Identity |
| `rydberg_energy_quantization` (`FutureTargets.lean:589`) | `r_n = n²r_1`, circulation; `n : ℝ` | `v_n = v_0/n`; pressure ∝ 1/n² | No |
| `dirac_moment_and_magnetic_anomaly` (`:637-642`) | **`a_e = α/(2π)` is a hypothesis** | Substitution | No |
| `kinematic_origin_of_charge` (`:607`), `coulomb_phase_flux_and_force_constant` (`:544`) | Force-equality hypotheses | `e_τ² = 4π·ε_τ·ħcα`; `K_τ = αħc` | Symbolic |
| `alpha_decay_wkb_mapping` (`:258-273`) | `T = exp(−WKB)` supplied | `√(−U₀₀) = α_s`, `T > 0`, `log T = −WKB` | No barrier, no half-life |
| `su3_mass_gap_transition` (`:~680`) | Ordering hypotheses | `5+3=8`, `1 ≤ De` | No |
| `topological_yield_limit` (`MechanicsMass.lean:433`) | Compton = Schwarzschild | `M = M_P/√2` | Symbolic |
| "Schwinger" block (`Electromagnetism.lean:171-409`) | — | 4×4 eigenvalue algebra (1 ± i roots) | Not the electron anomaly |

- **v_s = √α·c:** the monograph's base premise Π_shear = αP_c exists in Lean only as a *definition*, and only in the unmodularized drafts (`AT/Asymmetric Tensor v6.1.lean:480-485`, theorem at `:545`). It is not in the production modules.
- **Upstream's own framing:**
  - `README.md:150-156`: the checks "do not establish empirical validity."
  - `docs/force-hierarchy.md:24-26`: the proof "does not independently establish the physical model."
  - `docs/formalization-status.md:104-112` defines Algebra / Conditional model / Specification target; `:179` puts §14 under "Conditional models and algebra"; `:181` says of the Rydberg theorem that it "accepts `n_integer : ℝ` and assumes energy equals pressure."
  - `docs/equation-coverage.md:480` labels the Rydberg entry `conditional_implication`; `:462` labels alpha decay `specification_target`. That ledger describes an older source revision.

## E. Traps for a benchmark

1. **"Five constants" is not what the Part II code uses.** Empirical μ_p and μ_n enter the Breit–Fermi term in every channel of the bank (`M00:372-377`) and σ_th (`M00:446`; `M03:391`). `r_Ep` and `⟨r²⟩_n` are hard-coded copies of Module 01 outputs, so a change to Module 01 does not propagate.
2. **`b_core = 1.43` fm is outside the parameter ledger** (`M04:275, 1191`; `NG.tex:1492`). A (0s)⁴ Gaussian at b = 1.43 with r_Ep = 0.8195 gives r_E = 1.690 fm by my arithmetic, exactly the quoted GCM ⁴He radius. No scan over b appears in the script, so whether −28.24 MeV is a variational minimum in b is not shown. Many p-shell results inherit it.
3. **The headline −0.19% ⁴He figure is the single-configuration LOCV-healed GCM value.** The correlated-Gaussian solver with the same interaction gives −25.95 (−8.3%).
4. **The "Full A=1 model" column is a four-parameter fit to four data** (`M01:2432-2520`), with "+0.00%" and the "Static Circ. Fwd" numbers hard-coded as strings. Only the forward column is a parameter-free computation.
5. **Selective mixing of empirical and model moments in A=7.** μ(⁷Li) and μ(⁷Be) use empirical nucleon moments; B(M1; ⁷Li) uses the model μ_p; B(M1; ⁷Be) uses the empirical μ_n; τ uses the experimental γ energy.
6. **Neutron charge radius.** The 0.88σ agreement is the Foldy term evaluated with the model μ_n, which is 7.6% low. With the experimental μ_n the same formula gives −0.1266 fm² (my arithmetic).
7. **Restated inputs presented as results.** E_d ("exact 3D CG match"), the 2223.3 keV line ("0.00%"), a_np, and E_virt ("0.0%").
8. **Residuals quoted on differences only.** The mirror split is +0.71%, but each A=3 energy is 4.3–4.8% underbound. Using standard capture energies of about 6257 and 5493 keV (my knowledge, not in the source), the model's 5886 and 5117 keV lines are each about 6–7% low.
9. **Different reference values for the same observable.** r_M(p) is compared to 0.776(34) in the forward table and to 0.851(26) "PDG" in the inverse table (`NG.tex:575` vs `:1225`). r_E(⁸Be) is 3.223 "res." in the monograph but compared against 3.000 in code (`M04:1378`).
10. **Scripts and monograph are out of sync.** The `.tex` is V3.3, November 2026, with 18 sections.
    - `M04`'s header says "Sections 18–19, December 2026" and includes Section 19/20 runners giving a different ¹²C energy (−92.310 MeV in the docstring), with "+0.14%" and "−6.4%" hard-coded in print strings (`M04:2762-2763`).
    - `M02`'s header cites a "Section 14.1" that is something else in the `.tex`.
    - `temp.py` is a broken V3.4 draft with yet other numbers.
    - Any benchmark must pin which function's output is "the claim".
11. **Internal text inconsistencies.** ⁴He GCM is −28.262 in `NG.tex:1451` but −28.242 in `:1508`; only −28.242 matches the stated −0.19%. κ_Hooke is quoted as 155.3 MeV/fm² (`:1347`), while the formula with the stated constants gives 155.44 (my arithmetic).
12. **Key "derived" inputs cannot be traced inside the snapshot.** G_M = (9/10)√α·ħc, κ_Hooke = αM_n³c⁴/ħ², and the "De = 3" radius r_e/3 are cited to ref [24] "Box 39 Eq. 176 / Box 15 Eq. 43 / Sec. 40". The vendored Cheat Sheet is a 41-box condensed version and contains none of "9/10", "r_e/3", "De = 3", "rung" or a Hooke constant with M_n³. It does contain v_s = c√α (`Cheat:333`) and m_π = 2m_e/α (`Cheat:348`). Inference: the full Zenodo manual may contain them.
13. **Two different pion scales coexist.** 137.15 MeV sets every Yukawa range; 140.05 and 136.00 MeV are used only for the charge-dependence correction.
14. **Stability-sign claims have thin margins on hand-picked bases.** ⁹Be is bound by +0.022 MeV and ⁶Li by +0.132 MeV; ⁸Be is unbound by −0.884 MeV vs −0.092 experimentally. The source itself reports that adding its ΔT_drag operator flips ⁸Be to bound (`NG.tex:1646`).
15. **B(E2) forks.** `run_be2_amt_probe` prints bare, "Plebanski", "AMT √(1+S)" and "AMT (1+S)" side by side (`M04:1735-1741`); the monograph reports the Plebanski one.
16. **Sign and unit conventions.** Energies are total binding energies as negative MeV. A negative residual % means underbound. Part I "static V" values of hundreds of MeV are not binding energies. All nuclear r_E values embed the model proton radius 0.8195 fm, not 0.84075.
17. **"Zero-free-parameter" in the title applies only to A=1.** The monograph itself declares 4 fitted couplings in Part I and 2 in Part II (`NG.tex:134, 1143`). The monograph calls the solver "deterministic, RNG-free" in its Part I section (`NG.tex:906`); `M03`'s ⁴He basis uses a seeded RNG.
18. **Lean gives no support to the nuclear numbers.** There are zero nuclear declarations. The α-dependent premise lives only in draft files as a definition. `a_e = α/2π` and the Rydberg scalings are hypotheses, not conclusions.
19. **`docs/force-hierarchy.md` is stale.** It names `interaction_hierarchy_em_strong_ratio`, `interaction_hierarchy_em_scaled_algebra` and `tests/ForceHierarchy.lean`. The current production theorem is the single three-conjunct `interaction_hierarchy_em`, and the test file exists only under `tests/archive/v2/`.
