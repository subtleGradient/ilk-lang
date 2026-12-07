<!-- openai/gpt-6.2-astra#xhigh · revise · ses_dae67ca0effeV2RY51btcmfiFV · 145 s -->

### Objection ledger

1. **Skin trend — conceded.** The proposed test case gives Ca and Pb pulls of \(+1.95\) and \(-1.94\): both pass despite reversed ordering. Keep the cuts, print the signed Pb-minus-Ca contrast, and call a pass **compatibility**, not replication of a skin trend.
2. **Mixed-width exchange — fixed.** Test all four traces against analytic values for parallel and opposite spins. Agreement between dense and axis implementations alone cannot catch a shared error.
3. **Radial accuracy — conceded.** The [exposed cake receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/radial-pass1-cake.json) confirms that \(K=0\to1\) changed ⁴⁰Ca by −6.55 MeV and −0.0296 fm, and ⁵⁶Ni by −9.84 MeV. These are legacy-path sensitivities, not corrections. All convergence claims below are **within \(K=0\)**.
4. **Cost — conceded.** The 198 minimizations have not been timed on the repaired path. A budget stop means incomplete, not physically falsified.

### Revised preregistration

**Freeze all eight #105 anchors.** Forecast nuclear binding \(B_{\rm nuc}=-E\), rms charge radius \(r_{\rm ch}\), and intrinsic point-neutron skin \(s=r_n-r_p\). No reserved Slater energy was computed for this design. These tests are model-unseen, not blind to public measurements.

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

