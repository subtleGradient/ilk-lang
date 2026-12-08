# GAN result: Which heavy closed-shell forecast should the anchor-Slater calculator freeze, and how is it scored?

Sides: A = openai/gpt-6.2-astra, B = openai/gpt-6.2-astra (effort xhigh). Rounds: 3; plans did not converge; final audit by astra-B: no blocking objections.

**Freeze all eight anchors with the species-pair spectator mean, full quartic and half the occupied spin–orbit field sum. No chart expansion for this primary; the neutron-addition and size verdicts remain open.** Freeze the design now and the implementation hash after scaling, both before any reserved evaluation. No reserved Slater energy was computed for this decision.

### Why the expansion decision is already settled

The [exposed ⁴⁰Ca receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/fidelity-tosh.json), row `40Ca/equal_b`, gives \(E=-412.983015\) MeV on both paths at \(b_p=b_n=1.7569406263\) fm. Correcting **unequal**-width exchange cannot change this equal-width trial; ⁴⁰Ca is spin-saturated. The two-width minimum can only lie lower. Against the exposed binding of about 342.05 MeV, including the +0.01832 MeV electronic correction, its binding residual is therefore \(e_{40}\gtrsim+70.95\) MeV, where \(e=B_{\rm pred}^{\rm AME}-B_{\rm meas}^{\rm AME}\).

Passing the Ca gain cut requires \(|e_{48}-e_{40}|\le8\) MeV, hence \(e_{48}\gtrsim+62.95\) MeV. Passing the seven-anchor absolute-binding cut requires \(|e_{48}|\le5\sqrt7=13.23\) MeV. If the gain passes, even six perfect other masses leave RMS \(\gtrsim23.79\) MeV, before numerical tolerances. This proves the cuts cannot **both** pass, not which one fails. Keep both cuts: whether the offset cancels is worth measuring.

### Roster and references

Forecast nuclear binding \(B=-E\), rms charge radius \(r_{\rm ch}\) and intrinsic point skin \(s=r_n-r_p\) for every anchor. These are calculator-unseen, not experiment-blind.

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

