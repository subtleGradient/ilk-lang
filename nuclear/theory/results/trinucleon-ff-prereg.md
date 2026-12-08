# Preregistration: ³H/³He elastic charge form factor (FINAL.md §1, rank 1)

Frozen 2026-12-07, **before any model value was compared with Collard data**. This commit holds
only this file. The code, inputs and internal-check outputs it freezes were committed earlier, in
`f8b73e0`. That commit order is the proof. The [synthesis, §1](../../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md)
is the spec, and the [calculator gates](../../decision-records/calculator-planning-gates.md) are the plan.

## 1. Frozen artifacts (sha256)

| Artifact | sha256 |
|---|---|
| [`trinucleon_ff.py`](../machines/trinucleon_ff.py) (calculator) | `14eeb34eba96785ee716c14baefac364c5957ede92486f897fe0383810df6d3e` |
| [`trinucleon_ff_score.py`](../machines/trinucleon_ff_score.py) (scorer, stop rule) | `6618ad144bca092c0a4e06864913e43ca3e16d289a7f04b7abb399374eb78be0` |
| [`collard1964-table2.csv`](../../cards/data/reference/collard1964-table2.csv) (rows) | `e482c15201e13a55bbe03d86f68173f5cc9caa429ba6bfece9ebefc283085d5e` |
| `trinucleon-ff-work/argonne-av18ux-h3.density` | `721f27df9d93187f2018c66dda3828e91eae163832ac8ebbdd64f8b78025e4e8` |
| `trinucleon-ff-work/argonne-av18ux-he3.density` | `cac1ff5a28e5f7a4ec72d5b78a4b04934a01b473cf4d29b9a41266785a29bb71` |
| M01 `trefoil_01_part1_hadron_and_static_suite.py` at `d2bda8d` | `d5a0761088abe17581c13d42398a50de2557b8405518cef5bf5ed27525474062` |
| M03 `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` at `d2bda8d` | `6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a` |

M01 and M03 are byte-identical at `d2bda8d` (`git show 8ae18a7:…`) and at the vendored `01ada1f`.
The calculator asserts both hashes. NG line numbers refer to `Nuclear Geometry.tex` at `d2bda8d`
(sha256 `32be3381…26bc5`).

Run command for the score phase. The host is cake or tosh, and the run must record its wall time
and peak RSS.

```sh
tools/ilk-remote --lane lane-nuclear-trinucleon-ff --no-merge --fetch nuclear/theory/results/trinucleon-ff-work/ cake -- \
  ilk-python nuclear/theory/machines/trinucleon_ff.py --ng "repos/asymmetric-tensor/Nuclear Geometry" --phase score \
  --out nuclear/theory/results/trinucleon-ff-work/score-model.json
ilk-python nuclear/theory/machines/trinucleon_ff_score.py --ng "repos/asymmetric-tensor/Nuclear Geometry" \
  --collard nuclear/cards/data/reference/collard1964-table2.csv --argonne-dir nuclear/theory/results/trinucleon-ff-work \
  --model nuclear/theory/results/trinucleon-ff-work/score-model.json --out nuclear/theory/results/trinucleon-ff-work/score.json
```

## 2. Operator (frozen; the extension is ours)

$$F(q)=Z^{-1}\sum_i G_E^i\big((\hbar c\,q)^2\big)\,\big\langle j_0(q|\mathbf r_i-\mathbf R_{\rm cm}|)\big\rangle$$

- **Wavefunctions.** The M03 ground states `c_gs` for ³H and ³He are the antisymmetrized
  correlated-Gaussian bases built in M03 L888–954 (175 S + 36 D functions) and solved by M03
  L543–574. M03 is imported unmodified. Its own `build_pocket_cg_matrices` and
  `solve_pocket_gevp` are wrapped, and `c_gs` is recomputed with a verbatim copy of L543–571. The
  copy's energy, ⟨r_p²⟩ and λ are asserted bit-equal to M03's.
