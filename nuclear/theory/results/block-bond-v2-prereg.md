# Block-bond v2 (machine #1b, iteration 2): preregistration

Written and committed **before** any v2 number was compared with a measured mass or radius.
Task: [block-bond v2 task](../../../.tasks/task-nuclear-cards-block-bond-v2.md). v1 results:
[block-bond.md](block-bond.md) (prereg [block-bond-prereg.md](block-bond-prereg.md), `2d7d9fa`).
Upstream pin `d2bda8d` (NG = `Nuclear Geometry.tex`). Theory-wide gap-fills:
[assumptions](../assumptions.md). New gap-fills are A-BB2-n (section 9). Code:
[`block_bond_v2.py`](../machines/block_bond_v2.py) (model and optimiser), `block_bond_v2_run.py`
(chart driver, cached) and `block_bond_v2_score.py` (scoring and card JSON), both written after this
file. The model file exists at commit time (uncommitted; sha256 `4ce152f1…8c9c` = `4ce152f13aa2698d995a9f05fa02b15d1fd581f12f42d96edd1341ecec768c9c`); its rules are the ones below.

## 0. Disclosure: what was known when this was written

- All v1 results, including the post-hoc diagnostic that restoring α–α Coulomb beyond 6 fm turns
  the A ≥ 200 mean from +78 to −124 MeV, and the v1 lesson that a 0.7 MeV change in ε_2n moves
  ²⁰⁸Pb by 60 MeV.
- The alpha-gas results ([alpha-gas.md](alpha-gas.md)), in particular the "text" vs "ng15" curve
  difference.
- During development (timing and optimiser-convergence tests), the v2 model was run on ²H, ⁶Li,
  ⁷Li, ⁹Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N, ⁴⁸Ca, ⁵⁶Fe, ¹²⁰Sn and ²⁰⁸Pb. Model totals seen: ⁴⁸Ca −460.3,
  ⁵⁶Fe −524.7, ¹²⁰Sn −1188.7, ²⁰⁸Pb −2066.6 MeV (BB2-0). The author knows the measured binding
  energies of these nuclei from general knowledge, so this is a partial look at four heavy cases.
  **The primary rule (section 3, full χ₁/χ₂ form) was chosen before those runs.** Variant
  BB2-clamp was added after the calibration constants (section 3.4) were seen and before any
  chart run. No other rule changed after the test runs.
- No AME table, model table or post-2020 file was read by v2 code before this commit.

## 1. Partition (unchanged from v1, A8)

n_α = min(⌊Z/2⌋, ⌊N/2⌋); leftover (1,1) → d; (1, n′ ≥ 2) → t + (n′−2) n; (z′ ≥ 2, 1) → h +
(z′−2) p; like nucleons pair into 2n/2p, one odd stays n/p; ¹¹Li = 3t ⊕ 2n. Kept identical for
comparability with v1; the optimiser moves blocks, never changes the partition (A-BB2-9).

## 2. Which chart-wide method (task item 2)

NG gives two routes above A = 14: environment-dressed blocks (NG L930–1010: E_I^int(Σ_ext) with
χ₁, χ₂; spectator-dressed V_αα, L958–962; 2B–4B inclusion–exclusion, L1110) and the anchor
⊕/⊖ two-body ladder (NG L1351–1412; Module 05 absent, A10). **We judge the ladder not
implementable as a two-body quantum solve from the text:** its core–block potential
V_core,I^nuc(r), N_osc^min per anchor and the anchor energies E_A₀ for ~25 anchors between ⁵⁶Ni
and ²⁰⁸Pb are not given, and E_A₀ would have to come from this same machine. Our reading
(A-BB2-6) is that block-bond with environment-dependent block energies **is the static,
classical limit of the ladder**: Ĥ = E_A₀ + E_I^int(Σ_core) + ⟨h_rel⟩, where the core-block
relative energy and the immersion shift are lumped into one function of the block's local
immersion Σ_ext, calibrated on the only ladder steps NG computes (A ≤ 14). Pending with
Binyamin: lilalittle/asymmetric-tensor #105, #106.

