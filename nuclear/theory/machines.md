# Property machines: ranked build list

A **property machine** computes one card property for many cards at once from Binyamin's
theory. It writes `nuclear/cards/data/derived/<machine>.json` in the
[schema §7](../cards/schema.md) shape, lists its [assumptions](assumptions.md), and earns its
error bars on cards it did not calibrate on. Code lives in [`machines/`](machines/).
Gaps per property: [property map](property-map.md).

**Order of work (per the user's steering, 2026-12-06):** first a calibration tier on
properties that are measured for many known nuclei (masses, radii) and on the atomic
pipeline. Then targets where conventional theory is expensive or complicated but the
theory's geometric/continuum route could be cheap, ranked by interest × feasibility.

Citations marked † are from memory and must be checked before anything is published.

## Tier 0–1: calibration (build first)

| # | Machine | Property | Cards | Status | Conventional cost / difficulty | Plausible cost under the theory |
|---|---|---|---|---|---|---|
| 0 | `hydrogenic-1s` | `ionization_energy[1]` of the H-like ion | all 3,557 nuclides with Z ≥ 1 | **implemented**, [code](machines/hydrogenic_1s.py) | Trivial at this level; the frontier is bound-state QED (Yerokhin & Shabaev, J. Phys. Chem. Ref. Data 44, 033103 (2015)†) | < 0.1 s for all |
| 1 | `alpha-bond` | `binding_energy_per_nucleon`, `charge_radius`, `cluster_geometry` | 25 N = Z α-conjugate nuclei, ⁴He–¹⁰⁰Sn | **implemented**, [code](machines/alpha_bond.py) | Cheap with mass models (FRDM2012, Möller et al., ADNDT 109–110, 1 (2016)†); ab initio over the chart is costly (VS-IMSRG, Stroberg et al., PRL 126, 022501 (2021)†) | < 1 s for all 25 |
| 1b | `block-bond` | same three properties | all (Z,N): partition (A8) plus contact energies of 2n/2p/d/t/h/p/n blocks | spec only | as #1 | seconds for the chart; needs block–block contact energies (A11, A12, Q21) |
| 1c | `he-like` | `ionization_energy[1]` of the He-like ion | all Z ≥ 2 | spec only (A24) | Trivial; precision frontier is QED | microseconds |
| 1d | `light-replay` | binding, radii, lines | about 15 nuclei, A ≤ 14 | import from the existing [replay](../atlas/binding/replay/results.md) | NCSM/GFMC solve these well | done (1975 s batch on cake) |

## Tier 2+: post-calibration targets, ranked by interest × feasibility

Interest and feasibility are each scored 1–5; rank = product.

| Rank | Machine | Property | Interest | Feas. | Conventional cost / difficulty (SOTA, why expensive) | Plausible cost under the theory | Theory hooks |
|---|---|---|---:|---:|---|---|---|
| **2** | `alpha-gas-0plus` | energy of the dilute nα 0⁺ state ("Hoyle analogue") | 5 | 4 | The Hoyle state needs very large bases and does not converge in harmonic-oscillator NCSM. It was first reached ab initio on the lattice (Epelbaum et al., PRL 106, 192501 (2011)†; ¹⁶O: PRL 112, 102501 (2014)†). Cluster models need THSR/AMD/FMD wavefunctions (Tohsaki et al., PRL 87, 192501 (2001); Funaki et al., PRL 101, 082502 (2008)†; review Freer et al., RMP 90, 035004 (2018)†). | Coupled hyperradial ODEs on a 1D grid per nucleus: < 1 s. One-time recomputation of V_BO(R) from M04 (minutes on tosh/cake). | Coupled-K Jacobi Hoyle on V_BO (NG L1227); E0 pair decay (L1336) |
| 3 | `cluster-rotor` | Q₀ / β₂ from α geometry, E(2⁺₁) rigid rotor, B(E2↓) with Plebanski screening | 4 | 4 | Deformation and shape coexistence need beyond-mean-field GCM with symmetry restoration (Bender, Heenen, Reinhard, RMP 75, 121 (2003)†; Heyde & Wood, RMP 83, 1467 (2011)†) or large-scale shell model, whose dimension explodes mid-shell (Caurier et al., RMP 77, 427 (2005)†). | Moments of inertia and Q₀ from #1 coordinates: microseconds. Σ̄ per nucleus from the wake model (A13): seconds. | Additive rotor (NG L1219–1225), Plebanski T₂ (L1143), α-geometry (L1351, L1383) |
| 4 | `cluster-fission` | binary-breakup (scission) energy and barrier along a separation path | 4 | 3 | Fission barriers: macroscopic–microscopic potential-energy surfaces (Möller et al., PRC 79, 064304 (2009)†). Self-consistent multi-dimensional HFB surfaces and time-dependent (TDHF/TDGCM) dynamics are costly (Schunck & Robledo, Rep. Prog. Phys. 79, 116301 (2016)†). | Graph min-cut on the #1/#1b contact graph (polynomial with max-flow; M02's exhaustive cut is 2^(A−1)) plus V_BO between rigid fragments along a path: seconds per nucleus. | Weakest-link W_cut and scission tracers (M02 L255–340, L704); cleavage law (NG L1271) |
| 5 | `odd-block-moment` | magnetic dipole moment of odd-A ground states | 3 | 4 | Shell model with meson-exchange currents and core polarisation; DFT needs time-odd fields. Hard to systematise far from closed shells. Data: Stone, ADNDT 90, 75 (2005)†. | Block moment + orbital hub g_l given J^π: microseconds. Uses measured J^π as input (a different property). | μ_t, μ_h, μ_d(Σ) (NG L987–1006), hub g_l (L1199), hole sign rule (L1363) |
| 6 | `halo-drip` | particle-boundness (S_weak > 0) and halo tail κ⁻¹ near the drip lines | 4 | 2 | Weakly bound states need continuum coupling (Gamow shell model, Michel et al., J. Phys. G 36, 013101 (2009)†); drip-line predictions differ between models. | S_weak over all two-fragment splits, given #1b energies: seconds. Borromean dineutron binding needs Σ_crit and χ values (A12). | Seam cleavage law (L1271), B_2n Σ_crit ≈ 0.08 (L975), ¹¹Li (L1374–1380) |
| 7 | `alpha-wkb` | α-decay half-life | 2 | 3 | Cheap already (Gamow, Geiger–Nuttall, Viola–Seaborg). Not a showcase. | ms per nuclide, but uses measured Q_α (A18) | NG L1204, L1388 |
| 8 | `superheavy` | binding/fission/α for Z ≥ 104 | 5 | 1 | Predictions diverge between EDFs; experiments are sparse (Oganessian & Utyonkov, Rep. Prog. Phys. 78, 036301 (2015)†). | Needs #1b, #4 and #7 validated first | 41α ⊕ 22(2n) style partitions (NG L1351) |
| 9 | `heavy-spectra` | excited levels of medium/heavy nuclei beyond rotor bands | 4 | 1 | Large-scale shell model dimensions grow combinatorially (Caurier et al. 2005†) | Needs the ladder h_rel (Module 05, A10) | NG L1353–1370 |

Why #2 is the "expensive-for-conventional" pick: dilute α-condensate 0⁺ states are among the
hardest targets for basis-expansion ab initio methods. The theory, by contrast, already
reduced the ¹²C case to a few coupled hyperradial channels on one 2α potential. It reports
7.466 MeV against 7.654 MeV for the Hoyle state (NG L1227; the replay printed 7.466 using a
literal ground energy, see [history](../upstream/history-light-results.md#carbon-the-hoyle-basis-really-changes-the-extra-rotor-basis-is-a-separate-claim)).
Extending that to n = 4–7 α costs almost nothing.

---

## Machine #0 — `hydrogenic-1s` (implemented)

- **Property:** `ionization_energy[1]` in eV on `atom-1-N` (Z = 1) or `ion-Z-N-q(Z−1)` (A23).
- **Equation:** E = μ_M · m_e c² · (1 − √(1 − (Zα)²)), with μ_M = (1 + m_e/(Z M_p + N M_n))⁻¹
  (CS L4031 eq. heavy_ion_compliance; CM L1140; A19–A21).
- **Assumptions:** A1, A19, A20, A21, A22, A23. **Label:** derived. Zero fitted parameters.
- **Leave-out:** elements split by sha256("Z=<Z>") mod 2. The calibration half
  (Z = 1, 5, 6, 10, 11, 14, 15, 20, …: 58 elements) sets per-band relative 68% errors
  (bands Z 1–10, 11–36, 37–118). The other 60 elements are held out and their coverage is
  reported. Whole elements are held out, so isotopes never leak across the split.
- **Run:** `python3 -B nuclear/theory/machines/hydrogenic_1s.py --measured <long-format csv>`.
  The measured CSV must carry experimental H-like ionization energies under that card id and
  property (the atomic worker's job). Without it, unc = null.
- **Sanity:** ¹H 13.5985 eV, ²H 13.6022 eV, ⁴He⁺ 54.418 eV, ²³⁸U⁹¹⁺ 132.28 keV (point Dirac;
  finite size and QED absent by A22).
- **What it tests:** the pipeline and the theory's atomic baseline. Agreement is expected,
  because this is the Dirac formula. Residuals measure the omitted finite-size/QED terms.

---

## Machine #1 — `alpha-bond` (calibration machine; implemented, fully specified)

### Inputs

| Input | Value | Source |
|---|---|---|
| α block energy E_α(0) | −28.243 MeV | NG L863, L892, L934 (A11) |
| α charge radius r_E(α) | 1.690 fm | NG L863, L892 |
| 2α potential V_BO(R) | +9.14 MeV @ 1.50 fm; **−2.405 MeV @ 4.20 fm**; 0 @ 6.0 fm; +0.486 MeV @ 10.50 fm | NG L1204 (A28) |
| α, ħc | 1/137.035999084; 197.3269804 MeV·fm | NG L152 |
| Card list | every N = Z = 2n row of the census, n = 1…25 | [ground-states.csv](../atlas/ground-states.csv) |

No measured value enters any derived number. AME2020 masses and the frozen charge-radius
table are read only by the error model.

### Equations

1. **Partition.** (Z,N) = (2n, 2n) → n α blocks (NG L1351; A8).
2. **Geometry** (A29). FCC sites with nearest-neighbour distance d₀ = 4.20 fm (the V_BO
   minimum). Seed one α at the origin. Add blocks one at a time, choosing by: innermost shell
   around the seed; then most contacts (|R_ij − d₀| < 10⁻⁹); then nearest the running
   centroid; then lexicographic order. This gives a triangle for n = 3 (¹²C), a regular
   tetrahedron for n = 4 (¹⁶O) and the 1 + 12 cuboctahedron for n = 13 (⁵²Fe), matching NG L1383.
3. **Energy** (A27, A28): E(n) = n·E_α + Σ_{i<j} V(R_ij), where V is piecewise-linear through
   the four V_BO points, +9.14 MeV inside 1.50 fm, and 4αħc/R beyond 10.50 fm. Output
   B/A = −E/(4n) in keV. AME B/A uses atomic masses; the electron-binding difference is below
   1 keV/nucleon here, far under the model error.
4. **Radius** (A30): r_E = √(⟨|R_i − R_cm|²⟩ + r_E(α)²).
5. **Geometry card:** text `"<n> alpha; fcc-central-shell; contacts=k; second-moment axes fm2=(…)"`
   plus `coords_fm` (centre-of-mass frame) for viewers and for machines #2–#4.

### Assumptions

A1, A2, A8, A11, A27, A28, A29; the radius also uses A30. Label `derived` on all three files.

### Leave-out scheme

Fixed before the first full run: **calibration = A ≤ 28** (⁴He … ²⁸Si, the sd-shell region
nearest to where the theory's own engine was developed). **Held-out = A ≥ 32.** The
uncertainty is unc = q₆₈(|relative residual| on calibration) × value. The audit block records
held-out coverage and every residual. Measured references: AME2020 `evaluated_non_extrapolated`
masses from [ground-states.csv](../atlas/ground-states.csv) (`#` estimates excluded) and
`radius_val` from the [frozen radius table](../atlas/charge-radii/charge_radii.csv).

### Output

`nuclear/cards/data/derived/alpha-bond-binding.json`, `alpha-bond-radius.json`,
`alpha-bond-geometry.json`:

```json
{"machine": "alpha-bond-binding", "property": "binding_energy_per_nucleon",
 "upstream_rev": "d2bda8d83b861568d0b79c8ab5d3c7d25769c766",
 "assumptions": ["A1","A2","A8","A11","A27","A28","A29"], "label": "derived",
 "audit": {"split": "calibration A <= 28, held-out A > 28", "rel_unc_q68": 0.01326, "...": "..."},
 "values": {"nuc-6-6": {"value": 7662.0, "unc": 102.0, "unit": "keV"}, "...": {}}}
```

Run: `python3 -B nuclear/theory/machines/alpha_bond.py [--outdir DIR]` (stdlib, 0.7 s).
**Not yet written to `cards/data/derived/`**: this worker writes only under `theory/`. The
coordinator runs it with the default `--outdir`.

### First run (scratch output, 2026-12-06)

| Nucleus | n_α | contacts | B/A model (keV) | B/A AME (keV) | Δ | r_E model (fm) | r_E meas (fm) | set |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| ⁴He | 1 | 0 | 7060.8 | 7073.9 | −0.19% | 1.690 | 1.6755 | cal |
| ⁸Be | 2 | 1 | 7361.4 | 7062.4 | +4.23% | 2.696 | — | cal |
| ¹²C | 3 | 3 | 7662.0 | 7680.1 | −0.24% | 2.956 | 2.4702 | cal |
| ¹⁶O | 4 | 6 | 7962.6 | 7976.2 | −0.17% | 3.078 | 2.6991 | cal |
| ²⁰Ne | 5 | 8 | 8019.9 | 8032.2 | −0.15% | 3.468 | 3.0055 | cal |
| ²⁴Mg | 6 | 11 | 8158.3 | 8260.7 | −1.24% | 3.626 | 3.057 | cal |
| ²⁸Si | 7 | 14 | 8252.2 | 8447.7 | −2.31% | 3.792 | 3.1224 | cal |
| ³²S | 8 | 17 | 8314.6 | 8493.1 | −2.10% | 3.976 | 3.2611 | held-out |
| ³⁶Ar | 9 | 20 | 8365.3 | 8519.9 | −1.81% | 4.098 | 3.3905 | held-out |
| ⁴⁰Ca | 10 | 23 | 8397.0 | 8551.3 | −1.80% | 4.225 | 3.4776 | held-out |
| ⁴⁴Ti | 11 | 27 | 8477.6 | 8533.5 | −0.66% | 4.296 | 3.6115 | held-out |
| ⁴⁸Cr | 12 | 31 | 8546.4 | 8572.3 | −0.30% | 4.348 | — | held-out |
| ⁵²Fe | 13 | 36 | 8650.9 | 8609.6 | +0.48% | 4.375 | — | held-out |
| ⁵⁶Ni | 14 | 40 | 8674.5 | 8642.8 | +0.37% | 4.507 | — | held-out |
| ⁶⁰Zn | 15 | 44 | 8690.7 | 8583.1 | +1.25% | 4.622 | — | held-out |
| ⁶⁴Ge | 16 | 48 | 8700.8 | 8528.8 | +2.02% | 4.721 | — | held-out |
| ⁶⁸Se | 17 | 52 | 8702.6 | 8477.0 | +2.66% | 4.834 | — | held-out |
| ⁷²Kr | 18 | 56 | 8700.6 | 8429.3 | +3.22% | 4.930 | 4.1635 | held-out |
| ⁷⁶Sr | 19 | 60 | 8695.4 | 8393.9 | +3.59% | 5.014 | — | held-out |
| ⁹²Pd | 23 | 75 | 8587.6 | 8275.6 | +3.77% | 5.413 | — | held-out |
| ¹⁰⁰Sn | 25 | 84 | 8568.5 | 8251.6 | +3.84% | 5.539 | — | held-out |

⁸⁰Zr, ⁸⁴Mo, ⁸⁸Ru and ⁹⁶Cd have only estimated (`#`) masses and are not scored. AME values are
computed from the census atomic masses (Z·M(¹H) + N·M(n) − M) with 931494.10242 keV/u.

**Earned error bars.** Binding: calibration q₆₈ = 1.33%, held-out coverage 5/14 = 36%. The
error model is too narrow beyond ⁵⁶Ni, where the model overbinds by 1–4%. Radius: q₆₈ = 19.0%,
held-out coverage 2/5. Radii are systematically about 15–21% too large, because α centres sit
at the 2α pocket distance (4.20 fm) instead of overlapping.

**What it says about the theory.** With nothing but the theory's own α energy and the minimum
of its own 2α potential, bond counting reproduces α-conjugate binding to within 2.3% from ¹²C
to ⁶⁰Zn. This is the Hafstad–Teller α-particle-model regularity (Phys. Rev. 54, 681 (1938)†):
the bond energy the theory produces, 2.405 MeV, is the right size. This is a consistency check
of the 2α potential and the α energy. It does not show the trefoil picture is needed. ⁸Be is
overbound by 2.4 MeV because the classical minimum omits zero-point motion; NG's own quantum
⁸Be (−56.57 MeV, L1251) shows the size of that term. The growing overbinding past ⁵⁶Ni is
where real N = Z nuclei lose to Coulomb and symmetry energy, which pairwise V_BO does not
capture (A27).

**Next steps for #1:** (i) recompute V_BO(R) from M04 instead of four points (A28); (ii) add
harmonic zero-point energy from the V_BO curvature; (iii) #1b: extend to every (Z,N) with
non-α blocks.

---

## Machine #2 — `alpha-gas-0plus` (best expensive-for-conventional target; specified)

**Property:** `cluster_state_energy[0+ alpha-gas]`, the excitation energy in keV of the
lowest dilute n-α 0⁺ state on `nuc-2n-2n`, n = 3…7 (¹²C … ²⁸Si), later up to n = 10. Also
written: the energy relative to the nα threshold, E − n·E_α, which needs no ground-state
reference.

### Inputs

- E_α(0) = −28.243 MeV; M_α = 2M_p + 2M_n + E_α (NG L934).
- V_BO(R): **recomputed** from M04 `run_section20_covariant_closure` (its 15-point two-α mesh,
  M04 L3153–3208), tabulated once and frozen with a hash. The four-point fallback is A28.
- Ground-state reference E_gs: machine #1 (same potential, so the same systematics), with NG's
  −92.288 MeV for ¹²C printed alongside as his value.

### Equations

n identical bosons of mass M_α, mass-weighted hyperradius ρ² = Σ_i |r_i − R_cm|², d = 3(n−1).
Expand in symmetric hyperspherical harmonics K = 0, 2, 4, 6, as NG does for 3α (L1227):

  [−(ħ²/2M_α) d²/dρ² + (ħ²/2M_α)·(K + (d−1)/2)(K + (d−3)/2)/ρ²] u_K(ρ) + Σ_K′ U_KK′(ρ) u_K′(ρ) = E u_K(ρ),

with U_KK′(ρ) = (n(n−1)/2)·⟨K|V_BO(r₁₂)|K′⟩. For K = K′ = 0 the projection is the
standard one-dimensional integral over the hyperangle φ with r₁₂ = √2 ρ sin φ and weight
sin²φ cos^(d−4)φ. Higher K follow from Jacobi-polynomial hyperharmonics. Solve on a uniform
ρ grid (0–40 fm, 2000 points, Dirichlet at both ends). Then check the box: the selected state
must move by less than 10 keV when the box grows to 60 fm. Otherwise it is a continuum state
and is reported as "no quasi-bound gas state".

**Selecting the gas state:** NG takes eigenvalue index 1 for ¹²C (M04 L3202). We generalise
this to "the eigenstate with the largest ⟨ρ²⟩ that is quasi-bound below the hyperradial
Coulomb barrier top". The rule is validated by requiring that it picks NG's state for ¹²C and
reproduces about 7.47 MeV (in his reference) before any n ≥ 4 value is published. New
assumption to log when built: **A31** (selection rule), **A32** (K_max = 6 truncation).

### Leave-out and comparators

No fitted parameters. Calibration of the error model: ¹²C Hoyle (ENSDF `nuc-6-6-L2`). Held
out: candidate α-condensate 0⁺ levels in ¹⁶O, ²⁰Ne, ²⁴Mg and ²⁸Si from ENSDF adopted levels
(via the measured layer). Assignments are contested, so each comparison carries `tentative`.
Also compare the threshold-relative energy with the nα threshold from AME.

### Cost and output

Each nucleus is a 4-channel × 2000-point banded eigenproblem: well under 1 s. The one-time
V_BO recomputation runs M04 section 20 (minutes; run on tosh/cake via `tools/ilk-remote`, not
on gold). Output `nuclear/cards/data/derived/alpha-gas-0plus.json` with
`assumptions: ["A1","A2","A11","A27","A28","A31","A32"]` and label `derived`.

### Why it is worth it

If the theory's single 2α potential gives sensible nα gas states for n = 4–7, the result is
cheap and checkable where conventional ab initio is expensive. If it fails, it fails on a
calculation the theory itself chose as a showcase.
