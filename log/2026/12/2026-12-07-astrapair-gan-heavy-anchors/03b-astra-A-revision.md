<!-- openai/gpt-6.2-astra#xhigh · revise · ses_dae67ca23ffeD2ymXp649o4T0Y · 175 s -->

**Objection ledger**

- **Missing ⁵⁶Ni — conceded.** A positive \(S_{2n}(^{68}\mathrm{Ni})\) can coexist with ⁶⁶Ni lying above ⁵⁶Ni plus ten free neutrons. Add ⁵⁶Ni as a threshold-only endpoint, minimized with each corrected reading. Use neither its legacy energy nor its measured mass.
- **Mass ordering is not a dissociation calculation — conceded.** I checked the M05 bank at \(b=1.43\) fm: for two infinitely separated α determinants the `pair_mean` pp argument changes from 0.141805 to 0.189021. The rule below compares *separately calculated bindings*. It does not locate a continuum threshold on the parent energy surface.
- **Equal-compliance fixture misses incorrect species weighting — conceded.** Keep the pair-count test and add unequal channel constants. The global argument must be 2.1 at both its use sites, not 2.25.

## Revised preregistration

**Freeze eight spherical, two-width forecasts and four auxiliary endpoints.** No reserved Slater energy was computed for this design. M05’s `01ada1f` cluster kernel had a scale collapse; [`03af72a` fixes it](../../../../nuclear/theory/results/m05-final-audit.md) but does not supply heavy-anchor geometries. Neither tournament is this forecast.

| Effective split | Reserved anchors | Auxiliary endpoints |
|---|---|---|
| Dev | ⁴⁸Ca, ¹³²Sn, ¹⁴⁶Gd | ²⁰⁶Pb |
| Holdout | ⁷⁸Ni, ⁹⁰Zr, ²⁰⁸Pb | ⁴⁰Ca (exposed replay) |
| Lockbox | ⁶⁸Ni, ¹⁰⁰Sn | ⁶⁶Ni; ⁵⁶Ni (exposed, threshold only) |

I checked all twelve memberships against the split rules and metadata: 726 lockbox IDs, digest `60332998bfeaf87b`. Archive `lockbox.py` and `holdout.py` outputs at signing. A measured contrast inherits the stricter endpoint split. The reserved anchors are calculator-unseen, not experiment-blind.

**Occupations.** Fill complete multiplets separately for protons and neutrons, following the [replay](../../../../nuclear/theory/results/anchor-slater.md) through 28, then the following fixed order (zero-based radial indices):

| Population | Successive multiplets |
|---|---|
| 28–50 | \(1p_{3/2},0f_{5/2},1p_{1/2},0g_{9/2}\) |
| 50–82 | \(0g_{7/2},1d_{5/2},1d_{3/2},2s_{1/2},0h_{11/2}\) |
| 82–126 | \(0h_{9/2},1f_{7/2},0i_{13/2},2p_{3/2},1f_{5/2},2p_{1/2}\) |

Thus both two-neutron daughters remove a complete \(p_{1/2}\) multiplet. Closure is an input, not a successful prediction.

