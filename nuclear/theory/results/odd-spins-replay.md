# Odd-A spins from M05 Stage 3A h_rel roots: replay (exposed nuclei)

Ours, not Binyamin's. This is a **replay** of nuclei that upstream M05 already prints
(03af72a, `trefoil_05_Output.txt` Stage 3A), so nothing here is a prediction. Task:
[task-nuclear-calc-odd-spins](../../../.tasks/task-nuclear-calc-odd-spins.md). Upstream reply:
[#108 in upstream-replies-2026-12-07](../upstream-replies-2026-12-07.md).

- Driver: [`odd_spins.py`](../machines/odd_spins.py) `replay` imports the vendored M05 unmodified
  (sha256 `f49585c1…94ff`, 03af72a). It calls M05's own `run_stage2_macro_cores` and
  `run_stage3_particle_hole_and_iron_peak`, and for the scan `build_core_quasiparticle_fields`
  and `solve_quasiparticle_sturm_liouville`.
- Raw output: [`odd-spins-replay.json`](odd-spins-replay.json). Tables:
  `python3 nuclear/theory/machines/odd_spins_report.py nuclear/theory/results/odd-spins-replay.json`.
- Host cake (M4 mini, macOS arm64; Python 3.14.10, NumPy 2.5.4, SciPy 1.18.1). Wall 37.8 s
  (Stage 2A 24.0 s), peak RSS 1511 MiB. Run 2026-12-07T16:01Z.

## Replay check

Our call of M05's Stage 2A and Stage 3 functions reproduces the published Stage 2A table and the
whole Stage 3A/3B block. After whitespace is removed, each is an exact substring of
`trefoil_05_Output.txt`.

## What the scan adds

Stage 3A hard-codes which (n_r, ℓ, j) root it prints for each row. Following #108 point 3,
we solve every (ℓ, j) channel with ℓ ≤ 5 over the same fields and masses (M05:1384-1396):

- **particle:** root n_r = n_occ(ℓ, j); the lowest over channels gives the predicted g.s.
- **hole:** root n_r = n_occ(ℓ, j) − 1; the highest ε among occupied channels gives the predicted g.s.

n_occ is the standard N = Z = 8 and 20 filling. Measured values come from our card snapshot:
AME2020 S_n/S_p and NUBASE J^π (`cards/data/measured/nuclides.csv`), and ENSDF levels
(`cards/data/ensdf/levels.csv.gz`). The single-particle proxy follows Schwierz et al. Eqs. 1-2:
ε = −S(A0+1) + Ex for particles and ε = −S(A0) − Ex for holes, with Ex the lowest ENSDF level
of that J^π. This ignores fragmentation.

## Replay table (scored grid: M05 author grid r_m = 18 fm, n_g = 320)

"Ex" for holes is the hole excitation, ε(gs orbital) − ε(orbital). "(box)" means the root moves
by more than 0.1 MeV when the box doubles.

| nucleus | measured gs | model | predicted gs (lowest root) | ε(meas-gs orbital) model / meas | Δ | excited orbitals: Ex model / meas (MeV) |
|---|---|---|---|---|---|---|
| 17O | 5/2+ | M05 3A | 1s1/2 1/2+ ✗ (-4.142) | -3.327 / -4.143 | +0.817 | 1s1/2 -0.82 / 0.87; 0d3/2 +3.91 / 5.09 |
|  |  | WS Universal | 0d5/2 5/2+ ✓ (-7.924) | -7.924 / -4.143 | -3.780 | 1s1/2 +3.11 / 0.87; 0d3/2 +8.08 / 5.09 |
|  |  | WS Seminole (in-sample) | 0d5/2 5/2+ ✓ (-5.712) | -5.712 / -4.143 | -1.569 | 1s1/2 +1.98 / 0.87; 0d3/2 +6.41 / 5.09 (box) |
| 17F | 5/2+ | M05 3A | 1s1/2 1/2+ ✗ (-1.010) | +0.046 / -0.600 | +0.647 | 1s1/2 -1.06 / 0.50; 0d3/2 +2.66 / 5.00 (box) |
|  |  | WS Universal | 0d5/2 5/2+ ✓ (-2.253) | -2.253 / -0.600 | -1.653 | 1s1/2 +2.03 / 0.50; 0d3/2 +4.08 / 5.00 (box) |
|  |  | WS Seminole (in-sample) | 0d5/2 5/2+ ✓ (-2.134) | -2.134 / -0.600 | -1.533 | 1s1/2 +1.55 / 0.50; 0d3/2 +4.03 / 5.00 (box) |
| 15N | 1/2- | M05 3A | 0p1/2 1/2- ✓ (-6.950) | -6.950 / -12.127 | +5.177 | 0p3/2 +4.04 / 6.32 |
|  |  | WS Universal | 0p1/2 1/2- ✓ (-8.332) | -8.332 / -12.127 | +3.796 | 0p3/2 +5.96 / 6.32 |
|  |  | WS Seminole (in-sample) | 0p1/2 1/2- ✓ (-13.241) | -13.241 / -12.127 | -1.114 | 0p3/2 +5.16 / 6.32 |
| 15O | 1/2- | M05 3A | 0p1/2 1/2- ✓ (-10.632) | -10.632 / -15.664 | +5.032 | 0p3/2 +4.24 / 6.18 |
|  |  | WS Universal | 0p1/2 1/2- ✓ (-14.075) | -14.075 / -15.664 | +1.589 | 0p3/2 +5.93 / 6.18 |
|  |  | WS Seminole (in-sample) | 0p1/2 1/2- ✓ (-16.930) | -16.930 / -15.664 | -1.266 | 0p3/2 +5.19 / 6.18 |
| 41Ca | 7/2- | M05 3A | 0f7/2 7/2- ✓ (-11.096) | -11.096 / -8.363 | -2.733 | 1p3/2 +1.10 / 1.94 |
|  |  | WS Universal | 0f7/2 7/2- ✓ (-11.320) | -11.320 / -8.363 | -2.957 | 1p3/2 +4.10 / 1.94 |
|  |  | WS Seminole (in-sample) | 0f7/2 7/2- ✓ (-9.044) | -9.044 / -8.363 | -0.681 | 1p3/2 +3.53 / 1.94 |
| 41Sc | 7/2- | M05 3A | 0f7/2 7/2- ✓ (-3.517) | -3.517 / -1.085 | -2.432 | 1p3/2 +0.73 / 1.72 |
|  |  | WS Universal | 0f7/2 7/2- ✓ (-1.442) | -1.442 / -1.085 | -0.357 | 1p3/2 +2.91 / 1.72 |
|  |  | WS Seminole (in-sample) | 0f7/2 7/2- ✓ (-1.821) | -1.821 / -1.085 | -0.736 | 1p3/2 +3.03 / 1.72 |
| 39K | 3/2+ | M05 3A | 0d3/2 3/2+ ✓ (-9.311) | -9.311 / -8.328 | -0.983 | 1s1/2 +3.98 / 2.52 |
|  |  | WS Universal | 0d3/2 3/2+ ✓ (-5.662) | -5.662 / -8.328 | +2.667 | 1s1/2 +1.80 / 2.52 |
|  |  | WS Seminole (in-sample) | 0d3/2 3/2+ ✓ (-8.661) | -8.661 / -8.328 | -0.332 | 1s1/2 +1.19 / 2.52 |
| 39Ca | 3/2+ | M05 3A | 0d3/2 3/2+ ✓ (-17.933) | -17.933 / -15.635 | -2.298 | 1s1/2 +3.79 / 2.47 |
|  |  | WS Universal | 0d3/2 3/2+ ✓ (-15.455) | -15.455 / -15.635 | +0.180 | 1s1/2 +1.58 / 2.47 |
|  |  | WS Seminole (in-sample) | 0d3/2 3/2+ ✓ (-16.149) | -16.149 / -15.635 | -0.513 | 1s1/2 +1.20 / 2.47 |

| model | gs J^π | MAE ε(gs orbital) MeV | MAE Ex MeV |
|---|---|---|---|
| m05 | 6/8 | 2.51 | 1.47 (n=9, 1 box-limited skipped) |
| universal | 8/8 | 2.12 | 1.37 (n=9, 1 box-limited skipped) |
| seminole | 8/8 | 0.97 | 1.23 (n=8, 2 box-limited skipped) |

## Residuals and inversions (reported raw, as Binyamin asks)

- **¹⁷O: inverted.** The lowest h_rel root is 1s½ at −4.142 MeV, below 0d5/2 at −3.327, so the
  predicted g.s. is **1/2⁺ against the measured 5/2⁺**. The measured 1/2⁺ sits 0.871 MeV
  *above* the g.s.; the model puts it 0.815 MeV *below*. The lowest-root separation energy
  (4.142) happens to equal S_n(¹⁷O) = 4.143, but it belongs to the wrong orbital.
- **¹⁷F: inverted, and not mentioned upstream.** Stage 3A prints only the 0d5/2 row (+0.046 MeV,
  unbound; measured −0.600). The scan finds 1s½ bound at −1.010 MeV, so the predicted g.s. is
  **1/2⁺ against the measured 5/2⁺**. The measured 1/2⁺ is at −0.105 MeV (Ex 0.495).
- **Hole p spin-orbit splittings are too small.** Ex(3/2⁻) is 4.04 / 4.24 MeV in ¹⁵N / ¹⁵O
  against 6.32 / 6.18 measured (−36 %, −31 %). The p-shell holes are underbound by 5.2 / 5.0 MeV:
  ε(0p½) is −6.95 / −10.63 against −12.13 / −15.66 measured.
- **ν0d3/2 in ¹⁷O.** The root is +0.580 MeV and drifts to +0.490 as the box goes 18 → 36 fm, so it
  is a box-limited resonance; upstream's box-free pole is +0.542. Measured E_res is +0.944 (lowest
  3/2⁺, ENSDF). The d splitting ε(0d3/2) − ε(0d5/2) = 3.91 MeV against 5.09.