- **Coordinates.** Primary coordinates are uncontracted laboratory coordinates,
  r_i − R_cm = (u_jac[:, i] − u_cm)·x, with the mass-weighted centre u_cm from M03 L931 and L943.
  Matrix elements are analytic: S–S, D–D and S–D formulas are in the calculator docstring. The
  S–D block vanishes identically: the spin factor is exactly 0 for all pairs, and j₀ is scalar.
- **Nucleon factors.** The nucleon factors are M01 L507–579, `build_gordon_sachs_evaluator`.
  They are built as in M01 main: the free proton has pitch √2/6 with the Laplace `w_ind` charge,
  and the free neutron has pitch √2/3. They are evaluated with `dressed=False`, and
  G_E = F₁ − τF₂ keeps the Foldy term. ħc = 0.1973269804 GeV fm, from M01. Collard's q² is taken
  as Q² (four-momentum transfer squared). |F| is compared with the tabulated magnitudes.
- **Our extensions, labelled.** The finite-q operator is ours. NG L812–823 gives only the q→0
  laboratory radius, r_E² = ⟨x_p²⟩_CM + r_Ep² + (N/Z)⟨r_E²⟩_n. Using the **free**-nucleon
  finite-q factor inside the nucleus is also ours: NG L740 squeezes the in-medium proton onto the
  √2/3 core. There is no exchange charge, and no measured radius enters.

## 3. Rows

