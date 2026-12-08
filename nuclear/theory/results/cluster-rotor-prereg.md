# Preregistration: machine #3 `cluster-rotor`

Frozen 2026-12-07, **before** any measured E(2⁺₁), B(E2), spectroscopic Q(2⁺) or conventional β₂
value for these nuclei was read from the repository or fetched. The ENSDF/model reading code
exists but has not been run. Code pinned by hash (this commit holds only this file):
[`cluster_rotor.py`](../machines/cluster_rotor.py) sha256 `365251548d527608ba7010cdd603c3c404257ca4b007e339101038411ad1f853`,
[`cluster_rotor_score.py`](../machines/cluster_rotor_score.py) sha256 `1087e812e26cb8a886a66672582788dbf930311655f382aeae01b19c38b59d29`
(the scorer has never been executed; if it has a bug, the fix is disclosed in the results and
must not change the rules below). Input geometry: machine #1
`nuclear/cards/data/derived/alpha-bond-geometry.json` sha256 `d8eeadfb3c49e196f010098e5913da66807ead81b0ba2f73b255680dedc22bad`.
Spec: [machines.md, row 3](../machines.md). Upstream pin `d2bda8d`.

**What I had seen before freezing (disclosure).** NG's own ¹²C statements: E_γ(2⁺₁) = 4272.5 keV
at −3.73 % (so experiment ≈ 4.44 MeV), bare B(E2↓) 9.29 → 7.73 e²fm⁴ against 7.80(16) e²fm⁴
experiment (NG L1219–1226); ⁸Be 2⁺ at 3029 keV (NG L1204). Textbook knowledge that ¹²C, ²⁰Ne,
²⁴Mg, ²⁸Si have collective 2⁺ states of order 1.4–4.4 MeV and that rigid-body moments of
inertia overestimate real ones. No repo measured file was opened for E2 data.

## 1. Inputs

| Input | Value | Source |
|---|---|---|
| α-centre coordinates | machine #1 FCC central-shell geometry, d₀ = 4.20 fm, n = 2…25 | alpha-bond-geometry.json (A29) |
| α charge | 2e at each α centre (point charge = exact multipole of a spherical α) | NG L1351 (α = 2p2n, 0⁺) |
| M_α | 2M_p + 2M_n + E_α = 3727.43 MeV, E_α = −28.243 MeV | NG L934, M04 L46/L3183 |
| ħc | 197.3269804 MeV fm | NG L152 |
| Σ̄ (Plebanski) | 0.240 for every nucleus → T₂² = (5/5.48)² = 0.8325 | NG L1226 (¹²C value; A13 placeholder (a)) |
| Plebanski law | B_obs = (5/(5 + 2Σ̄))² B_bare | NG L1143–1144, L1167 |
| R₀ (β₂ only) | 1.2 A^(1/3) fm | conventional (Raman convention); not theory |
| Radius scale s | 0.794 (see §2) | measured charge radii of ¹²C…²⁸Si only |

No E(2⁺), B(E2) or Q(2⁺) value enters any prediction. Nothing is fitted to E2 data.

## 2. The 15–21 % radius defect: decision

Machine #1 puts α centres at the V_BO minimum, 4.20 fm apart, so its charge radii are 15–21 %
too large. Q₀ ∝ R², B(E2) ∝ R⁴ and E(2⁺) ∝ 1/R² inherit this amplified.

- **Primary = raw geometry (s = 1).** It is what the theory as built by machine #1 says, with zero
  measured input. The score is a test of that whole chain.
