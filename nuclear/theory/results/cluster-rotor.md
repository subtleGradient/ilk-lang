# Machine #3 `cluster-rotor`: results

**Verdict: fails on both properties under the preregistered rule.** On held-out nuclei
(A ≥ 32), 3 of 11 B(E2) values are hit or near (rule: at least half), and the median |ln ratio|
is 1.02 against 0.56–0.71 for the three conventional β₂ tables (rule: beat at least two). No
held-out E(2⁺) is hit or near (0/16). The rigid α-cluster rotor does well only where cluster
physics is known to work: ⁸Be/¹²C energies (+17 %, −20 %), and ²⁰Ne/²⁴Mg/⁶⁸Se B(E2) (within
×1.5, beating every conventional table on ²⁰Ne and ²⁴Mg). Above ²⁴Mg the rigid-rotor energies
are 3–12× too low, and the FCC geometry makes shapes that have little to do with measured
deformation.

- Prereg: [cluster-rotor-prereg.md](cluster-rotor-prereg.md), commit **`59bfe55`**, made before
  any E2 data was read. Spec: [machines.md, row 3](../machines.md).
- Code: [`cluster_rotor.py`](../machines/cluster_rotor.py) (sha256 `365251548d52…`, unchanged
  since the prereg) and [`cluster_rotor_score.py`](../machines/cluster_rotor_score.py) (changed
  after the prereg; fixes are listed under "Deviations").
- Outputs: [`cluster-rotor.csv`](cluster-rotor.csv) (every nucleus × {raw, scaled}),
  [`cluster-rotor-metrics.json`](cluster-rotor-metrics.json), and
  `nuclear/cards/data/derived/cluster-rotor-{e2plus,be2,q0,beta2}.json` (primary variant only).
- Run: `python3 -B nuclear/theory/machines/cluster_rotor.py --score` (stdlib, about 0.1 s for all
  24 nuclei).
- **Commit note:** coordinator commit `995113f` swept my in-progress files into its own commit
  (`cluster_rotor*.py`, `cluster-rotor.csv`, `-metrics.json`, `derived/cluster-rotor-*.json`).
  The prereg `59bfe55` predates it, so preregistration order holds. Later changes to those
  files are ordinary diffs.

## What was computed

The machine takes the α-centre coordinates from machine #1 (FCC, 4.20 fm spacing, A29) and
treats each α as a point charge 2e and a point mass M_α. From these it builds the intrinsic
quadrupole tensor and the rigid inertia tensor, and solves the rigid asymmetric-rotor J = 2
problem. It keeps only the states that are symmetric under the rotations that permute the
(bosonic) α's. E(2⁺₁) is the lowest allowed J = 2 level, and B(E2↓) = ⟨T,Q⟩²/24π times the
Plebanski factor T₂² = 0.8325 (Σ̄ = 0.240, NG L1143, L1226). Details and frozen predictions are
in prereg §3–4.

**Measured data.** E(2⁺₁) and B(E2↓) come from in-repo ENSDF (`b_e2_wu` × 0.05940 A^(4/3)). Cross-check
against Pritychenko, Birch, Singh, Horoi, *Tables of E2 transition probabilities from the
first 2⁺ states in even–even nuclei*, ADNDT 107, 1 (2016), arXiv:1312.5975v8 (Table 3,
"Adopted"; TeX source fetched 2026-12-07, sha256 of the e-print `721cc0a8…`). For the 15 α-conjugate
nuclei where both sources give a value, ENSDF and Pritychenko agree within |Δln B| ≤ 0.08, except
⁵⁶Ni (ENSDF 73.8 vs 90.6 e²fm⁴, Δln = −0.21). Pritychenko fills no gap: it has no B(E2) where
ENSDF has none (⁶⁰Zn, ⁸⁰Zr…⁹²Pd), and ⁵²Fe is in ENSDF but not in Pritychenko. With
Pritychenko values, one primary grade changes: ²⁰Ne moves from near (r = +0.42) to hit
(r = +0.40, the threshold is ln 1.5 = 0.405). ⁸⁰Zr…⁹²Pd 2⁺ assignments are tentative `(2+)`.

## Results table

x = (E_pred − E_meas)/E_meas. r = ln(B_pred/B_meas), with B in e²fm⁴ (B(E2; 2⁺₁ → 0⁺)).
"Raw" is the primary variant (theory geometry, no measured input). "Scaled" multiplies the
coordinates by s = 0.794, a factor taken from charge radii (prereg §2). Conventional
r values use |β₂| → B(E2) in the Raman convention (R₀ = 1.2 A^(1/3)). "β=0" means the table
gives a spherical shape, so it predicts no E2 strength. The set column marks the error-model
split: calibration (cal) or held out (held).

