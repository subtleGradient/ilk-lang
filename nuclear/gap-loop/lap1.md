# Gap loop, lap 1: clusters, hypotheses, numerical fixes

Follows [the rules](README.md). Gaps before: [lap1-ledger.md](lap1-ledger.md) (dev, commit
`8434053`). Theory-change drafts, not applied: [lap1-proposals.md](lap1-proposals.md). Everything
here was chosen on **dev** cards (holdout.py dev and not in lockbox.py). Holdout scores come in a
later, separate commit.

**Exposure note.** The author's M05 printout prints a residual column for every core, including
holdout (²⁸Si, ⁴⁰Ca) and lockbox (⁵⁶Ni) cores. The original replay (`m05-full-run.txt`) was read in
full at the start of this lap, before the lockbox existed. That is the same pre-existing exposure
README rule 1 names. In the new sweep printouts, only model-to-model shifts and dev rows were read
([`m05_sweep_summary.py`](m05_sweep_summary.py)). The numerical settings below are chosen by
**self-convergence alone**, which uses no measured value.

## Ranked gap clusters (dev)

Rank = size × coherence × cards covered. "Price" = free numbers added; what it touches.

| # | cluster | dev evidence | conventional, same cards | cause hypothesis (file:line) | numerical-only fix | smallest physics fix, price |
|---|---|---|---|---|---|---|
| **A** | **Neutron excess adds binding** (block-bond v2) | 1518 cards: rms 288.9, mean +238 MeV; slope vs I²A **+40.6** MeV | Geant4 LD 14.7 MeV, slope +1.4 | Our gap-fill A-BB2-5: the convex immersion S_X(Λ̃) = χ₁Λ̃ − ½χ₂Λ̃², χ₂ < 0, fitted to three NG seam energies and extrapolated about 2× ([`block_bond_v2.py`](../theory/machines/block_bond_v2.py) L14–16, L165–201). Second driver: α–α collapse through V_BO's soft core (A-BB2-7; NG Saito projector L961 not in V_BO) | none. The optimiser's restart noise (rms 7.8 MeV on 30 nuclides, block-bond-v2.md §2) is about 3% of the gap | **T1-A**: immersion from the author's own pair solver (M05 L354–437, NG L981) at a converged box. **0 numbers**; published theory replaces our gap-fill |
| **B** | **α-many-body overbinding** | α-gas ¹⁶O/²⁰Ne/²⁴Mg: rms 3.97, mean **−3.36** MeV (sinks below threshold for n ≥ 5). BB2-0 α-conjugates (11): rms 9.6, mean +6.8. M05 cores (6): rms 31.0, mean +18.8, **but see N1: after the quadrature fix, mean +4.0 with no monotone trend** | Yamada–Schuck rms 2.17, mean −1.85; SLy4 1.1 | Pairwise-only V_BO with no exclusion and no 3α term (alpha-gas A-AG-3, A-AG-8; NG L955–961 spectator dressing and Saito seam unimplemented) | **N1** (M05 only, applied): it removes the M05 leg of the evidence, not the α-gas or block-bond legs | **T1-B1** Saito projector in V_BO (0 numbers, published). **T1-B2** #106 Pauli floor (0, author reply). **T1-B3** spectator-dressed V_αα (1 fitted exponent, ours) |
| **C** | **Odd-A moments, J = l−½ branch** | 191 cards: rms **2.55** μ_N vs 1.23 on l+½; overall 1.90 (458 cards) | free Schmidt 1.10 (l−½), 1.43 (all); quenched 0.93 | Whole-nucleus hub g_l = Z/A ([`odd_block_moment.py`](../theory/machines/odd_block_moment.py) L147; NG L1199), and the A8 partition putting the odd proton in a triton (g_l ≈ ⅓) | none | **T1-D**: bare nucleon outside the nearest anchor (#105) with the two-body orbital g. 0 numbers; it reduces to near-free Schmidt (stated as a caveat) |
| **D** | **A = 3 too extended** | ³H (the only dev card; ³He is lockbox): F(q) median **23.9%**, under the data at every q; slope radius +0.118 fm | Argonne 2.9% | M03 V3.3 pre-LOCV correlated-Gaussian ground state, underbound by 0.37 MeV (M03 L888–954, pin `d2bda8d`) | **N4** basis check: **not the cause** (below) | **T1-C**: LOCV-healed V3.4 A = 3 blocks (#103). 0 numbers, published, but the wavefunctions are not exported. Needs a new prereg |

Not ranked: rigid-rotor E(2⁺) too low (dev ln ratio −1.02, 9 cards), M05 ¹⁶O hole energies about
5 MeV too shallow, and H-like IE (a QED scope gap, rule 3). See the end of
[lap1-proposals.md](lap1-proposals.md).

**Coverage is itself a finding.** Cluster A rests on one machine that is wrong by 20× a liquid drop.
Clusters B–D rest on 458 moment cards (which take the measured J^π as input), about 20 α-sector
cards and one A = 3 card. Beyond block-bond, M05 is the only source of binding numbers, for 7 dev cards. The
anchor-core route is the only way to widen coverage.

## Numerical-only fixes applied this lap (price 0; numerics only; no upstream file edited)

All runs import upstream unmodified. [`m05_numerics.py`](m05_numerics.py) changes only the
literals named below, and its `--selftest` reproduces all 78 printout lines of the replay at the
author's settings (tosh, exact). [`m03_basis.py`](m03_basis.py) substitutes only the basis-grid
literals. Raw printouts: [`lap1-work/`](lap1-work/).

### N1 · M05 Stage 2 O(3) projection quadrature — **applied: Euler grid 4 → 32**

`run_stage2_macro_cores` calls `euler_grid_o3(4, 4, 4)` (M05 L844): 4 α × 4 Gauss–Legendre β ×
4 γ × parity = 128 rotations for an "exact J^π = 0⁺ projection" (L500). A uniform α/γ grid of n
points cannot separate K components that differ by a multiple of n, so 4 points alias every
component with |K| ≥ 4.

Model-only E_C3 (MeV) against grid size N (N × N × N × 2):

| N | ¹⁶O | ²⁰Ne | ²⁴Mg | ²⁸Si | ³²S | ³⁶Ar | ⁴⁰Ca | ⁵²Fe | ⁵⁶Ni |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 (author) | −125.33 | −175.54 | −203.06 | −239.94 | −300.59 | −304.91 | −310.90 | −516.00 | −557.24 |
| 8 | −135.83 | −162.54 | −193.83 | −220.58 | −260.93 | −289.27 | −284.91 | −487.49 | −518.19 |
| 12 | −137.66 | −161.97 | −195.00 | −213.88 | −263.60 | −286.16 | −279.91 | −477.35 | −509.99 |
| 16 | −137.70 | −162.33 | −196.81 | −219.00 | −260.70 | −287.72 | −280.80 | −479.94 | −507.44 |
| 20 | −137.70 | −162.33 | −196.99 | −219.00 | −263.54 | −290.65 | −284.21 | −482.08 | −508.12 |
| 24 | −137.70 | −162.33 | −197.00 | −218.81 | −263.41 | −292.22 | −286.77 | −482.37 | −510.53 |
| 28 | −137.70 | −162.32 | −197.00 | −219.00 | −263.54 | −292.67 | −287.80 | −483.65 | −512.88 |
| **32** | **−137.70** | **−162.32** | **−197.00** | **−219.00** | **−263.54** | **−292.75** | **−288.08** | **−483.57** | **−514.29** |

(N = 6, 10, 14 in [`lap1-work/`](lap1-work/); hosts tosh and cake, NumPy 2.5.5 / cake's build.)

- **Converged.** ¹⁶O–³²S converge to 0.01 MeV by N = 20–28.
- **Residual quadrature uncertainty** (|E₃₂ − E₂₈|): ³⁶Ar 0.08, ⁴⁰Ca 0.28, ⁵²Fe 0.08, ⁵⁶Ni **1.4** MeV (still drifting down).
- **Size of the author-grid error.** Up to 43 MeV (⁵⁶Ni), with both signs: ¹⁶O becomes 12 MeV more bound, and the others less bound.
- **Radii** move by at most 0.03 fm.
- **Cost.** E_IE4 converges the same way. The cost grows as N³: 20 s at N = 4, 50 min at N = 32 on tosh under load.
- **Note for other lanes.** The anchor-Slater replay imports the same Stage 2 and has the same issue.

**Dev effect (target: core binding).** It is a replay of named per-nucleus scales, so this is not
a prediction.

| dev card | E_C3 gap before → after (MeV) | E_IE4 gap before → after | r_E gap before → after (fm) |
|---|---|---|---|
| ¹⁶O | −2.29 → **+10.08** | +0.58 → **+13.13** | −0.120 → −0.141 |
| ²⁰Ne | +14.90 → +1.68 | +18.37 → +4.92 | −0.180 → −0.168 |
| ²⁴Mg | +4.80 → −1.26 | +9.88 → +3.86 | −0.128 → −0.121 |
| ³²S | +28.81 → −8.24 | +34.86 → −2.76 | +0.001 → +0.027 |
| ³⁶Ar | −1.81 → −13.97 | +6.78 → −5.63 | +0.030 → +0.037 |
| ⁵²Fe | +68.30 → +35.87 | +83.47 → +50.39 | (no measured r) |
| **rms / mean** | **31.0 / +18.8 → 16.6 / +4.0** | **38.0 / +25.7 → 21.6 / +10.7** | **0.113 / −0.080 → 0.114 / −0.073** |

- **Second observable** (core radii, Stage 3A levels): **unchanged**. The dev radius gap goes from rms 0.113 to 0.114 fm
  (per-core shifts ≤ 0.03 fm), and Stage 3A levels shift by ≤ 0.001 MeV, because Stage 3 builds its
  fields from the fixed per-nucleus scales and sees the cores only through their masses. That is what a numerical fix should do. It cleans the target and does not
  pretend to improve anything else.
- **Downstream:** ⁵⁴Fe (dev) is built on the ⁵⁶Ni core. Its gap goes from +62.5 to **+19.5 MeV**.
- **What it changes in the story.** The author's best agreements were grid artefacts: ¹⁶O at +0.5%
  in E_IE4 (#106) becomes +10%. The "+15% at ⁵²Fe/⁵⁶Ni" overbinding halves. After convergence, M05
  shows no monotone overbinding with N_α. It is scatter of ±10–35 MeV around a small mean, and
  ⁵²Fe is the outlier. Cluster B now rests on α-gas and block-bond only.

### N2 · M05 pair-solver box (Stage 1, 3B) — **applied: 22 → 88 fm at fixed dr**

The model-only Σ_crit and the Stage 3B gate match [m05-crossing.md](../theory/results/m05-crossing.md):
Σ_crit(2n) goes 0.1621 → 0.1135 → 0.0908 and Σ_crit(2p) goes 0.3647 → 0.3432 → 0.3375 at 22 / 44 / 88 fm.
At 88 fm, E_2p^int(Σ_surf = 0.342) goes from +0.052 to **−0.006 MeV**. The "UNBOUND" gate label flips,
and E_2n^int moves by −0.017 MeV. **Dev effect:** ⁵⁴Fe B changes by about 0.06 MeV against a ~20 MeV
gap. Correct, but irrelevant to the card gaps this lap. Σ_crit is not yet converged (1/R
extrapolation about 0.07 / 0.33). A zero-energy scattering-length threshold is the clean fix, left
for when an observable depends on it.

### N3 · M05 Stage 3 / 4A radial box — **applied as "do not score"**

Bound Stage 3A states are converged at the author's 18 fm (shift ≤ 0.002 MeV at 36 and 72 fm). The
¹⁷O 0d3/2 "resonance" is not: +0.580 → +0.490 → +0.141 MeV at 18 / 36 / 72 fm. That is a discretised
continuum level, so there is no stable resonance in the model. The 17O*(3/2⁺) neutron half-life in
Stage 4A is computed from it. Both are now unscored (`ledger.py --drop-unconverged`). A real
resonance energy needs a phase-shift solve, so they are not replaced. **Dev effect:** the excited
s.p. row drops from 3 to 2 cards (rms 1.63 → 1.99 MeV; the dropped row was the best of the three),
and the α + n half-life row drops from 6 to 5 cards (0.586 → 0.619 dex).

### N4 · M03 A = 3 basis — **checked, not adopted (not the cause)**

³H, tosh. Author's basis (175 S + 36 D) against denser (370 + 72) and wider (279 + 56) grids:

| basis | E (MeV) | point-proton rms (fm) | slope r_ch (fm) | F(q) median rel. |
|---|---:|---:|---:|---:|
| author | −8.1166 | 1.7569 | 1.8773 | 23.91% (reproduces the scored run) |
| dense | −8.1453 | 1.7548 | 1.8753 | 23.92% |
| wide | −8.1711 | 1.7524 | 1.8731 | 23.84% |

The basis is not variationally converged in energy: 54 keV lower with the wider grid. But the shape
gap does not move: the radius by −0.005 fm against a +0.118 fm gap, and the median by 0.07 pp. The
cluster-D miss is the M03 interaction or wavefunction, not the basis. The scored card is frozen by
its prereg, so nothing is replaced.

## Dev gaps after lap 1

[`lap1-ledger-dev-after.txt`](lap1-ledger-dev-after.txt) (`ledger.py --split dev --m05
lap1-work/m05-e32-p88-s18.txt --drop-unconverged`). Only M05 rows change. Diff against before:

| row | before | after |
|---|---|---|
| M05 core B, E_C3 (6) | rms 31.0, mean +18.8 | **16.6, +4.0** |
| M05 core B, E_IE4 (6) | 38.0, +25.7 | **21.6, +10.7** |
| M05 core r_E (5) | 0.113, −0.080 | 0.114, −0.073 |
| M05 ⁵⁴Fe B | +62.5 | **+19.5** |
| M05 excited s.p. levels | 3 cards, 1.63 | 2 cards, 1.99 (N3 drop) |
| M05 α + n half-lives | 6 cards, 0.586 dex | 5 cards, 0.619 dex (N3 drop) |

Clusters A, C and D have no numerical fix. They need the theory changes in
[lap1-proposals.md](lap1-proposals.md).

## Choice for lap 2 (provisional; the confirmed choice is in [lap1-holdout.md](lap1-holdout.md))

Every proposal adds 0 free numbers except T1-B3, so pick by validation reach (cards each can move):

1. **T1-A** (pair immersion from the author's solver): 1518 dev binding cards plus radii as the
   second observable. Prerequisite: evaluate `singlet_pair_eos` to Σ ≈ 1.1 at an 88 fm box.
2. **T1-D** (odd nucleon outside the anchor, two-body g_l): 458 dev moment cards; quadrupole moments
   as the second observable.
3. **T1-B1** (Saito projector in V_BO), once the α-projector task settles the reading. **T1-B3** only
   if B1 and B2 stall, because it adds a number.
4. **T1-C** waits for an upstream A = 3 export.

Stop rule for each line: if the holdout gain per lap is ≤ 0 on its target and second observable,
stop the line even if dev improves.