**Primary Hamiltonian: `pair_mean`, full quartic, half spin–orbit field.** [#105, 7 December 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) explicitly asks for the bounded degree-four `poly[ch](Σ_ab)`. For its undefined argument, extend NG’s spectator subtraction (L958) by averaging over occupied species spaces: \(x_{qq'}=(\bar\Sigma_q+\bar\Sigma_{q'})/2-u_{qq'}\), with \(u_{qq}\) the ordered like direct-minus-exchange compliance trace divided by \(Q(Q-1)\), and \(u_{pn}\) the unlike direct trace divided by \(ZN\). This is basis-invariant, not fragment-additive. Clip only polynomial arguments to \([0,3.6]\); record clipping. Use raw \(1+x_{pp}\) on full pp Coulomb. Count half the occupied self-generated \(V_{LS}\) field sum because its source is the same nucleons. The spectator completion and half-factor are ours, not author determinations. Keep replay choices 3 and 5–9, including kinetic compliance, CM treatment, literal charge operator and pure HO (\(K=0\)). No choice uses light-core agreement.

Re-minimize five one-change variants: particle-weighted global \(\bar\Sigma\) at both polynomial and Coulomb sites; \(\kappa=0\); \(\kappa=1\); scalar secant; scalar curvature. For clipped \(x\), bank polynomial \(P\), and M05 α reference \(t=\texttt{sig_pp_4}\) (like) or `sig_pn_4` (unlike), the secant is \(P(0)+[P(t)-P(0)]x/t\). Curvature retains like secants and uses \(P(0)+P'(0)x+[P(t)-P(0)-tP'(0)](x/t)^2\) for pn. These are Slater analogues, not exact C3/IE4. Score all readings identically; never promote a variant retrospectively.

**Release gates before reserved calculations:**

1. Correct unequal-width pn spatial exchange using mixed-width products at each coordinate. For widths 1 and 2 fm and kernel \(e^{-r_{12}^2/(4\,\mathrm{fm}^2)}\), require direct/exchange \(0.2962962963/0.2120123712\) for \(0s,0s\), \(0.1646090535/0.0188455441\) for \(0s,0p_x\), tolerance \(10^{-8}\). Require legacy axis/dense and corrected axis/dense energies separately within 1 keV on exposed fixtures; publish the correction.
2. Inject constant compliance as identity matrix elements. At \(Z=2,N=8\) and with labels swapped, unit constants must give ordered like traces \(Q(Q-1)\), unlike traces \(ZN\) both ways, species means \(A-1\), raw pair arguments \(A-2\). With \((c_{pp},c_{nn},c_{pn})=(0.1,0.2,0.3)\) at \((2,8)\), require means \((2.5,2.0)\), primary arguments \((2.4,1.8,1.95)\), global polynomial input 2.1 and Coulomb multiplier 3.1. Tolerance \(10^{-10}\).
3. Use intrinsic **point** radii for skins, not the charge operator’s common subtraction. For centered determinants set \(D_q=Q r_{q,\rm lab}^2-\sum_{ij\in q}|\langle i|\mathbf r|j\rangle|^2\), \(r_{q,\rm int}^2=r_{q,\rm lab}^2-2D_q/(AQ)+(D_p+D_n)/A^2\). Require proton/neutron mean squares \((1.6875,3.9375)\) fm² for ⁴He at widths \((1,2)\) fm; \((1.35,2.10)\) fm² for filled proton \(0s\), neutron \(0s,0p\), both widths 1 fm. Tolerance \(10^{-8}\) fm².
4. Require completed scaling receipts and corrected high-shell dummy timings on cake/tosh. The [legacy tosh receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/cost-tosh.json) is 0.516 s and 84.6 MiB at \(N_{\max}=6,K=0\), not a fine-grid guarantee. Schedule \(12\times6\times2\times2=288\) minimizations: replay L-BFGS-B, widths \([0.9,3.5]\) fm, starts \((1.4,1.4),(2.4,2.4)\); grids \((n_q,n_x,n_{LS},R_{LS}/\mathrm{fm})=(40,481,351,14),(64,1201,1051,21)\). Require successful interior minima and spreads ≤0.05 MeV in energy, 0.001 fm in radii/skins, 0.10 MeV in binding differences and 0.01 fm² in Ca shift. Report lower fine-grid minimum. A decision boundary crossed by the numerical range means unresolved. One thread/evaluation; hard caps 8 GiB/evaluation and 48 forecast core-hours. Noncompletion is not a physics miss.