| Nucleus | set | E(2⁺) raw | E(2⁺) meas | x raw | x scaled | B_obs raw | B meas | r raw | r scaled | r FRDM | r HFB-24 | r BSkG3 | grade B / E (primary) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ⁸Be | cal | 3553 | 3030 | +0.17 | +0.86 | 20.6 |  |  |  |  |  |  | · / hit |
| ¹²C | cal | 3553 | 4440 | −0.20 | +0.27 | 20.6 | 7.6 | +1.00 | +0.08 |  |  |  | near / hit |
| ¹⁶O | cal | — | 6917 |  |  | — | 7.4 | absent | absent | −7.10 | β=0 | −0.83 | miss (absent) / miss (absent) |
| ²⁰Ne | cal | 846 | 1634 | −0.48 | −0.18 | 99.8 | 65.5 | +0.42 | −0.50 | −1.35 | −2.45 | −1.80 | near / near |
| ²⁴Mg | cal | 648 | 1369 | −0.53 | −0.25 | 119.4 | 86.6 | +0.32 | −0.60 | −0.87 | −1.77 | −0.88 | hit / miss |
| ²⁸Si | cal | 526 | 1779 | −0.70 | −0.53 | 0 | 66.7 | absent | absent | −0.25 | −0.63 | −0.63 | miss (absent) / miss |
| ³²S | held | 401 | 2231 | −0.82 | −0.71 | 147.5 | 59.7 | +0.90 | −0.02 | −0.69 | −0.79 | −0.79 | near / miss |
| ³⁶Ar | held | 432 | 1970 | −0.78 | −0.65 | 294.2 | 57.9 | +1.63 | +0.70 | +0.02 | −0.37 | −0.91 | miss / miss |
| ⁴⁰Ca | held | 289 | 3904 | −0.93 | −0.88 | 75.1 | 17.9 | +1.43 | +0.51 | β=0 | −2.73 | β=0 | miss / miss |
| ⁴⁴Ti | held | 256 | 1083 | −0.76 | −0.63 | 38.7 | 147.6 | −1.34 | −2.26 | β=0 | −3.14 | −1.75 | miss / miss |
| ⁴⁸Cr | held | 234 | 752 | −0.69 | −0.51 | 0 | 294.3 | absent | absent | −0.89 | −0.94 | −0.61 | miss (absent) / miss |
| ⁵²Fe | held | — | 849 |  |  | — | 163.7 | absent | absent | −1.33 | +0.32 | +0.25 | miss (absent) / miss (absent) |
| ⁵⁶Ni | held | 180 | 2701 | −0.93 | −0.89 | 284.4 | 73.8 | +1.35 | +0.43 | β=0 | +0.19 | +0.32 | miss / miss |
| ⁶⁰Zn | held | 161 | 1004 | −0.84 | −0.75 | 11.1 |  |  |  |  |  |  | · / miss |
| ⁶⁴Ge | held | 153 | 902 | −0.83 | −0.73 | 11.6 | 410.6 | −3.57 | −4.49 | −0.44 | −0.14 | −0.06 | miss / miss |
| ⁶⁸Se | held | 128 | 854 | −0.85 | −0.76 | 366.2 | 445.1 | −0.20 | −1.12 | −0.08 | +0.22 | +0.22 | hit / miss |
| ⁷²Kr | held | 128 | 710 | −0.82 | −0.71 | 367.5 | 1014.2 | −1.02 | −1.94 | +0.19 | −0.57 | −0.21 | near / miss |
| ⁷⁶Sr | held | — | 262 |  |  | — | 2294.7 | absent | absent | −0.26 | −1.29 | −0.12 | miss (absent) / miss (absent) |
| ⁸⁰Zr | held | 94 | 289 (2⁺)? | −0.67 | −0.48 | 669.8 |  |  |  |  |  |  | · / miss |
| ⁸⁴Mo | held | 84 | 444 (2⁺)? | −0.81 | −0.70 | 1827.5 |  |  |  |  |  |  | · / miss |
| ⁸⁸Ru | held | 76 | 616 (2⁺)? | −0.88 | −0.80 | 3387.1 |  |  |  |  |  |  | · / miss |
| ⁹²Pd | held | 71 | 874 (2⁺)? | −0.92 | −0.87 | 2610.0 |  |  |  |  |  |  | · / miss |
| ⁹⁶Cd | held | 67 |  |  |  | 2434.7 |  |  |  |  |  |  | · / · |
| ¹⁰⁰Sn | held | 63 |  |  |  | 901.7 |  |  |  |  |  |  | · / · |

