<!-- openai/gpt-6.2-astra#xhigh · revise · ses_dae70d0b2ffe4quG4z04PGsjFx · 127 s -->

**Objection ledger**

- **Intrinsic skin — conceded and fixed.** The common subtraction in `rE` belongs to the charge operator. For the unequal-width ⁴He fixture I get an intrinsic skin of **0.68527538 fm**, not 1.500 fm. Use the determinant’s intrinsic point radii for skins only.
- **Unbound anchors — conceded and fixed.** An interior width minimum is not a binding test. Check neutron **and proton** removal against already calculated endpoints, including ⁷⁸Ni even though its AME2020 mass is extrapolated.
- **Asymmetric normalization — conceded and fixed.** A one-pair exchange test cannot detect division by \(Z^2\) instead of \(ZN\). Add a constant-compliance many-particle identity before the code freeze.
- **Global \(\bar\Sigma\) — conceded.** It changes both the even-channel polynomial and the Coulomb multiplier. Report the Coulomb change separately.

## Revised preregistration

**Freeze eight spherical, two-width forecasts, not a chart survey.** No reserved Slater energy was computed for this design. `01ada1f` M05 had a scale collapse; [`03af72a` fixes it](../../../../nuclear/theory/results/m05-final-audit.md) but supplies no heavy-anchor geometry generator. Neither tournament is the forecast.

| Effective split | Reserved anchors | Auxiliary endpoints |
|---|---|---|
| Dev | ⁴⁸Ca, ¹³²Sn, ¹⁴⁶Gd | ²⁰⁶Pb |
| Holdout | ⁷⁸Ni, ⁹⁰Zr, ²⁰⁸Pb | ⁴⁰Ca (exposed replay) |
| Lockbox | ⁶⁸Ni, ¹⁰⁰Sn | ⁶⁶Ni |

I verified all eleven memberships from the scripts’ rules and metadata: 726 lockbox IDs, digest `60332998bfeaf87b`. Archive `lockbox.py` and `holdout.py` output before signing. Assign contrasts the stricter endpoint split. These anchors are calculator-unseen, not experiment-blind.

**Occupations and Hamiltonian.** Use the [replay](../../../../nuclear/theory/results/anchor-slater.md) filling through 28. Above it, fill complete multiplets in the following order for either species (radial indices start at zero):

| Population interval | Successive multiplets |
|---|---|
| 28–50 | \(1p_{3/2},0f_{5/2},1p_{1/2},0g_{9/2}\) |
| 50–82 | \(0g_{7/2},1d_{5/2},1d_{3/2},2s_{1/2},0h_{11/2}\) |
| 82–126 | \(0h_{9/2},1f_{7/2},0i_{13/2},2p_{3/2},1f_{5/2},2p_{1/2}\) |

Magicity is assumed, not predicted. Both \(S_{2n}\) daughters remove a complete \(p_{1/2}\) multiplet.

Primary: `pair_mean`, full `STEP12_BANK_B85` even-channel quartic, \(\kappa=1/2\). [#105, 7 Dec 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) specifies `poly[ch](Σ_ab)`. Our rotation-invariant extension of NG’s cluster spectator subtraction (L958) uses half the two species means minus their mutual wake: ordered like trace divided by \(Q(Q-1)\), unlike direct trace by \(ZN\). Clip polynomial arguments to \([0,3.6]\); log clipping. NG describes a two-body spin–orbit torque (L1124ff); halve the occupied self-generated field sum for pair counting. This normalization is our convention, not an author-derived coefficient. Retain replay choices 3 and 5–9, including kinetic compliance and CM, \((1+\Sigma_{pp})V_\mathrm{Coul}\), literal `rE`, and pure HO (\(K=0\)). No light-core agreement selects a reading.

Re-minimize five one-change variants: global \(\bar\Sigma\) at **both** sites; \(\kappa=0\); \(\kappa=1\); scalar secant; scalar curvature. For clipped \(x\), bank coefficient polynomial \(P\), and M05 α reference \(t=\texttt{sig_pp_4}\) (like) or `sig_pn_4` (unlike), the secant is \(P(0)+[P(t)-P(0)]x/t\). Curvature keeps like secants and replaces pn by \(P(0)+P'(0)x+[P(t)-P(0)-tP'(0)](x/t)^2\). These are Slater analogues, not exact C3/IE4 contractions. Same scorer for all; no variant promotion.

**Release gates before reserved use.**

