<!-- openai/gpt-6.2-astra#xhigh · propose · ses_dae82472bffeSxMI9ZuqXbnui3 · 278 s -->

**Freeze all eight anchors, but not eight measured-mass scores.** The decisive test is whether the *same* determinant predicts binding and size across neutron excess. Give a separate, narrower verdict for isotope differences. Do not infer a nuclear-matter symmetry coefficient from either verdict.

### Roster and scoring data

I checked `lockbox.py` and `holdout.py`: the lockbox has 726 IDs, digest `60332998bfeaf87b`. Below are the **scoring uncertainties**, not inputs to the minimizer. Mass uncertainties are from AME2020 mass excess; charge-radius uncertainties are from Angeli–Marinova (2013), except for ⁶⁸Ni ([arXiv:2112.03382](https://arxiv.org/abs/2112.03382), pinned post-2020 card).

| Anchor | Effective split | Mass σ (keV) | \(r_{\rm ch}\) σ (fm) |
|---|---|---:|---:|
| ⁴⁸Ca | dev, reserved | 0.018 | 0.0020 |
| ⁶⁸Ni | lockbox | 2.981 | 0.003 |
| ⁷⁸Ni | holdout | **not measured in AME2020** | — |
| ⁹⁰Zr | holdout | 0.118 | 0.0010 |
| ¹⁰⁰Sn | lockbox | 240.01 | — |
| ¹³²Sn | dev, reserved | 1.976 | 0.0076 |
| ¹⁴⁶Gd | dev, reserved | 4.076 | 0.0140 |
| ²⁰⁸Pb | holdout | 1.148 | 0.0013 |

Predict \(B=-E,r_{\rm ch},r_n-r_p\) for **every** row. Score seven masses and six radii; AME `#` is not a measurement. Use `ame-nubase-radii.csv`, `label=measured`, ground states only. Convert nuclear \(B\) to AME binding by **adding** \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) per `cards/data/models/README.md` §2. Use the same convention for every mass difference.

Freeze separate species occupations: closures 20/28/50/82/126 exactly as in [#105, 7 Dec 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707); 40 fills through oscillator shell 3, and 64 adds \(0g_{7/2},1d_{5/2}\) to 50. These are prescribed configurations, not a prediction of magicity. Add just **two auxiliary determinants**: ⁶⁶Ni and ²⁰⁶Pb, removing the entire neutron \(1p_{1/2}\) and \(2p_{1/2}\) doublets respectively. This tests two actual \(S_{2n}=B(Z,N)-B(Z,N-2)\), with both endpoints minimized by each model; AME2020 `rct1` errors are 3.292 and 0.1085 keV. Do not insert a measured daughter, use fractional occupations, or call an eight-neutron interval \(S_{2n}\).

### Operator freeze

Use pure HO (`n_rad_extra=0`), two independent widths. The author explicitly asks for the **bounded degree-four polynomial**, even warning against the linear secant. Use `eval_poly` including its [0,3.6] clip. For its argument use `pair_mean`, lines 504–519 of `anchor_slater.py`: half the two species’ mean wakes minus their mean mutual wake. This implements spectator exclusion without assigning physical significance to occupied-orbital labels; NG line 958 gives the analogous subtraction for *clusters*. The species average is our closure, not an upstream theorem. Use \(\kappa=1/2\) on the summed occupied \(V_{LS}\) field: NG lines 1124ff specify a two-body torque, not an external field. Retain CHOICE-3,5–7,9 of the replay. For intrinsic point skins subtract the same HO CM mean-square term used in CHOICE-9 from each point mean square **before** taking roots; do not use \(r_n-r_{\rm ch}\).

Re-minimize five one-change variants: global `bar` instead of pair mean; \(\kappa=0,1\); C3-like secant and IE4-like curvature. Define the last two as **scalar Slater analogues**, not the cluster contractions: for each even-channel bank vector \(P\), use the line through \(P(0),P(s_*)\), with M05’s fixed alpha reference `sig_pp_4` for both like species and `sig_pn_4` for pn. For the curvature variant keep like channels secant and use the pn quadratic through those endpoints with derivative \(P'(0)\). Same clipped argument, unchanged odd and Coulomb operators. No additive three-body term, fitted coefficient, or best-variant verdict. Later author clarification gets a dated separate version.

### Cheapest first step and numerical veto

**Before spending one reserved evaluation, test unequal-width pn exchange.** `gauss_1d` forms same-width products at each coordinate; `_traces` swaps ket *indices* on that tensor. A spatial exchange must also swap the ket widths. For isolated normalized 0s orbitals \(b_p=1.5,b_n=2\) fm and Gaussian exponent \(0.25\ {\rm fm}^{-2}\), the direct and spatial-exchange matrix elements must be **0.2437834332 and 0.2321287644**, respectively (analytic Gaussian integration). Require both within \(10^{-8}\). Equal-width Brink tests and axis-versus-dense agreement cannot catch a shared error here. If it fails, correct the mixed-width integrals, keep the old implementation as regression control, and document the numerical change before hashing.

Require corrected dense/axis agreement <1 keV on exposed cores and committed scaling receipts. The existing `anchor-slater-scale-work/cost-tosh.json` reports **0.516 s, 84.6 MiB** at dummy \(i_{13/2},K=0\); not a Pb optimization timing. Use cake/tosh, single-thread workers, hard cap 8 GiB/evaluation and 12 core-hours total. From starts (1.5,1.5) and (2.5,2.5) fm require interior minima within 0.05 MeV and 0.001 fm in radii on [0.9,3.5]²; re-minimize with refined quadrature and doubled SO integration extent at fixed or finer spacing to the same tolerances. Otherwise record numerical failure, not a physical miss or a dropped outlier.

### Scorecard and decision

Comparators: fixed Geant4 v11.2.0 `block_bond.ld_terms/LD_G4` in AME convention; same five terms, unweighted least squares to measured AME dev masses \(N,Z\ge8\) excluding lockbox, all targets, auxiliaries and ⁴⁰Ca; and Skyrme `massexplorer-unedf0.csv` (BMEX `e13ecb2`, fitted functional, calibration overlap possible). I checked UNEDF0 has masses, radii and skins for every required endpoint. Derive its differences identically. LD has no skin prediction.

| Observable | Frozen pass rule |
|---|---|
| Absolute \(B\) | Unweighted RMS ≤5 MeV and no worse than either LD on the same seven. |
| \(r_{\rm ch}\) | RMS ≤0.04 fm, no individual miss >0.08 fm. |
| \(S_{2n}\) | Both signs correct, both absolute errors ≤2 MeV, RMS no worse than either LD. |
| ⁴⁸Ca–⁴⁰Ca charge shift | \(\delta r_{\rm ch}^2\) within 0.05 fm² of **0.001(3)[10] fm²**, [Garcia Ruiz et al., Table 1, 2016](https://arxiv.org/html/1602.07906v1); use model ⁴⁰Ca, also show zero-shift control. |
| Point skins | Both within two combined σ: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm0.026_{\rm exp}\pm0.024_{\rm model}\) fm (quadrature); [PREX combined, 2021](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. Others prediction-only. |

**Useful despite wrong absolute binding** requires the primary to pass \(S_{2n}\), Ca shift and both skins, and match or beat UNEDF0 on \(S_{2n}\) RMS. That earns a *differential-only replication*, not a mass survey. A chart-wide follow-up additionally requires absolute mass and radius passes and RMS no worse than UNEDF0 on both. Otherwise stop. These finite-nucleus tests probe isospin dependence; even perfect scores cannot establish \(J=32\!-\!38\) MeV without a separate Coulomb-free homogeneous-matter curvature calculation.

Commit design, then full solver/bank/occupations/scorer/data hashes after scaling, then timestamp all predictions **before** joining measurements. Score holdout once at lap end; defer every lockbox-dependent score (including ⁶⁶Ni) until the next permitted opening after `2ed5025`, logging it once. No promotion while scores are pending. Publish per-nucleus primary and variant widths, terms, pair stresses/clipping, radii, numerical shifts, time/RSS, signed residuals, experimental errors, comparators and missingness. Show subset and pooled scores, never select on residuals. This tests #105, not M05’s shape tournament: the scale collapse at `01ada1f` was repaired at `03af72a`; the lack of a heavy shape-selection rule was not.

VERDICT: PROPOSAL