Q₀, γ and β₂ per nucleus are in prereg §4 and in `cluster-rotor.csv`. NG's own ¹²C values, for
reference: 4272.5 keV (−3.7 %) and B_obs 7.73 e²fm⁴ from bare 9.29 (NG L1219–1226). The bare
value corresponds to a triangle side d = (4π·9.29)^¼ = 3.30 fm. The scaled side is
0.794 × 4.20 = 3.33 fm. So NG's own ¹²C geometry is about 0.79× the machine #1 spacing,
consistent with the radius defect.

### Summaries (all variants)

| Variant | B(E2): n, median abs(r), rms, mean r, absent | E(2⁺): n, median abs(x), mean x, absent |
|---|---|---|
| **raw + T₂, lowest state (primary)** | 11, **1.02**, 1.48, +0.09, 5 | 19, **0.81**, −0.70, 3 |
| raw bare, lowest | 11, 1.16, 1.51, +0.27, 5 | 19, 0.81, −0.70, 3 |
| raw + T₂, strongest-E2 state | 13, 1.00, 1.45, +0.23, 3 | 19, 0.81, −0.69, 3 |
| scaled + T₂, lowest | 11, 0.60, 1.70, −0.84, 5 | 19, 0.71, −0.52, 3 |
| scaled bare, lowest | 11, 0.70, 1.62, −0.65, 5 | 19, 0.71, −0.52, 3 |
| scaled + T₂, strongest | 13, 0.70, 1.59, −0.70, 3 | 19, 0.71, −0.51, 3 |
| FRDM2012 β₂ → B(E2) | 12, 0.56, 2.17, −1.09, 3 (β = 0) | no E(2⁺) in table |
| HFB-24 β₂ → B(E2) | 14, 0.71, 1.48, −1.01, 1 | no E(2⁺) in table |
| BSkG3 β₂ → B(E2) | 14, 0.62, 0.86, −0.56, 1 | no E(2⁺) in table |

Per-nucleus B(E2) wins for the primary variant against each conventional table: 5 of 15 against FRDM2012,
5 of 15 against HFB-24 (one tie, both absent: ¹⁶O), 5 of 15 against BSkG3. The wins are ²⁰Ne and ²⁴Mg against all three
tables, plus some of ⁴⁰Ca, ⁴⁴Ti and ⁵⁶Ni where a table predicts β = 0 or is worse.

**Earned error bars (primary, written to the derived JSON).** Calibration A ≤ 28 gives
q₆₈ |r| = 0.63 (3 nuclei: ¹²C, ²⁰Ne, ²⁴Mg) and q₆₈ |x| = 0.51 (5 nuclei). Held-out coverage is
1/11 for B(E2) and 0/16 for E(2⁺). These error bars are far too narrow off the calibration set,
so treat the derived values as unreliable beyond A = 28.

**Shape sign (secondary).** Measured Q_spec(2⁺₁) exists for ¹²C, ²⁰Ne, ²⁴Mg, ²⁸Si and ³²S.
Sign of Q₀ agrees for the cluster rotor in 4/5 cases (³²S is predicted oblate but is prolate). FRDM2012
agrees in 4/4 (it gives no value for ¹²C), HFB-24 in 2/4. The ¹²C oblate sign is automatic for any
3α triangle.

## Where it wins, where it loses

**Wins.**

- **⁸Be and ¹²C energies.** Within 20 % with zero inputs from E2 data. The dimer and the triangle have
  the same perpendicular moment of inertia, M_α d²/2, so both give 3553 keV.
- **sd-shell B(E2) from raw geometry.** ²⁰Ne +0.42 and ²⁴Mg +0.32 beat all three mean-field β₂
  tables, which underpredict light-nucleus collectivity by factors of 2–12 here. ⁶⁸Se (−0.20) is a hit.
- **The radius-scaled geometry** (not a prediction: it uses measured radii) brings B(E2) to a
  median |r| of 0.60, level with the conventional tables. ¹²C (+0.08) and ³²S (−0.02) are
  essentially exact.
- **Symmetry.** The boson-symmetry rule correctly says a tetrahedral ¹⁶O has no 2⁺ in its
  ground band: its rotor band is 0⁺, 3⁻, 4⁺. The measured ¹⁶O 2⁺₁ at 6.9 MeV is indeed not a
  ground-band rotor state.

**Losses.**

- **E(2⁺) above ²⁴Mg: every held-out nucleus misses, with a mean x of −0.70.** A rigid body of point α's
  4.2 fm apart has a moment of inertia several times the empirical one. Real nuclei rotate far
  less rigidly, because of pairing and superfluidity. Scaling only partly helps (mean x of −0.52).