The rows are the ten Table II rows per isotope with 1 ≤ q² ≤ 6 fm⁻², from
[Collard et al., HEPL-336 (October 1964)](https://www.osti.gov/servlets/purl/4621238). Table II
is on printed p. 28, which is PDF page 31; the scan's sha256 is `ad825236…8b366a`. The rows were
transcribed by hand from 200/300-dpi renders and checked against the image and against OCR. The
synthesis's spot values at q² = 4 are 0.175(4) and 0.1326(15), and both match. The q² = 8 row is
transcribed for completeness but is not scored. The **resolved high-q rows** are those with
q > 1.75 fm⁻¹ and F/σ > 3: q² = 3.5, 4, 4.5, 5 and 6 for both isotopes, five each, as in
DISSENT.md.

## 4. Comparators (frozen)

- **Gaussian:** exp(−q²R²/6). **Dipole:** (1 + q²R²/12)⁻². In both, R² is the model's own slope
  radius from §6.
- **Argonne:** the [³H](https://www.phy.anl.gov/theory/research/density/h3.density) and
  [³He](https://www.phy.anl.gov/theory/research/density/he3.density) AV18+UX VMC densities
  (17-Dec-12), fetched 2026-12-07. Only the first table of each file is used (total p and n
  densities); spin-resolved tables follow it in the file. Each species is normalized to one
  nucleon by the 0.1-fm midpoint sum, which reproduces the file's own normalization lines to
  < 2×10⁻³. The densities are folded with M01 `kelly_empirical_sachs` (L2069–2080):
  F = [Z G_Ep ρ̂_p + N G_En ρ̂_n]/Z.
- **Comparator check, computed before freezing (comparator versus data, not model versus data).**
  At q² = 4, Argonne gives **0.18044 / 0.13935**. All-row median |rel| is **2.87% / 4.51%**, mean
  |ΔF| is 0.0081 / 0.0081, and the resolved high-q median is 5.69% / 11.79%. These reproduce the
  audit's provisional 0.18044 / 0.13935 and 2.9% / 4.5%. My first fold gave 3.50% / 4.63% because
  my parser appended the spin-resolved tables. I fixed the parser, and it now asserts 201 rows
  and the header normalizations ([`comparators.json`](trinucleon-ff-work/comparators.json)).

## 5. Stop rule (FINAL.md §1, frozen as coded in the scorer)

Each isotope must pass all three criteria, or the result is **STOP**:

- **C1.** The all-row median |rel err| is < 15% and below both the Gaussian and dipole controls.
- **C2.** The all-row mean |F_model − F_exp| is < 0.05.
- **C3.** The median |rel err| is ≤ 25% on the resolved q > 1.75 fm⁻¹ rows.

The median of ten rows is the mean of the 5th and 6th sorted values. Pulls (|F| − F_exp)/σ are
reported for every row. Passing the screen is **not** agreement within experimental uncertainty.

- **Practical promotion** requires the screen pass and, in addition, a model all-row median below
  the Argonne all-row median for each isotope.
- **Reading of "a pass earns …" (mine, frozen).** Passing the three-criterion screen on **both**
  isotopes earns independent experimental replication and unchanged-operator transfer to ⁴He
  (M03 L962–1039). Practical promotion is reported separately.
- **No operator change after scoring.** The diagnostics are M03's proton contraction applied as
  q√(1−λ) to the proton point factor, its extension to the neutrons, model point factors × Kelly,
  and Argonne × M01-free. The density × prescription cross is there to show whether the
  wavefunction or the nucleon factor drives a difference. **Diagnostics cannot rescue a primary
  miss.**

## 6. Internal checks (allowed before freezing; [`checks.json`](trinucleon-ff-work/checks.json), cake, 11.7 s wall, 438 MB peak RSS)

| | ³H | ³He |
|---|---|---|
| E (M03, asserted bit-equal) | −8.11658 MeV | −7.34588 MeV |
| \|F(0) − 1\| (require < 1e-6) | 0 | 1.3e-14 |
| −6 dF/dq² at 0 (r²_ch, fm²) | 3.52412 | 4.23699 |
| Independent r² (M03's ⟨r_p²⟩ matrix + M01 analytic moments, NG L822) | 3.52412 | 4.23699 |
| Relative difference (require < 0.5%) | −7e-11 | −2e-10 |
| Slope radius r_ch | 1.8773 fm | 2.0584 fm |
| Point-proton ⟨r²⟩: our slope vs M03's matrix | 3.086550 vs 3.086550 | 3.623925 vs 3.623925 |
| M03 λ (contraction diagnostic only) | 0.06752 | 0.05897 |

A Monte Carlo check (4×10⁵ samples, q = 2 fm⁻¹) of the S–S and D–D analytic matrix elements
gives |pull| ≤ 1.09 for all 12 pairs.

**Smoke tests (disclosed).** The `--phase score` path was run once to check that it executes.
Its output went to `/tmp` on cake, only key names were printed, and the file was deleted
unread. The scorer's model branch was run once on a **synthetic** model file (F = e^(−q²/2),
values made up) and its output was discarded. No model value was compared with data.

## 7. Known limitations (recorded before scoring)

- **Pin lag ([#103](https://github.com/lilalittle/asymmetric-tensor/issues/103), Binyamin, Q1).**
  NG V3.4 is authoritative for A ≥ 2, and the M0x scripts at `d2bda8d` carry V3.3 headers
  (M03 L2–5) and lag V3.4. The synthesis's choice of M03 at `d2bda8d` is kept. This tests the
  **M03 V3.3 wavefunctions**, not a V3.4 solver.
- **NG and M03 differ on the radius operator, and this run keeps them apart.** NG L812–823 says
  wavefunctions under T̂_pocket "evaluate laboratory charge radii … directly", with no
  contraction. M03 L940 and L954 multiply ⟨r_p²⟩ by (1 − λ). The primary follows NG's laboratory
  reading, which is uncontracted, as FINAL.md requires. M03's contraction is a diagnostic only.
  M03 itself reports r_E = 1.821 / 2.006 fm; the uncontracted values are 1.877 / 2.058 fm.
- **Constants (#103 Q3).** CM's newer A = 1, 2 constants (for example r_E(p) = 0.84674 fm) are
  not used. M01's undressed moments give r_Ep² = 0.671557 fm² = 0.8195² and
  r_En² = −0.116992 fm². These agree with NG/M03's R2_EP = 0.8195² and RE2_N = −0.11699 to
  ≤ 3×10⁻⁶ fm², so the q→0 limit is internally NG-consistent. The finite-q shape of the free M01
  factors is our extension.
- **Energies (#103 Q10).** These wavefunctions are the **pre-LOCV bare correlated-Gaussian**
  eigenvectors at E = −8.117 / −7.346 MeV. They are not the LOCV-healed blocks at
  −8.287 / −7.419 MeV, which this pin does not export for A = 3.