Auxiliary endpoints: ⁴⁰Ca (exposed holdout), ⁶⁶Ni (lockbox), ²⁰⁶Pb (dev). I verified the split functions and lockbox digest: 726 cards, `60332998bfeaf87b`. Use measured ground-state rows in `cards/data/measured/ame-nubase-radii.csv` (AME2020; Angeli–Marinova 2013), plus exactly the ⁶⁸Ni `charge_radius` row in `post2020/properties_long.csv`, source [`post2020:arXiv:2112.03382`](https://arxiv.org/abs/2112.03382v1). Assert seven absolute masses and six absolute radii. No replacements.

**Frozen operator.** Follow [#105, 7 December 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707): spherical pure HO, independent energy-minimizing \(b_p,b_n\), exact direct/exchange traces, full even-channel `STEP12_BANK_B85` quartic with argument clipped to \([0,3.6]\), original odd channels, and \((1+\Sigma_{pp})V_C\). Use `pair_mean` in [anchor_slater.py](../../../../nuclear/theory/machines/anchor_slater.py): half the sum of species mean wakes minus the mutual wake, normalized over \(Q(Q-1)\) ordered like pairs or \(ZN\) unlike pairs. This extends spectator subtraction without depending on rotations of occupied orbitals. Use \(\kappa=1/2\) on the occupied LS-field sum to count a self-generated pair interaction once. The quartic is explicit in #105; the pair average and half factor are **our completions**, not selected on light-core agreement. Keep the [replay](../../../../nuclear/theory/results/anchor-slater.md) kinetic, CM, LS fold and `rE` charge prescription; no heavy-fitted constants. The [final M05 audit](../../../../nuclear/theory/results/m05-final-audit.md) supersedes the old cluster-collapse finding at `03af72a`, not the missing heavy shape lists.

For species counts 20/40 fill HO shells through 2/3; for 28/50/82/126 fill through 2/3/4/5 plus the next stretched \(f_{7/2}/g_{9/2}/h_{11/2}/i_{13/2}\). For 64 add \(0g_{7/2},1d_{5/2}\) to 50. Remove the neutron \(1p_{1/2}\) or \(2p_{1/2}\) doublet for ⁶⁶Ni or ²⁰⁶Pb respectively. Closures are inputs, not predictions.

Re-minimize all eleven endpoints for five one-change variants: global \(\bar\Sigma\) including Coulomb; \(\kappa=0\); \(\kappa=1\); scalar C3-like secant; scalar IE4-like curvature. For clipped \(x\), the secant joins \(P(0),P(t)\), with M05 `sig_pp_4` for like species and `sig_pn_4` for pn. Curvature retains like secants and uses the pn quadratic through those points with slope \(P'(0)\). Neither is an M05 cluster contraction. Score every reading identically; only the primary determines promotion.

**Numerical release.** Repair pn spatial exchange by swapping ket widths as well as indices. For \(b_p,b_n=1.5,2.0\) fm and \(V=e^{-0.25r_{12}^2/{\rm fm}^2}\), require dense and axis \((D,X)\) within \(10^{-8}\) of \((0.2437834332,0.2321287644)\) for \(0s,0s\), and \((0.1902699966,0.0876761759)\) for proton \(0p_x\), neutron \(0s\). On the latter fixture require `_traces` \((T_{00},T_{10},T_{01},T_{11})=(D,X,D,X)\) for parallel spins and \((D,X,0,0)\) for opposite spins, componentwise on both paths. Require corrected dense/axis energies within 1 keV on exposed O/Ca/Ni; report legacy shifts as fidelity only. Constant unit compliance on an asymmetric fixture must yield species means \(A-1\), spectator arguments \(A-2\), within \(10^{-10}\).

For centered determinants let \(D_q=\langle|\sum_{i\in q}\mathbf r_i|^2\rangle\), including exchange. Use \(r_{q,\rm int}^2=r_{q,\rm lab}^2-2D_q/(AN_q)+(D_p+D_n)/A^2\); difference the square roots for skins. Require zero skin for one proton and one neutron at unequal widths. At unit widths, two \(0s\) protons and eight \(0s,0p\) neutrons must yield \(D_p,D_n=3,12\) and intrinsic mean squares \(1.35,2.10\) fm², tolerance \(10^{-8}\).

On cake/tosh, one thread per worker, use replay L-BFGS-B on \([0.9,3.5]^2\) fm from \((1.5,1.5),(2.5,2.5)\). Refine the lower coarse solution: \((n_q,n_x,n_{\rm LS},R_{\rm LS}/{\rm fm})=(40,481,351,14)\to(64,961,1401,28)\). Require successful interior minima and spreads ≤0.05 MeV in energy, ≤0.001 fm in radii/skins, ≤0.10 MeV in binding differences, **≤0.01 fm² in the Ca shift itself**. Propagate endpoint ranges through cuts; a range straddling a decision is unresolved. Benchmark the repaired \(i_{13/2}\) dummy on both grids first. The [legacy tosh receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/cost-tosh.json) is not certification. Hard limits: 8 GiB/evaluation, 12 core-hours total; noncompletion earns no promotion.

**Scoring.** Residual = prediction minus observation; RMS is unweighted on identical rows. Add \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) to nuclear binding for the [AME convention](../../../../nuclear/cards/data/models/README.md#2-conventions-read-before-comparing). Compare Geant4 v11.2.0 `block_bond.ld_terms/LD_G4`, the same five terms refitted by unweighted least squares to measured AME binding on non-lockbox dev \(N,Z\ge8\) excluding all eleven endpoints, and `massexplorer-unedf0.csv` (BMEX `e13ecb2`). Difference each control’s own predictions. Flag the [UNEDF0 fitted masses and charge-derived radii](https://arxiv.org/html/1005.5145v1) at ⁴⁰,⁴⁸Ca and ²⁰⁶,²⁰⁸Pb.

| Panel | Pass rule |
|---|---|
| Absolute binding | Seven-row RMS ≤5 MeV and ≤ each LD RMS. |
| Absolute charge radius | Six-row RMS ≤0.04 fm; maximum absolute error ≤0.08 fm. |
| \(S_{2n}=B(A,Z)-B(A-2,Z)\), ⁶⁸Ni and ²⁰⁸Pb | Both positive, each absolute error ≤2 MeV; RMS ≤ each LD and UNEDF0. AME2020 `rct1.mas20` σ: 3.2920 and 0.1085 keV. |
| Mean neutron gains, \((B_{48}-B_{40})/8\) in Ca and \((B_{132}-B_{100})/32\) in Sn | Each absolute error ≤1 MeV/neutron; RMS ≤ each LD and UNEDF0. Without covariance, bound σ by summed endpoint mass-excess errors divided by neutron count plus neutron mass-excess σ. |
| \(r_{\rm ch}^2(48)-r_{\rm ch}^2(40)\) | Absolute error ≤0.05 fm² against [0.001(3)[10] fm²](https://arxiv.org/html/1602.07906v1). Zero passes; no retrofitted electromagnetic LS current. |
| Skin compatibility | Both within two σ of [CREX v2](https://arxiv.org/abs/2205.11593v2), \(0.121\pm0.026_{\rm exp}\pm0.024_{\rm model}\) fm (quadrature), and [combined PREX v2](https://arxiv.org/abs/2102.10767v2), \(0.283\pm0.071\) fm. Print \(s_{\rm Pb}-s_{\rm Ca}\) against \(+0.162\) fm, UNEDF0, and the passing constant 0.17 fm control. No ordering credit. |

**Decision and custody.** Require \(B_{\rm nuc}>0\) and positive parent-minus-daughter **nuclear** binding for every lighter roster endpoint with the same \(Z\) or the same \(N\). A resolved violation denies bound-state credit; retain the constrained radius and residual. Passing tests only those removal channels.

Both neutron panels passing with stable participating endpoints earns **neutron-addition replication**, even if absolute binding fails. Adding the Ca-shift and skin passes earns **neutron-addition replication with compatible size observables**. Only this outcome plus whole-roster stability, both absolute passes, and mass and radius RMS each ≤ UNEDF0 earns a preregistered chart follow-up. Otherwise stop at the narrower result. None establishes \(J=32\text{–}38\) MeV; that needs Coulomb-free matter curvature at saturation.

Commit design first, then scaling receipts and solver/input/occupation/control/scorer hashes, then timestamp predictions before truth joins. Per endpoint and reading publish widths, energy components, pair stresses/clipping, bindings, radii, thresholds, numerical ranges, setup/marginal cost and peak RSS. Append uncertainties, signed residuals, controls and split/pooled scores separately. Score holdout once at lap end; contrasts inherit the stricter split. Defer lockbox to the next logged opening allowed by the [three-lap rule](../../../../nuclear/gap-loop/README.md#lockbox-openings). Pending is not pass. No protected residual selects a repair; later clarification requires a new version and fresh test.

VERDICT: REVISED