1. Repair unequal-width pn spatial exchange with mixed-width products at each coordinate. For \(b_p=1,b_n=2\) fm, kernel \(e^{-r_{12}^2/(4\,\mathrm{fm}^2)}\), require direct/exchange \(0.2962962963/0.2120123712\) for \(0s,0s\), \(0.1646090535/0.0188455441\) for \(0s,0p_x\), absolute tolerance \(10^{-8}\). On exposed cores require legacy axis vs legacy dense, then corrected axis vs corrected dense, within 1 keV; record, do not suppress, the correction.
2. Inject constant spin-independent compliance \(c=1\) as an identity tensor, not a zero Gaussian exponent. Use synthetic populations 2 and 8, then swap labels. Require unlike trace \(ZNc\) in both directions, like traces \(Q(Q-1)c\), species means \((A-1)c\), and all three **unclipped** spectator arguments \((A-2)c\), within \(10^{-10}\).
3. For centered determinants use \(D_q=\langle|\sum_{i\in q}\mathbf r_i|^2\rangle=Q r_{q,\rm lab}^2-\sum_{ij\in q}|\langle i|\mathbf r|j\rangle|^2\). Then \(r_{q,\rm int}^2=r_{q,\rm lab}^2-2D_q/(AQ)+(D_p+D_n)/A^2\). Require intrinsic mean squares \((1.6875,3.9375)\) fm² for the unequal-width ⁴He fixture; \((1.35,2.10)\) fm² for filled proton \(0s\), neutron \(0s,0p\), both widths 1 fm. Tolerance \(10^{-8}\) fm²; the second fixture tests exchange.
4. Require completed scaling receipts. On cake/tosh, one thread/evaluation, re-minimize **every endpoint for every reading** with replay L-BFGS-B, widths \([0.9,3.5]\) fm, starts \((1.4,1.4),(2.4,2.4)\). Use \((n_q,n_x,n_{\rm LS},R_{\rm LS}/\mathrm{fm})=(40,481,351,14),(64,1201,1051,21)\). Require successful interior minima and spreads ≤0.05 MeV in energy, 0.001 fm in radii/skins, 0.10 MeV in binding contrasts and 0.01 fm² in Ca shift. Publish the lower fine-grid minimum; a decision straddled by the numerical spread is unresolved. Re-time corrected high-shell dummies at both resolutions. The [old tosh receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/cost-tosh.json) is 0.516 s and 84.6 MiB, not a corrected timing. Stop at 8 GiB/evaluation or 48 forecast core-hours; noncompletion is not a physics miss.

**Scores.** Residual = model minus reference; RMS unweighted. Mass controls: Geant4 v11.2.0 `block_bond.py:LD_G4,ld_terms`, and the same five terms refitted by unweighted least squares on AME2020 measured dev/non-lockbox \(Z,N\ge8\), excluding all eleven IDs. Publish fit IDs and coefficients. Compare every applicable observable on identical rows to `massexplorer-sly4.csv` (Erler et al. 2012, BMEX `e13ecb2`; fitted functional, possible calibration overlap).

| Observable | Frozen pass rule |
|---|---|
| Necessary binding | For each endpoint require \(B_\mathrm{nuc}=-E>0\) and greater nuclear binding than every calculated lighter same-\(Z\) **or** same-\(N\) endpoint of that reading. A resolved violation is a physical miss: retain constrained radius and residual, deny bound-state credit there and roster promotion. Passing does not exclude untested breakup channels. |
| Absolute binding | Seven anchors excluding ⁷⁸Ni (`#`). AME2020 `mass_1.mas20.txt`, March 2021, tabulated errors. Convert nuclear binding to AME convention by adding \(B_\mathrm{el}(Z)-Z(13.6057\,\mathrm{eV})\) per [models §2](../../../../nuclear/cards/data/models/README.md). RMS ≤5 MeV and ≤ each LD RMS. |
| Neutron addition | \(S_{2n}\) for ⁶⁸Ni and ²⁰⁸Pb: each absolute error ≤2 MeV against AME2020 `rct1.mas20.txt` with quoted uncertainties. Gains \((B_{48}-B_{40})/8\) in Ca and \((B_{132}-B_{100})/32\) in Sn: each ≤1 MeV/neutron error. Propagate mass covariance if available, else report summed endpoint uncertainties divided by neutron count as an upper bound. Each two-row RMS must also be ≤ **each** LD and SLy4 RMS. |
| Charge radius | Six anchors excluding ⁷⁸Ni and ¹⁰⁰Sn. Literal `rE` RMS ≤0.05 fm against Angeli–Marinova (2013), except ⁶⁸Ni from [Malbrunot-Ettenauer et al., v1, 2021](https://arxiv.org/abs/2112.03382v1); retain tabulated uncertainties. |
| Ca shift | \(r_E^2(48)-r_E^2(40)\): absolute error ≤0.05 fm² against [García Ruiz et al., v1, Table I](https://arxiv.org/html/1602.07906v1), \(0.001(3)[10]\) fm². Zero passes; the literal charge operator omits spin–orbit charge current. |
| Point skin | Both intrinsic \(r_n-r_p\) within one combined uncertainty: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm0.0354\) fm (experimental and model errors in quadrature); [combined PREX v2](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. These are extracted skins. |

**Decision and record.** Passing neutron addition on physically admissible endpoints earns differential credit even if absolute binding fails elsewhere. Adding radius, shift and skin passes earns multi-observable credit. Only all panels, roster stability, and absolute binding RMS ≤ SLy4 earn a new preregistration for the next occupation class. Otherwise stop expansion. No outcome here measures bulk \(J=32\)–38 MeV independently of surface, shell and Coulomb effects.

Commit design first; then code, engine/bank, scorer, data and split hashes before any reserved calculation. Commit predictions before joining truth. Per nucleus and reading publish occupations, widths, energy components, compliances, \(B,B/A\), lab/intrinsic and charge radii, skin, contrasts, threshold margins, convergence, setup/marginal cost and RSS; then references, uncertainties, residuals and controls. Keep missing measurements unscored without changing denominators. Score holdout once at lap end, lockbox only at its next permitted logged opening; joint verdict **pending** until then. No protected residual guides repairs.

VERDICT: REVISED
