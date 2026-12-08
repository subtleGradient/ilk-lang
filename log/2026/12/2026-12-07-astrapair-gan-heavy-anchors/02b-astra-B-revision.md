<!-- openai/gpt-6.2-astra#xhigh · revise · ses_dae70d075fferKKl4btQE9Dbd3 · 158 s -->

### Objection ledger

- **Proton-removal thresholds — conceded.** Neutron binding differences cancel element-dependent errors. Test every available same-\(N\) proton-removal threshold as well as every same-\(Z\) neutron-removal threshold, using nuclear energies.
- **Ca-shift convergence — conceded.** I reproduced the counterexample: endpoint changes of 0.0009 fm move the shift from 0.047000 to 0.059576 fm². Test the shift itself; a numerical range crossing a decision boundary is unresolved.
- **Neutron-addition credit — fixed.** Judge short separations and long gains separately against all three mass controls. A charge-radius miss cannot erase a successful neutron-addition forecast.
- **UNEDF0 exposure — conceded.** Tables II–III confirm fitted masses and charge-derived proton radii for both Ca and both Pb endpoints. Label those comparisons.
- **Intrinsic-radius regression — conceded.** The unequal-width two-particle identity misses an exchange omission. I reproduced the proposed many-particle fixture: 0.287243 fm with exchange, 0.230310 fm without.

### Revised preregistration

**Freeze all eight anchors, not a subset selected for favorable binding.** Predict nuclear binding \(B_{\rm nuc}=-E\), rms charge radius, and intrinsic point-neutron minus point-proton rms radius. No reserved Slater calculation was made. These are model-unseen tests against public evaluations, not blind experiments.

| Anchor | Effective split | AME2020 mass-excess σ (keV) | Charge-radius σ (fm) |
|---|---|---:|---:|
| ⁴⁸Ca | reserved dev | 0.018 | 0.0020 |
| ⁶⁸Ni | lockbox | 2.981 | 0.003 |
| ⁷⁸Ni | holdout | extrapolated; unscored | — |
| ⁹⁰Zr | holdout | 0.118 | 0.0010 |
| ¹⁰⁰Sn | lockbox | 240.01 | — |
| ¹³²Sn | reserved dev | 1.976 | 0.0076 |
| ¹⁴⁶Gd | reserved dev | 4.076 | 0.0140 |
| ²⁰⁸Pb | holdout | 1.148 | 0.0013 |