Use measured ground-state rows in `nuclear/cards/data/measured/ame-nubase-radii.csv` (AME2020; Angeli–Marinova 2013), except the ⁶⁸Ni radius from `post2020/properties_long.csv` ([Malbrunot-Ettenauer et al., Table 1, 2021 v1](https://arxiv.org/html/2112.03382v1)). Dashes are forecasts without absolute scores.

Re-minimize four auxiliaries for each reading: ⁴⁰Ca (exposed holdout), ⁶⁶Ni (lockbox), ²⁰⁶Pb (dev), ⁵⁶Ni (exposed lockbox, **ordering only; no measured join**). I checked all twelve split memberships and the 726-ID lockbox digest `60332998bfeaf87b`.

### Frozen calculator

Fill complete multiplets separately for each species. Counts 20/40 fill HO shells through 2/3; counts 28/50/82/126 fill through 2/3/4/5 plus the next stretched \(f_{7/2}/g_{9/2}/h_{11/2}/i_{13/2}\). For 64 add \(0g_{7/2},1d_{5/2}\) to 50. Remove the neutron \(1p_{1/2}\) and \(2p_{1/2}\) doublets from the respective parents for ⁶⁶Ni and ²⁰⁶Pb. Closures are inputs.

[#105, 7 December 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) specifies the full even-channel `STEP12_BANK_B85` polynomial. Set \(x_{qq'}=(\bar\Sigma_q+\bar\Sigma_{q'})/2-u_{qq'}\): subtract the mutual wake, using the ordered like-species direct-minus-exchange compliance trace divided by \(Q(Q-1)\), or unlike direct trace divided by \(ZN\). This extends spectator subtraction invariantly under occupied-space rotations. Clip only polynomial arguments to \([0,3.6]\); multiply full pp Coulomb by raw \(1+x_{pp}\). Take \(\kappa=1/2\) because the occupied nucleons both generate and experience the LS field. The pair mean and half-factor are our completions, not fits or author determinations.

Keep [replay choices 3 and 5–9](../../../../nuclear/theory/results/anchor-slater.md), including kinetic compliance, CM treatment, odd channels, LS fold, literal charge operator and two pure-HO widths (\(K=0\)). [M05 `03af72a`](../../../../nuclear/theory/results/m05-final-audit.md) fixed the earlier cluster collapse, not the missing heavy shape lists.

Re-minimize five one-change variants: particle-weighted global \(\bar\Sigma\) at polynomial **and** Coulomb sites; \(\kappa=0\); \(\kappa=1\); scalar secant; scalar curvature. For clipped \(x\), the secant joins \(P(0),P(t)\), using M05 `sig_pp_4` for like pairs and `sig_pn_4` for pn. Curvature retains like secants; its pn quadratic matches those endpoints and \(P'(0)\). Neither scalar truncation is an exact M05 cluster contraction. Score all six readings identically; never promote a variant after scoring.

### Release gates

1. **Exchange.** Swap ket widths as well as indices for pn spatial exchange. At widths 1.5/2.0 fm with \(V=e^{-r_{12}^2/(4\,{\rm fm}^2)}\), require direct/exchange \((D,X)=(0.2437834332,0.2321287644)\) for \(0s,0s\), and \((0.1902699966,0.0876761759)\) for proton \(0p_x\), neutron \(0s\). On dense and axis paths require traces \((T_{00},T_{10},T_{01},T_{11})=(D,X,D,X)\) for parallel spins, \((D,X,0,0)\) for opposite spins; tolerance \(10^{-8}\). Require dense/axis agreement within 1 keV on exposed O/Ca/Ni separately before and after repair; publish shifts.
2. **Species weights.** Unit compliance at \((Z,N)=(2,8)\) and its swap must give species means \(A-1\), spectator arguments \(A-2\). At \((2,8)\), constants \((c_{pp},c_{nn},c_{pn})=(0.1,0.2,0.3)\) must give means \((2.5,2.0)\), arguments \((2.4,1.8,1.95)\), global argument 2.1 and global Coulomb multiplier 3.1; tolerance \(10^{-10}\).
3. **Skins.** For centered determinants use \(D_q=\langle|\sum_{i\in q}\mathbf r_i|^2\rangle\) including exchange, and \(r_{q,\rm int}^2=r_{q,\rm lab}^2-2D_q/(AQ)+(D_p+D_n)/A^2\). Require proton/neutron mean squares \((1.6875,3.9375)\) fm² for ⁴He at widths \((1,2)\) fm and \((1.35,2.10)\) fm² for proton \(0s\), neutron \(0s,0p\) filled at unit widths; tolerance \(10^{-8}\) fm².
4. **Minimization and cost.** Complete the [scaling task](../../../../.tasks/task-nuclear-calc-anchor-slater-scale.md); benchmark a repaired nonphysical \(i_{13/2}\) occupation on both grids. Repaired runtime is unverified. Use cake/tosh, one thread/evaluation, ≤8 GiB/evaluation and ≤48 forecast core-hours. Run replay L-BFGS-B on \([0.9,3.5]^2\) fm from \((1.4,1.4),(2.4,2.4)\) on both grids: \((n_q,n_x,n_{LS},R_{LS}/{\rm fm})=(40,481,351,14),(64,961,1401,28)\); 288 minimizations. **Before any reserved evaluation**, reproduce the exposed ⁴⁰Ca equal-width point on both corrected grids within 0.05 MeV and require each grid’s primary minimum \(E_{\min}\le E_{\rm trial}+0.05\) MeV. Failure blocks release. Require successful interior minima and spreads ≤0.05 MeV in energy, 0.001 fm in radii/skins, 0.10 MeV in binding differences and 0.01 fm² in the Ca shift. Report the lower fine-grid minimum. Propagate endpoint ranges through cuts; a straddled cut is unresolved. This is convergence within \(K=0\), not radial-model accuracy.

### Scoring and custody

Use signed prediction-minus-measurement residuals and unweighted RMS on identical rows. Convert nuclear binding to AME binding by adding \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) per the [table convention](../../../../nuclear/cards/data/models/README.md#2-conventions-read-before-comparing). Use Geant4 v11.2.0 `block_bond.ld_terms/LD_G4` and its five-coefficient unweighted refit to measured AME binding on non-lockbox dev \(Z,N\ge8\), excluding all twelve IDs. Publish fit IDs and coefficients. Use `massexplorer-unedf0.csv` (BMEX `e13ecb2`) on all applicable rows, flagging [Ca/Pb calibration overlap](https://arxiv.org/html/1005.5145v1). Difference each control’s own predictions.

| Panel | Pass rule |
|---|---|
| Necessary mass ordering | Every \(B_{\rm nuc}>0\) and greater than every lighter same-\(Z\) or same-\(N\) roster binding for that reading, including Ni comparisons with corrected ⁵⁶Ni. A violation denies bound-state credit there; retain residuals. These are separate bindings, not continuum thresholds. |
| Absolute binding | Seven-anchor RMS ≤5 MeV and ≤ each LD RMS. |
| Local neutron addition | \(S_{2n}=B(A,Z)-B(A-2,Z)\) at ⁶⁸Ni and ²⁰⁸Pb: each positive, each absolute error ≤2 MeV. AME2020 `rct1.mas20.txt` σ: 3.292 and 0.1085 keV. |
| Mean neutron gain | Ca \((B_{48}-B_{40})/8\) and Sn \((B_{132}-B_{100})/32\): each absolute error ≤1 MeV/neutron. Use AME covariance if available; otherwise bound σ by summed endpoint mass-excess errors divided by neutron count, plus neutron mass-excess σ. **Each neutron panel separately** must also have RMS ≤ both LDs and UNEDF0. |
| Absolute charge radius | Six-anchor RMS ≤0.04 fm and maximum absolute error ≤0.08 fm. |
| Ca shift | \(r_{\rm ch}^2(48)-r_{\rm ch}^2(40)\): absolute error ≤0.05 fm² against [0.001(3)[10] fm²](https://arxiv.org/html/1602.07906v1). Zero passes; this alone earns no mechanism credit. |
| Skin compatibility | Both within one combined σ: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm\sqrt{0.026^2+0.024^2}\) fm; [combined PREX v2](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. Print both pulls and the Pb-minus-Ca contrast versus \(+0.162\) fm. |

**Useful despite wrong absolute binding:** both neutron panels pass on endpoints satisfying mass ordering. Award size credit separately by panel. Promotion would require every primary panel, all twelve orderings, and absolute mass and radius RMS each ≤ UNEDF0. The Ca bound rules this out; do not drop Ca, loosen a cut or substitute a variant. Finite-nucleus gains and skins do not establish bulk \(J=32\)–38 MeV; that requires Coulomb-free matter’s asymmetry curvature at saturation.

Commit design first, then solver, engine/bank, occupations, inputs, controls and scorer hashes; timestamp predictions before truth joins. Per endpoint and reading publish widths, occupations, energy components, stresses/clipping, bindings and \(B/A\), lab/intrinsic/charge radii, skins, contrasts, ordering margins, numerical ranges, setup and marginal costs, and peak RSS. Append uncertainties, residuals, controls and split scores separately. Contrasts inherit the stricter measurement split. Score holdout once at lap end and lockbox only at its next permitted [logged opening](../../../../nuclear/gap-loop/README.md#lockbox-openings). Pending access or exhausted budget means incomplete, not a pass or a physics failure. No protected residual may motivate a repair.

### Open disagreements

None on the audit’s bound or required release check. Earlier alternatives were two-sigma skin compatibility rather than one, SLy4 rather than UNEDF0 as the deciding comparator, and a cheaper one-start refinement. Retain one sigma to exclude constant or reversed skins, report SLy4 alongside the frozen UNEDF0 control, and keep two starts on both grids rather than assume the cheaper search suffices. Later author clarification requires a new version and fresh test.

VERDICT: SYNTHESIS