- **Shapes from FCC central-shell growth are wrong for closed shells.** ⁴⁰Ca and ⁵⁶Ni come out
  deformed (r = +1.43, +1.35), but they are doubly magic. ⁵²Fe and ⁷⁶Sr come out cubic, with no 2⁺,
  but they are collective. ⁶⁴Ge comes out nearly spherical (Q₀ = −26 e fm²), but it is strongly
  collective (r = −3.57).
- **"Lowest allowed state" picks a dark state for oblate ²⁸Si and ⁴⁸Cr.** For a near-axial oblate rigid
  body the K = 2 doublet lies below K = 0, and K = 2 has no E2 strength to the ground state.
  The secondary "strongest-state" rule fixes ²⁸Si (+0.93 → near) but not its energy.
- **NG's own statement at L1351** sets the intrinsic quadrupole to zero (Q₂^int ≡ 0) for the anchors ¹²C, ¹⁶O,
  ²⁸Si, ⁴⁰Ca and ⁵⁶Ni. That contradicts NG's own non-zero ¹²C B(E2) (L1226) and measured ²⁸Si
  (66.7 e²fm⁴). We did not use it. Under that reading, every anchor would be "absent".

## Assumptions (new, A-CR-*) and which ones drive the error

| Id | Assumption | Effect on the error |
|---|---|---|
| A-CR-1 | Rigid α geometry exactly as machine #1 (FCC, d₀ = 4.20 fm, central-shell growth), no zero-point motion | **Dominant for B(E2) and shape.** Q₀ ∝ d², B ∝ d⁴: the radius defect alone is −0.92 in ln B (raw → scaled). The growth rule sets the shape (and the symmetry) above ²⁴Mg. |
| A-CR-2 | Each α is a point charge 2e (exact multipoles for a spherical α) | none at this order |
| A-CR-3 | Rigid point-α moment of inertia | **Dominant for E(2⁺).** It gives the mean x of −0.70, growing with A. |
| A-CR-4 | Rigid asymmetric-top Hamiltonian, no vibration or band mixing | It cannot describe vibrational 2⁺ states (¹⁶O, ⁴⁰Ca, ⁵⁶Ni). |
| A-CR-5 | Boson-symmetry selection; E(2⁺₁) = lowest allowed J = 2 state | Gives "absent" for ¹⁶O, ⁵²Fe and ⁷⁶Sr (symmetry) and for ²⁸Si and ⁴⁸Cr (dark K = 2). |
| A-CR-6 | Σ̄ = 0.240 for every nucleus (A13 option (a); option (b), the per-nucleus wake average, was not built because NG gives no averaging rule and the α interior has Σ ≈ 1.15, L1113) | Small: a uniform −0.18 in ln B. |
| A-CR-7 | β₂ = √(5π)Q₀/(3ZR₀²), R₀ = 1.2 A^(1/3) (Raman). This is the convention used to compare with the model tables, which use their own conventions (models README). | Labels only, plus a convention mismatch in the conventional comparison. |

The older assumptions inherited through the geometry are A1, A8, A11, A13, A27, A28 and A29.

## Deviations from the prereg (all in the scorer, none in the machine)

1. **B ≈ 0 handling.** The K = 2 doublets of ²⁸Si and ⁴⁸Cr give B ≈ 10⁻⁶ e²fm⁴, rounding noise from
   the 10⁻⁴ fm coordinates. The prereg tabulated these as 0.00 and called predicted zero
   "absent". The first scorer run treated them as real numbers (r ≈ −18). The fix treats
   B < 10⁻³ e²fm⁴ as zero.
2. **Win/loss counting.** "Both absent" (¹⁶O against HFB-24) was counted as a model win. It is now a tie.
   The scorer now also reports conventional absent counts.
3. Pritychenko was read only after the ENSDF scoring, as the prereg allowed. It filled no
   gaps. The PNG plot was not made, because matplotlib is not available in this environment.

## What would change the verdict

- **Moments of inertia from the theory's own dynamics**, not rigid bodies. NG's ¹²C energy is a
  pocket-kinetic plus box decomposition (L1219–1225), not ħ²/2I. Generalizing it needs Module 05 (A10).
- **A geometry with the right size.** This needs zero-point motion or overlapping α's in machine #1, so
  that d is about 3.3 fm, and that should come from the theory rather than from the radius scale used here.
- **A placement rule that knows shell closures.** ⁴⁰Ca and ⁵⁶Ni should come out as compact,
  high-symmetry shapes; ⁵²Fe, ⁶⁴Ge and ⁷⁶Sr should come out deformed.