- **⁴⁰Ca neighbours: spins right, energies off.** 0f7/2 is overbound by 2.7 (⁴¹Ca) and 2.4 MeV
  (⁴¹Sc). The 1p3/2 − 0f7/2 gap is 1.10 / 0.73 MeV against 1.94 / 1.72, so this "spin-orbit
  ladder" ordering is right but compressed. For the d3/2 holes, ³⁹K is overbound by 1.0 MeV and
  ³⁹Ca by 2.3 MeV, and the 1s½ hole sits too deep (Ex 3.98 / 3.79 against 2.52 / 2.47).
- The f-shell splitting in the ⁴⁰Ca particle field is ε(0f5/2) − ε(0f7/2) = −4.426 − (−11.096) =
  6.67 MeV. Single 5/2⁻ levels in ⁴¹Ca are fragmented, so we don't score it. For comparison,
  Schwierz et al.'s spectroscopic-factor-weighted centroid (arXiv:0709.3525 Table II) gives
  −1.56 − (−8.36) = 6.80 MeV.

Upstream's "Inv. SO" labels on the 15O/39K/39Ca rows are only labels. In every hole case the
scan's highest occupied root is the j = ℓ − ½ member (0p½, 0d3/2), as #108 point 3 says it should be.

## Convergence of each root