## 3. Energy rule (primary variant BB2-0)

E(Z,N) = Σ_I E_I(0) + Σ_{α pairs} V(R) + Σ_{other charged pairs} E_C + Σ_{X non-α} E_X^imm +
E_steric. B = −E (MeV, total; AME atomic-mass convention as v1). Block energies E_I(0) as v1
(A11; 2p = 2n + 0.78, A-BB-2).

### 3.1 α–α: recomputed V_BO curve, "text" anchor (A-BB2-1)

V(R) = rows of `cards/data/derived/alpha-gas-vbo-curve.json` (V = e_raw − c, c = 5.09642 MeV),
linear interpolation, for 0.5 ≤ R ≤ 12.42 fm; bare 4αħc/R = 5.7598/R beyond; V(0.5) held below.
**Why "text" and not "ng15":** text is the curve NG's own L1204 numbers describe (minimum,
zero, crest all reproduced to 4 keV), and it is the only one that joins continuously to the
Coulomb tail. ng15 (M04 as coded) is 0.464 MeV/pair deeper at every R **and has no Coulomb
tail**; joining it to Coulomb would put a 0.464 MeV step at 12.42 fm, and dropping the tail
repeats v1's driver 1 (176 MeV missing Coulomb in ²⁰⁸Pb). ng15 is variant BB2-ng15 (ng15 values
inside 12.42 fm, bare Coulomb beyond). V_text minimum: −2.573 MeV at **d₀ = 3.90 fm**.

### 3.2 Coulomb between all other charged blocks (A-BB2-3)

Every pair with Q_I Q_J ≠ 0 except α–α (whose Coulomb is inside V):
E_C = Q_I Q_J αħc erf(R/λ_IJ)/R, λ_IJ = √(2(r_I² + r_J²)/3) (Gaussian charge clouds with the
block charge radii: α 1.690, d 2.208, t 1.821, h 2.006, 2p 2.208, p 0.8195 fm). This replaces
v1's "Coulomb inside ε at contact" bookkeeping: calibration (3.4) removes the Coulomb from NG's
seam energies first, so nothing is counted twice.

### 3.3 Immersion (coordination-dependent contact) energy (A-BB2-4, A-BB2-5)

For each non-α block X:

- Σ_X = σ_c Σ_{J≠X} (B_J/4) s(R_XJ) — additive wakes, NG eq. ambient_stress_at_alpha (L936),
  weighted by the neighbour's baryon number B_J (an α counts 1, a 2n ½, a p ¼).
- s(R) = 1 for R ≤ d₀, V_text(R)/V_text(d₀) clipped to [0, 1] beyond (a block's wake reaches as
  far as the α–α attraction: 0.17 at the FCC second-neighbour distance 5.52 fm, 0 beyond 6.06 fm).
- σ_c = 0.12 per α contact: NG's mean core stress Σ̄ = 0.240 for ¹²C (L1226), where each α has
  two contacts. Consistent with NG's Σ_crit ≈ 0.08 for dineutron binding (L975, L1404): one
  contact already binds a 2n (⁶He).
- Λ̃_X = Σ_X/(1 + Σ_X,0 + Σ_X), Σ_X,0 = 0 for every non-α block (NG states Σ_N,0 ≡ 0 for
  nucleons, L1008; no value for the others).
- **E_X^imm = −S_X(Λ̃_X), S_X = χ₁ Λ̃ − ½ χ₂ Λ̃²** (NG's own form, eqs. alpha_internal_eos and
  b2n_borromean_eos; NG chose Λ̃ ∈ [0, 1) so that this expansion holds for all Σ).
- α blocks are not immersed (χ^(α) = 0, A12): NG's ¹²C ring cohesion −7.558 MeV is matched by
  three V_text contacts (−7.72 MeV) without it.