- **Secondary = scaled geometry**, coordinates × s, with one global s fixed from charge radii only:
  s = median over ¹²C, ¹⁶O, ²⁰Ne, ²⁴Mg, ²⁸Si (machine #1's calibration set, A ≤ 28) of
  √(r_meas² − r_E(α)²)/rms(α centres), r_E(α) = 1.690 fm (theory, A30). Values: 0.7430, 0.8183,
  0.8206, 0.7941, 0.7736 → **s = 0.794** (computed and checked at run time). Effect, by
  construction: Q₀ × 0.631, B(E2) × 0.398 (−0.92 in ln), E(2⁺) × 1.586. The scaled variant is
  labelled "uses measured radii" and is never written to `cards/data/derived/`.

## 3. Method (frozen)

- Intrinsic quadrupole tensor Q_ij = Σ_α 2e(3x_i x_j − r²δ_ij) in the centre-of-mass frame.
  Q₀ ≡ √(⅔ Q_ijQ_ij) (equals Q_zz for an axial shape), sign + if the largest-|·| eigenvalue is
  positive (prolate); γ = ⅓ arccos(4q₁q₂q₃/Q₀³).
- Rigid inertia of point α masses, I_ij = M_α Σ(r²δ_ij − x_i x_j) (α blocks are 0⁺ and do not
  rotate about their own centres).
- Rotor H = ½ Σ (I⁻¹)_kl J_k J_l on the J = 2 space (body-frame traceless symmetric tensors T).
  Self-test: reproduces the closed-form asymmetric-top J = 2 levels to 10⁻¹⁰.
- **Boson symmetry:** α blocks are identical 0⁺ bosons, so allowed rotor states satisfy
  gTgᵀ = T for every proper rotation g that permutes the α centres (group found numerically;
  cross-checked by brute-force permutation for n ≤ 8). If no J = 2 tensor survives, the model
  has **no 2⁺ in its ground band** (tetrahedral ¹⁶O, cubic ⁵²Fe and ⁷⁶Sr). Collinear (⁸Be): K = 0 only.
- **E(2⁺₁) = lowest symmetry-allowed J = 2 eigenvalue (primary rule)**. B(E2; 2⁺₁ → 0⁺)_bare =
  ⟨T, Q⟩²/(24π) (= Q₀²/16π for axial K = 0), summed over an exactly degenerate lowest pair.
  B_obs = 0.8325 × B_bare.
- Secondary rule "strongest": the J = 2 state with the largest B(E2) to the ground state.
- β₂ = √(5π) Q₀ /(3 Z R₀²) (Raman convention; first order).
- **Scope:** N = Z = 2n, n = 2…25 (⁴He has no rotor). Other nuclei are out of scope: the theory
  gives block partitions (A8) but no coordinates for non-α blocks, so there is no geometry to
  rotate.

## 4. Frozen predictions (raw = primary; Plebanski applied in B_obs)

Q₀ in e fm², E in keV, B in e²fm⁴. G = order of the proper-rotation group; "—" = no 2⁺ in the band.

| Nucleus | G | Q₀ raw | γ° | β₂ raw | E(2⁺) raw | B_obs raw | E / B_obs strongest (raw) | E(2⁺) scaled | B_obs scaled |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| ⁸Be | ∞ | +35.28 | 0 | +2.02 | 3553.3 | 20.61 | same | 5636.2 | 8.19 |
| ¹²C | 6 | −35.28 | 60 | −1.03 | 3553.3 | 20.61 | same | 5636.2 | 8.19 |
| ¹⁶O | 12 | 0 | — | 0 | — | — | — | — | — |
| ²⁰Ne | 1 | +77.62 | 0 | +0.97 | 846.0 | 99.77 | same | 1341.9 | 39.66 |
| ²⁴Mg | 1 | +93.34 | 19.1 | +0.86 | 648.2 | 119.39 | same | 1028.1 | 47.45 |
| ²⁸Si | 1 | −100.80 | 60 | −0.72 | 526.4 (K=2 pair) | 0.00 | 690.9 / 168.27 | 835.0 | 0.00 |
| ³²S | 1 | −129.93 | 31.9 | −0.74 | 400.9 | 147.52 | same | 635.8 | 58.63 |
| ³⁶Ar | 4 | −133.28 | 60 | −0.62 | 432.2 | 294.18 | same | 685.5 | 116.92 |
| ⁴⁰Ca | 1 | −118.07 | 38.6 | −0.46 | 289.0 | 75.06 | 350.0 / 155.81 | 458.4 | 29.83 |
| ⁴⁴Ti | 1 | −111.70 | 44.1 | −0.37 | 255.9 | 38.67 | 299.0 / 167.99 | 406.0 | 15.37 |
| ⁴⁸Cr | 2 | −76.43 | 60 | −0.22 | 233.7 (K=2 pair) | 0.00 | 256.9 / 96.76 | 370.6 | 0.00 |
| ⁵²Fe | 24 | 0 | — | 0 | — | — | — | — | — |
| ⁵⁶Ni | 4 | +131.05 | 0 | +0.29 | 180.2 | 284.43 | same | 285.9 | 113.05 |
| ⁶⁰Zn | 2 | −132.72 | 52.9 | −0.27 | 160.9 | 11.07 | 180.2 / 280.68 | 255.2 | 4.40 |
| ⁶⁴Ge | 3 | −26.46 | 60 | −0.05 | 152.8 | 11.59 | same | 242.4 | 4.61 |
| ⁶⁸Se | 2 | +150.10 | 5.5 | +0.24 | 128.0 | 366.23 | same | 203.0 | 145.56 |
| ⁷²Kr | 4 | −148.95 | 60 | −0.22 | 127.9 | 367.45 | same | 202.9 | 146.04 |
| ⁷⁶Sr | 24 | 0 | — | 0 | — | — | — | — | — |
| ⁸⁰Zr | 1 | +201.10 | 0 | +0.25 | 94.2 | 669.76 | same | 149.5 | 266.20 |
| ⁸⁴Mo | 1 | +334.88 | 5.2 | +0.38 | 83.7 | 1827.52 | same | 132.7 | 726.35 |
| ⁸⁸Ru | 3 | +452.23 | 0 | +0.48 | 75.9 | 3387.10 | same | 120.4 | 1346.20 |
| ⁹²Pd | 1 | +433.22 | 17.0 | +0.42 | 71.2 | 2609.98 | same | 112.9 | 1037.34 |
| ⁹⁶Cd | 1 | +444.25 | 21.6 | +0.41 | 66.8 | 2434.70 | same | 106.0 | 967.67 |
| ¹⁰⁰Sn | 2 | −463.52 | 41.2 | −0.40 | 63.0 | 901.72 | 74.0 / 2656.62 | 99.9 | 358.39 |

Full output: `python3 -B nuclear/theory/machines/cluster_rotor.py --predict`.

Expectations stated now: E(2⁺) will be far too low above ¹²C (rigid point-α inertia with
4.2 fm spacing is large), and raw B(E2) too large by roughly the R⁴ factor (~×2.5).

## 5. Comparators (read only after this commit)

- **Measured (primary source):** in-repo ENSDF adopted levels/gammas
  (`nuclear/cards/data/ensdf/levels.csv.gz`, `gammas.csv.gz`). 2⁺₁ = lowest excited level with
  Jπ exactly `2+` or `(2+)` (tentative flagged). B(E2↓) = `b_e2_wu` of the γ from that level to
  the ground state × 0.05940 A^(4/3) e²fm⁴ (Weisskopf unit). Limits or non-numeric entries are
  reported, not scored.
- **Measured (secondary):** Pritychenko et al., ADNDT 107 (2016) 1, if a verifiable copy can be
  fetched; used only to fill a missing ENSDF B(E2) and flagged; cited only for what was checked.
- **Conventional:** β₂ from FRDM2012, HFB-24, BSkG3 (`nuclear/cards/data/models/`), turned into
  B(E2↓) = (1/5)(3ZR₀²|β₂|/4π)². This mixes conventions (models README warns) and is flagged.
  No conventional E(2⁺) table is in the repo, so E(2⁺) has no conventional comparator here.
- **NG's own ¹²C numbers** (4272.5 keV, 7.73 e²fm⁴) are quoted beside ours, not scored.
- Secondary sign test: sign of Q₀ vs the sign implied by measured spectroscopic Q(2⁺₁)
  (rotor K = 0: Q_spec = −(2/7)Q₀) where `moments.csv` has one, and vs FRDM2012/HFB-24 β₂ sign.

## 6. Metrics and grades (frozen)

- B(E2): r = ln(B_pred/B_meas). **hit** |r| ≤ ln 1.5; **near** |r| ≤ ln 3; else **miss**.
  Predicted zero or no 2⁺ where a 2⁺₁ with B(E2) is measured → **miss (absent)**.
- E(2⁺): x = (E_pred − E_meas)/E_meas. **hit** |x| ≤ 0.20; **near** |x| ≤ 0.50; else **miss**;
  no predicted 2⁺ → **miss (absent)**.
- Summaries per variant: n, median |·|, rms, mean (bias), over nuclei with a prediction; absent
  counts separately.
- Per-nucleus win/loss for B(E2): primary vs each conventional model, smaller |r| wins.
- **Error model (primary only, for the derived JSON):** calibration A ≤ 28, held-out A ≥ 32
  (same split as machine #1). unc(E) = q₆₈(|x|, calibration) × E; unc(B) =
  (exp(q₆₈(|r|)) − 1) × B. Held-out coverage reported. Cards in the calibration set get
  `unc_calibrated: true`; every value has `in_fit: false` (no E2 datum sets any value).
- **Verdict rule:** the machine "works" for a property if, on held-out nuclei with data, at least
  half are hit or near and it beats at least two of the three conventional β₂ comparators on
  median |r| for B(E2). Otherwise it fails, and the results say which assumption drives it.

## 7. Assumptions introduced (numbered in the results file)

A-CR-1 rigid α geometry from machine #1 (no zero-point motion, no Pauli distortion);
A-CR-2 α = point charge 2e for multipoles; A-CR-3 rigid point-α inertia; A-CR-4 rigid
asymmetric-rotor Hamiltonian; A-CR-5 boson-symmetry selection of allowed 2⁺ states and the
"lowest allowed" rule; A-CR-6 Σ̄ = 0.240 for every nucleus (A13 (a); A13 (b) not built);
A-CR-7 β₂ convention (R₀ = 1.2 A^(1/3)).