The fields were rebuilt and every channel re-solved on (r_m, n_g) = (18, 320) [author],
(27, 480), (36, 640) [box ×1.5 and ×2 at fixed dr] and (18, 640) [dr/2]. Every **bound** root
moves by at most 0.0023 MeV (¹⁶O core) or 0.0039 MeV (⁴⁰Ca core). Positive-energy roots are box
states, except ¹⁷F 0d5/2 (+0.046), which the Coulomb barrier holds: it shifts −0.002 MeV.
Per-root shifts are in the JSON (`m05.<core>.<grid>`). The spin calls don't depend on the box.

## Comparator: Woods–Saxon "Universal", no refit

- **Parameters:** J. Dudek, Z. Szymański, T. Werner, A. Faessler, C. Lima, Phys. Rev. C 26, 1712
  (1982), as tabulated in N. Schwierz, I. Wiedenhöver, A. Volya, arXiv:0709.3525v1, Table III:
  - n: V0 = 49.6 MeV, κ = 0.86, R0 = 1.347, a = 0.7, λ = 35, R0SO = 1.31
  - p: R0 = 1.275, λ = 36, R0SO = 1.32
  - It was fitted near ²⁰⁸Pb and to A ≈ 180 spins, so ¹⁶O, ⁴⁰Ca and ⁵⁶Ni lie outside its fit.
- **Code:** [`odd_spins_ws.py`](../machines/odd_spins_ws.py), with finite-difference radial roots
  (h = 0.01 fm, box 25 fm). Halving or doubling h, or a 40 fm box, moves bound roots by < 0.001 MeV.
- **Hamiltonian conventions:** Schwierz Eqs. 3, 4, 6, 9, 10, 15, 17:
  - bare nucleon mass in the kinetic term, μ_so = (A−1)/A u in the spin-orbit term
  - uniform-sphere Coulomb with Z' = Z − 1
  - particles in the (A0+1) nucleus, holes in the A0 nucleus