- X–Y contacts between non-α blocks act through the same wakes (replaces v1's A-BB-4 zero).

### 3.4 Calibration of χ₁, χ₂ — NG numbers only, no measured mass (A-BB2-5)

Seam energy S_NG = E_NG(core) + E_X(0) − E_NG(nucleus) from NG Table L1232–1260, with NG's
bridge counts k = N_br (L1276–1303). The calibration geometry places X at d₀ from k mutually
touching α (k = 1 pair, 2 triangle, 3 tetrahedron), so Σ = kσ_c. The nuclear target is
S_NG + E_C(X, k α) (Coulomb removed because 3.2 adds it back).

| X | points (k: core → nucleus, S_NG MeV) | fit | χ₁ | χ₂ |
|---|---|---|---:|---:|
| n | 1: ⁸Be → ⁹Be 1.034; 3: ¹²C → ¹³C 4.823 | exact, 2 points | 3.8234 | −108.776 |
| d | 1: ⁴He → ⁶Li 1.000; 2: ⁸Be → ¹⁰B 2.763; 3: ¹²C → ¹⁴N 10.180 | least squares, 3 points | −18.503 | −479.198 |
| 2n | 3: ¹²C → ¹⁴C 12.996 | n's shape, scaled | 10.302 | −293.107 |
| t | 1: ⁴He → ⁷Li 2.091 | n's shape, scaled | 10.444 | −297.147 |
| h | 1: ⁴He → ⁷Be 1.104 | n's shape, scaled | 9.489 | −269.952 |
| p, 2p | mirrors of n, 2n (Coulomb explicit) | — | as n, 2n | as n, 2n |

Single-point blocks borrow n's shape (one ratio χ₂/χ₁) because NG's α-complement duality pairs
n↔h, p↔t and 2n↔2p (L1361), and p is the mirror of n. χ₂ < 0 everywhere: NG's light seam
energies are cooperative (per-bridge energy grows with k, as v1 noted), and the fit carries that
into Λ̃. **This is an extrapolation**: the calibration spans Λ̃ ≤ 0.265 (k ≤ 3); bulk blocks reach
Λ̃ ≈ 0.6. Variants BB2-lin and BB2-clamp bracket it.

### 3.5 Steric exclusion (A-BB2-7)

Pairs with at least one non-α block: ½K(d₀ − R)² for R < d₀, K = 100 MeV/fm². α–α pairs: only
V_text's own (soft, ≤ 10.1 MeV) core.

## 4. Geometry: energy minimisation (A-BB2-8)

1. Start: v1's greedy placement on an FCC lattice with nearest-neighbour distance d₀ = 3.90 fm.
2. Simulated annealing on the FCC sites (pool of the 4n_blocks + 80 sites nearest the origin):
   moves are relocate one block to an empty nearest-neighbour site of a random occupied site (60%)
   and swap two blocks of different kinds (40%); Metropolis, T from 3 MeV to 0.02 MeV
   geometrically over max(3000, 200 n_blocks) moves; 3 restarts (first from the running best,
   others from the greedy start), seeds from sha256("nuc-Z-N|r"). Keep the lowest.
3. Continuous relaxation of all block centres from the best lattice state (L-BFGS-B, analytic
   gradient); a relaxed state worse than the lattice state is discarded.
4. Classical static minimum, no zero-point energy (as v1, A29). The optimiser residual is
   estimated on 30 nuclides (every 30th measured A ≥ 40) with 4× moves and 4 restarts and is
   reported as σ_opt.

## 5. Variants

| Variant | change from BB2-0 | fitted | role |
|---|---|---|---|
| **BB2-0** | — | 0 | primary, `derived`, cards |
| BB2-greedy | v1 greedy lattice at d₀ = 3.90, no annealing, no relaxation | 0 | isolates the geometry-optimisation effect |
| BB2-ng15 | α–α curve as M04 codes it (−0.464 MeV/pair inside 12.42 fm); χ unchanged | 0 | curve sensitivity |
| BB2-lin | χ₂ ≡ 0; χ₁ = S_target/Λ̃ at each block's most-saturated NG point (n 18.22, d 46.70, 2n 49.10, t 26.36, h 23.95) | 0 | saturating bracket |
| BB2-clamp | Σ_X capped at 3σ_c (no extrapolation beyond NG's k ≤ 3) | 0 | conservative bracket |
| BB2-s06, BB2-s24 | σ_c = 0.06, 0.24 (χ recalibrated) | 0 | wake-strength sensitivity |
| BB2-dress | + NG's anti-screening terms: α internal +0.78 Σ_α; 2p, h internal +0.78 Σ; α–α Coulomb ×(1 + Σ_spec), Σ_spec = ½(Σ_I + Σ_J) − σ_c s(R_IJ), C(R) = 4αħc erf(R/2.022)/R (NG L944–962); lattice annealing only (no relaxation) | 0 | NG's dressing |
| **BB2-fit** | geometry fixed at BB2-0; 5 linear scale factors refit: α–α nuclear part (V_text − C), immersion of {n,p}, {2n,2p}, {d}, {t,h}; OLS on total B | 5 | like-for-like with LD-refit (k = 5) |

The variants other than BB2-0, BB2-greedy and BB2-fit are run on the measured set and the
post-2020 picks only.

## 6. Data, splits, metrics (as v1 for comparability)

- Truth: AME2020 non-`#` masses, A ≥ 2, 0 < Z < A (2,548 nuclides); `#` values are agreement
  only. B from atomic masses as v1.
- **Split H**: fold = sha256("nuc-Z-N")[0] mod 2, 2-fold. **Split R**: train A ≤ 40, test A > 40.
- Metrics: ΔB = B_model − B_AME (MeV, total), rms / median |ΔB| / mean per A band (2–19, 20–59,
  60–119, 120–199, 200+) and all; even-even / odd-A / odd-odd / N = Z / magic diagnostics as v1.
- **Neutron-excess trend:** mean and rms ΔB in N − Z bins (< 0, 0–9, 10–19, 20–29, 30–39, ≥ 40)
  and the OLS slope of ΔB against I²A (I = (N − Z)/A) for A ≥ 20, the size of a missing
  symmetry term (MeV), for BB2-0, BB2-fit, v1 BB-0 and the liquid drops.
- **Light nuclei:** A ≤ 19 also reported without the 11 nuclides whose NG energies are
  calibration inputs or anchors (⁴He, ⁶Li, ⁷Li, ⁷Be, ⁸Be, ⁹Be, ¹⁰B, ¹²C, ¹³C, ¹⁴C, ¹⁴N).
- **Uncertainty (cards):** per A band, q68 of |ΔB| over the *other* H fold (a card's own value
  never sets its uncertainty); cards without a measured mass use q68 over all measured nuclides
  in the band. Coverage of the 68% band reported per fold.
- **Post-2020 blind set** (`cards/data/post2020/`, scoring picks, conventions of
  `scripts/score.py`; Δ = Z·Δ(¹H) + N·Δ(n) − B): rms / mean (keV) on `blind_clean`, `was_est`,
  `was_meas_clean`. Comparators: v1 rows and published models from `scores_masses.csv`.
- **Drip-line test:** the score.py existence test on `cards/samples/post-2020-discoveries.csv`
  (bound: n-rich S_n > 0 and S_2n > 0; p-rich strict S_p, S_2p > 0, tolerant > −2 MeV; unbound:
  some S_xn or S_xp < 0, x = 1–4; same skip rule). Implemented by importing score.py's `sep` and
  `neutron_rich`; score.py's own output files are not rewritten.
- **Radii:** 907 measured radii (Angeli–Marinova, as v1) and the post-2020 radii; rms / median /
  mean (fm) per band; comparators r₀A^{1/3} (k = 1, split H) and model radii.

## 7. Comparators

1. v1 BB-0 (k = 0) and BB-fit (k = 9), from `block-bond-metrics.json`.
2. Geant4 liquid drop, fixed (`atlas/binding/control/binding-v1.json`), and LD-refit (k = 5) on
   the same folds.
3. Published models (`cards/data/models/`, `rms.csv`), compared on identical nuclide sets, with
   their fitted-parameter counts (DZ28 28, WS4 ≈ 13 + corrections, FRDM2012 ≈ 30+, HFB-24 ≈ 30,
   FRLDM ≈ 10–20, UNEDF0 ≈ 12) and in-fit flags where tables have them.

## 8. Verdict criteria (fixed now)

- **v2 improves on v1** if BB2-0's all-measured rms < 44.8 MeV **and** its split-R test rms
  < 47.2 MeV.
- **v2 competitive at k = 0** if BB2-0's all-measured rms ≤ 14.6 MeV (fixed Geant4 drop).
- **BB2-fit competitive like-for-like** if its split-H out-of-sample rms ≤ 3.7 MeV (LD-refit,
  k = 5) and its split-R test rms ≤ 54.9 MeV.
- **Drip line:** reported as counts against AME2020 (incl. `#`) and the models; no threshold.
- Failure is reported with its drivers (largest energy terms and residual patterns), not tuned.

## 9. New gap-fills (A-BB2-n)

| Id | Going with | Alternatives | If wrong |
|---|---|---|---|
| A-BB2-1 | α–α = V_text ("text" anchor) everywhere, bare Coulomb beyond 12.42 fm | ng15 (variant); NG's spectator-dressed V_αα (variant dress) | 0.464 MeV/pair at every R (ng15) |
| A-BB2-2 | one length d₀ = 3.90 fm (V_text minimum) for lattice and steric distance of every block | block-size-dependent distances | density, radii, Coulomb |
| A-BB2-3 | Gaussian-cloud Coulomb with block charge radii for all non-α–α charged pairs | point charges | < 0.1 MeV per pair at d₀ |
| A-BB2-4 | additive wake Σ_X = σ_c Σ (B_J/4) s(R), σ_c = 0.12, s from V_text's shape; Σ_X,0 = 0; α not immersed | compute Σ from NG's nucleon wake integral (L742), not feasible without the filament geometry; σ_c 0.06/0.24 (variants) | the whole immersion scale |
| A-BB2-5 | S_X = χ₁Λ̃ − ½χ₂Λ̃² calibrated on NG's seam energies; single-point blocks take n's shape | re-run the A ≤ 4 solver with Σ → Σ + Σ_ext (A12; the solver has no such input); linear (lin) or clamped (clamp) | largest lever on heavy and neutron-rich nuclei |
| A-BB2-6 | the ⊕/⊖ ladder read in its static limit: core–block energy and E_I^int lumped into S_X(Σ) | a two-body radial solve per anchor (needs V_core,I, E_A₀, Module 05) | method-level; Q9 |
| A-BB2-7 | steric K = 100 MeV/fm² at d₀ for pairs with a non-α block | hard spheres; NG's Saito seam | interstitial packing |
| A-BB2-8 | FCC annealing + continuous relaxation, classical static minimum | HCP/random starts; zero-point energy | σ_opt reported |
| A-BB2-9 | partition fixed (A8); only positions optimised | minimise over partitions | odd-even, neutron-rich light nuclei |
| A-BB2-10 | no 3α/4α terms, no spectator dressing in BB2-0 (A27 continued) | dress variant | heavy Coulomb |
| A-BB2-11 | fitted variant's card values for measured nuclides are split-H out-of-sample predictions (per-value `in_fit: false`, `fit_fold`); non-measured cards use the all-data fit | publish in-sample values flagged `in_fit` | card fruit |

## 10. Outputs

`nuclear/theory/machines/block_bond_v2{,_run,_score}.py`;
`nuclear/cards/data/derived/block-bond-v2-binding.json` (BB2-0, `derived`, per-value `in_fit:
false`, cross-fold unc), `block-bond-v2-fit-binding.json` (BB2-fit, out-of-sample values per
A-BB2-11), `block-bond-v2-radius.json`, `block-bond-v2-geometry.json`; results in
`nuclear/theory/results/block-bond-v2{.md,-metrics.json,-residuals.csv,-residuals.png}` and the
cache in `block-bond-v2-work/`. Any rule change after the first comparison is reported as a
post-hoc variant next to the preregistered result, never in its place.