I checked the split functions: 726 lockbox cards, digest `60332998bfeaf87b`. Auxiliary endpoints are ⁴⁰Ca (exposed holdout), ⁶⁶Ni (lockbox), ²⁰⁶Pb (dev). Assert **seven masses and six radii** from `cards/data/measured/ame-nubase-radii.csv` (AME2020; Angeli–Marinova 2013, measured ground states), including for the sixth radius instead the `post2020/properties_long.csv` key `nuc-28-40,charge_radius,post2020:arXiv:2112.03382` ([source](https://arxiv.org/abs/2112.03382v1)). No replacement rows.

**Hamiltonian and occupations.** Follow [#105, 7 Dec 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707): spherical pure HO (\(K=0\)), independent energy-minimizing widths. For species counts 20/40 fill shells through 2/3 respectively. For 28/50/82/126 fill through 2/3/4/5 plus the next stretched \(f_{7/2}/g_{9/2}/h_{11/2}/i_{13/2}\) multiplet. For 64 add \(0g_{7/2},1d_{5/2}\) to 50. Remove entire neutron \(1p_{1/2}\) and \(2p_{1/2}\) doublets for ⁶⁶Ni and ²⁰⁶Pb respectively. These occupations are inputs, not predicted closures. Independently minimize all eleven endpoints for each reading.

Use exact direct/exchange traces, the full even-channel bank quartic (`eval_poly`, argument clipped to \([0,3.6]\)), odd-channel bank and \((1+\Sigma_{pp})V_C\). **Our completion:** `pair_mean` in [the calculator](../../../../nuclear/theory/machines/anchor_slater.py): half the sum of species mean wakes minus their mutual wake, using ordered like-pair denominator \(Q(Q-1)\) or unlike denominator \(ZN\). This extends NG’s *cluster* spectator subtraction without depending on an occupied-orbital rotation. Use \(\kappa=1/2\) on the occupied LS-field sum to count self-generated pair fields once. Neither choice follows uniquely from #105; neither uses light-core residuals. Retain [replay](../../../../nuclear/theory/results/anchor-slater.md) kinetic, CM, LS-fold and charge prescriptions. No heavy-fitted constants. M05’s old cluster-scale collapse was fixed at `03af72a`; its heavy shape lists are still missing.

Re-minimize five one-change variants: global \(\bar\Sigma\) (also in Coulomb); \(\kappa=0,1\); scalar C3-like secant; scalar IE4-like curvature. For clipped argument \(x\), the secant joins \(P(0),P(t)\), with M05 `sig_pp_4` for like species and `sig_pn_4` for pn. Curvature retains like secants and uses the pn quadratic through those points with slope \(P'(0)\). These are not M05 cluster contractions. Score identically; never promote a variant instead.

**Numerical release gate.** Repair pn spatial exchange by swapping ket widths as well as indices. For \(b_p=1.5,b_n=2\) fm and \(e^{-0.25r_{12}^2}\) (fm units), require dense and axis direct/exchange within \(10^{-8}\): \(0s,0s\) (0.2437834332, 0.2321287644); proton \(0p_x\), neutron \(0s\) (0.1902699966, 0.0876761759). Require corrected axis/dense agreement below 1 keV on exposed O/Ca/Ni; report legacy shifts as fidelity checks. On an asymmetric dummy, constant unit compliance must yield species means \(A-1\) and spectator arguments \(A-2\) within \(10^{-10}\).

Keep `rE` for charge. For centered determinants set \(D_q=\langle|\sum_{i\in q}\mathbf r_i|^2\rangle\), including like-species exchange. Use
\[
r_{q,\mathrm{int}}^2=r_{q,\mathrm{lab}}^2-2D_q/(AN_q)+(D_p+D_n)/A^2.
\]
Difference the square roots. Require zero skin for one proton and one neutron at unequal widths. At unit widths, two \(0s\) protons and eight \(0s,0p\) neutrons must give \(D_p,D_n=3,12\) and intrinsic mean squares 1.35, 2.10 fm² (absolute tolerances \(10^{-8}\) in stated units).

On cake/tosh, one thread/worker, bounded replay L-BFGS-B on \([0.9,3.5]^2\) fm, starts (1.5,1.5), (2.5,2.5). Refine the lower coarse solution from \((n_q,n_x,n_{\rm LS},R_{\rm LS}/{\rm fm})=(40,481,351,14)\) to (64,961,1401,28). Require successful interior minima; across starts/grids require spreads ≤0.05 MeV in \(E\), ≤0.001 fm in radii/skins, ≤0.10 MeV in binding differences and **≤0.01 fm² in the Ca shift**. Propagate endpoint ranges through scores: if they straddle a cut, publish the refined estimate but mark that decision unresolved. Benchmark the repaired \(i_{13/2}\) dummy on both grids first; the old 0.516 s/84.6 MiB receipt is not certification. Stop at 8 GiB/evaluation or 12 core-hours total; noncompletion earns no promotion.

**Controls and scoring.** Residual = prediction minus observation; use unweighted same-row RMS. Convert nuclear to AME binding by adding \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) per [models README §2](../../../../nuclear/cards/data/models/README.md). Use Geant4 v11.2.0 `block_bond.ld_terms/LD_G4`, the same five terms refitted to AME binding by unweighted least squares on measured dev/non-lockbox \(N,Z\ge8\) excluding all eleven endpoints, and `massexplorer-unedf0.csv` (BMEX `e13ecb2`). Difference each control’s own outputs. Flag [UNEDF0 calibration overlap](https://arxiv.org/html/1005.5145v1) on ⁴⁰,⁴⁸Ca and ²⁰⁶,²⁰⁸Pb: practical benchmark, not equally out-of-sample.

| Panel | Pass rule |
|---|---|
| Absolute binding | Seven-row RMS ≤5 MeV and ≤ each LD RMS. |
| Absolute charge radius | Six-row RMS ≤0.04 fm and maximum absolute error ≤0.08 fm. |
| \(S_{2n}\), ⁶⁸Ni and ²⁰⁸Pb | Both positive, each error ≤2 MeV in magnitude; panel RMS ≤ **each** LD and UNEDF0. AME2020 `rct1.mas20` uncertainties: 3.2920 and 0.1085 keV. |
| Mean neutron gains, (⁴⁸Ca−⁴⁰Ca)/8 and (¹³²Sn−¹⁰⁰Sn)/32 in binding | Each absolute error ≤1 MeV/neutron; panel RMS ≤ **each** LD and UNEDF0. Without covariance, bound σ by summed endpoint mass-excess uncertainties divided by neutron count plus neutron mass-excess σ. |
| \(r_{\rm ch}^2(48)-r_{\rm ch}^2(40)\) | Absolute error ≤0.05 fm² against [0.001(3)[10] fm²](https://arxiv.org/html/1602.07906v1). Zero passes; the omitted electromagnetic LS current is not retrofitted. |
| Intrinsic skins | Both within two σ: [CREX](https://arxiv.org/abs/2205.11593v2) \(0.121\pm0.026_{\rm exp}\pm0.024_{\rm model}\) fm (quadrature); [combined PREX](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. Report UNEDF0 and the passing constant 0.17 fm control. |

**Stability and decision.** Require \(B_{\rm nuc}>0\) and strictly positive parent-minus-daughter **nuclear** binding for every lighter roster endpoint with the same \(Z\) **or** the same \(N\), including the \(N=50,82\) isotones. A resolved violation is a physical miss: retain the constrained radius and residual, deny bound-state credit. Passing excludes only those breakup channels; it predicts no decay rate.

Both neutron panels passing with stable participating endpoints earns **neutron-addition replication**, even if absolute binding fails. Adding the Ca-shift and skin passes earns **multi-observable replication**. Only that result plus whole-roster stability, both absolute passes, and mass and radius RMS each ≤ UNEDF0 earns a preregistered chart follow-up. Otherwise stop at the narrower result. None determines bulk \(J\): that requires Coulomb-free matter curvature at saturation.

**Custody.** Commit design first; then scaling receipts and hashes of solver, inputs, occupations, comparator fits and scorer; then timestamp all predictions before truth joins. Publish per nucleus/reading the widths, energy components, stresses/clipping, bindings, radii, thresholds, numerical ranges, setup/marginal time and peak RSS. Append uncertainties, signed residuals, controls and split/pooled scores separately. Score holdout once at lap end; assign contrasts the stricter endpoint split. Defer lockbox to the next logged opening permitted by the three-lap rule: the [live ledger](../../../../nuclear/gap-loop/README.md#lockbox-openings) already lists `95e3f69` after `2ed5025`. Pending is not pass. No protected residual selects a repair; later clarification requires a new version and fresh test.

VERDICT: REVISED