- **Implementation check:**
  - [`odd_spins_wscheck.py`](../machines/odd_spins_wscheck.py), results in
    [`odd-spins-wscheck.json`](odd-spins-wscheck.json), recomputes Schwierz's Table IV RMS for
    Universal on their Table II orbitals.
  - Our code gives 0.36 / 0.44 MeV for ²⁰⁸Pb n/p (published 0.37 / 0.43) and 1.63 for ⁴⁸Ca p
    (published 1.63). It gives 1.52 for ⁴⁰Ca n (published 1.68) and 2.53 / 2.39 for the bound
    ¹⁶O n/p subsets (published 2.65 / 2.31, which include the d3/2 resonance).
  - Of the 32 convention variants tried (kinetic mass, spin-orbit mass, A or A−1 in the radius,
    Z or Z−1 in the Coulomb term, hole nucleus), none matches all eight published values. The
    documented default is within 0.02 MeV of the best variant on the aggregate distance, so we
    keep it. The residual 0.16 MeV on ⁴⁰Ca n is unexplained, probably a swbeta detail such as
    a diffuse Coulomb or a centroid choice. ⁵⁶Ni was left out of the check on purpose, because
    it is the forecast set.
- **Seminole** (Schwierz Table V) was fitted to these very orbitals. It is shown for reference
  only and is never the comparator.

### Replay summary

| | gs J^π (8) | MAE ε(gs orbital) | MAE Ex (non-box) |
|---|---|---|---|
| M05 Stage 3A scan | **6/8** (¹⁷O, ¹⁷F wrong) | 2.51 MeV | 1.47 MeV |
| WS Universal (no refit) | 8/8 | 2.12 MeV | 1.37 MeV |
| WS Seminole (in-sample) | 8/8 | 0.97 MeV | 1.23 MeV |

The conventional comparator gets every replay spin right and is somewhat better on energies,
though Universal is itself poor on the light cores (¹⁷O 0d5/2 overbound by 3.8 MeV). M05's
⁴⁰Ca-core spins are right, its p-shell hole energies are 5 MeV underbound, and its sd particle
ordering is inverted in both A = 17 mirrors.

## Feasibility: Stage 3A on the ⁵⁶Ni core (⁵⁵Ni, ⁵⁷Ni, ⁵⁵Co, ⁵⁷Cu)

From reading the code and from dry calls ([`odd-spins-dry.json`](odd-spins-dry.json), shapes
and finiteness only, no energies):

- **It runs unchanged.** `build_core_quasiparticle_fields(eng, rc, 14, sc, is_proton)` accepts
  N_α = 14 with the default Z = N = 28. Both species return six finite arrays of length n_g, and
  the solver returns finite roots. Stage 3B already calls the same builder on the ⁵⁶Ni core for
  the proton 0f7/2 hole (M05:1467-1472).
- **Our choices** (none adds a free number):
  1. **Occupancy.** M05 gives no n_occ for ⁵⁶Ni. We use the standard N = Z = 28 filling through
     0f7/2, which #108 point 3 takes as input.
  2. **Core geometry and density.** Use the Stage 2A tournament winner, O_h FCC cage (6a+8a), via
     M05's `polyhedron_alpha` cache, folded with `exact_pauli_core_rho`. Once Stage 2A has run,
     the `sc` argument is ignored (also for 16O/40Ca, where 3A passes 1.60/2.42). Without
     Stage 2A, the fallback is the other O_h candidate ("Rhombic Dodec") at the passed scale, so
     the forecast run must include Stage 2A. It does.
  3. **Core energy for the reduced masses.** Stage 3A uses E_LOCV4 (`core_out[..][1]`), while
     Stage 3B uses E_C3 (`[0]`) for its ⁵⁶Ni hole mass. We follow 3A. The ~12 MeV difference
     changes μ by about 2×10⁻⁴, a few keV in ε.
  4. **Scan and g.s. rule.** As above: ℓ ≤ 5, the lowest particle root and the highest hole root.
- **Exposure.** The published Stage 3B line already fixes the ⁵⁶Ni proton 0f7/2 hole root:
  dE(−2p) = −2ε − E_2p^int = +25.95 MeV with E_2p^int = +0.022 gives ε ≈ −12.99 MeV, against
  −S_p(⁵⁶Ni) = −7.167. We read this off while studying the code, before the prereg. So the
  ⁵⁵Co energy is **not blind**, and the prereg records that.