**Scoring.** Residual = prediction minus reference; RMS unweighted. Compare identical rows to Geant4 v11.2.0 `block_bond.py:LD_G4,ld_terms` for binding observables, its five coefficients refitted by unweighted least squares to measured AME2020 dev/non-lockbox \(Z,N\ge8\) excluding all twelve IDs, and [the published SLy4 table](../../../../nuclear/cards/data/models/README.md) (`massexplorer-sly4.csv`, Erler et al. 2012, BMEX `e13ecb2`) for every applicable observable. Publish fit IDs, coefficients and possible calibration overlap.

| Panel | Frozen rule |
|---|---|
| Necessary mass ordering | Each \(B_\mathrm{nuc}=-E>0\) and greater than every lighter same-\(Z\) or same-\(N\) endpoint’s binding for that reading. Explicitly include \(B(^{66,68,78}\mathrm{Ni})-B(^{56}\mathrm{Ni})\). Require positive margins throughout the numerical range. A resolved violation denies bound-state credit there and roster promotion; retain the constrained result. Passing does not establish stability against untested channels. |
| Absolute binding | Seven anchors excluding AME-extrapolated ⁷⁸Ni. AME2020 `mass_1.mas20.txt` (2021 release), tabulated errors; add \(B_{\rm el}(Z)-Z(13.6057\,\mathrm{eV})\) to nuclear binding per models §2. RMS ≤5 MeV and ≤ each LD RMS. |
| Neutron addition | \(S_{2n}=B(Z,N)-B(Z,N-2)\) for ⁶⁸Ni and ²⁰⁸Pb: each error ≤2 MeV in magnitude against AME2020 `rct1.mas20.txt` with quoted errors. Gains \((B_{48}-B_{40})/8\) in Ca and \((B_{132}-B_{100})/32\) in Sn: each error ≤1 MeV/neutron. Propagate mass covariance if available, otherwise quote summed endpoint uncertainties divided by neutron count as an upper bound. Each two-row RMS must also be ≤ both LD and SLy4 RMS values for that contrast. |
| Charge radius | Six anchors excluding ⁷⁸Ni and ¹⁰⁰Sn. Literal replay \(r_E\) RMS ≤0.05 fm against Angeli–Marinova (2013), except ⁶⁸Ni from [Malbrunot-Ettenauer et al., 2021 v1](https://arxiv.org/abs/2112.03382v1); retain tabulated uncertainties. |
| Ca isotope shift | \(r_E^2(48)-r_E^2(40)\): absolute error ≤0.05 fm² against [García Ruiz et al., 2016, Table I](https://arxiv.org/html/1602.07906v1), \(0.001(3)[10]\) fm². Zero passes; agreement alone does not establish a mechanism. |
| Neutron skin | Both intrinsic \(r_n-r_p\) within one quoted combined uncertainty: [CREX v2](https://arxiv.org/abs/2205.11593v2), \(0.121\pm0.0354\) fm (experimental and extraction errors in quadrature); [combined PREX v2](https://arxiv.org/abs/2102.10767v2), \(0.283\pm0.071\) fm. |

**Decision and record.** Passing neutron addition on admissible endpoints earns differential credit even if absolute binding fails. Passing radius, shift and skin as well earns multi-observable credit. Only the primary passing every panel, full-roster mass ordering and absolute-binding RMS ≤ SLy4 earns a new preregistration for the next occupation class; otherwise stop expansion. These finite-nucleus contrasts do not independently measure bulk \(J=32\)–38 MeV.

Commit design first; then calculator, engine/bank, scorer, data and split hashes before reserved computation. Commit predictions before joining truth. Per endpoint and reading publish occupations, widths, energy components (Coulomb separately), compliances, \(B,B/A\), lab/intrinsic and charge radii, skin, contrasts, ordering margins, convergence, setup/marginal cost and peak RSS. Then publish references, uncertainties, residuals and controls; no ⁵⁶Ni truth join, denominator changes or missing-row substitutions. Score holdout once at lap end and lockbox only at its next permitted logged opening. Until then the joint verdict is pending. No protected residual may guide repairs.

VERDICT: REVISED
