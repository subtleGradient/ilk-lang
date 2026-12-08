<!-- openai/gpt-6.2-astra#xhigh · synthesize · ses_dae651dbaffeIsYkRQeScIIDW2 · 154 s -->

# Heavy-anchor Slater preregistration

**Freeze all eight anchors, with the species-pair spectator mean, full quartic, and half-strength occupied spin–orbit sum as primary.** The decisive secondary question is whether the calculator predicts the energy gained by adding neutrons, even if it misses total binding. Freeze the design now and the implementation hash after scaling, both before any reserved calculation. No reserved Slater energy was computed for this synthesis.

### Roster and measurements

Forecast nuclear binding \(B=-E\), rms charge radius \(r_{\rm ch}\), and intrinsic point-neutron skin \(s=r_n-r_p\) for every anchor. These are calculator-unseen nuclei, not blind experiments.

| Anchor | Effective split | AME2020 mass-excess uncertainty (keV) | Charge-radius uncertainty (fm) |
|---|---|---:|---:|
| ⁴⁸Ca | dev, reserved | 0.018 | 0.0020 |
| ⁶⁸Ni | lockbox | 2.981 | 0.003 |
| ⁷⁸Ni | holdout | extrapolated; unscored | — |
| ⁹⁰Zr | holdout | 0.118 | 0.0010 |
| ¹⁰⁰Sn | lockbox | 240.01 | — |
| ¹³²Sn | dev, reserved | 1.976 | 0.0076 |
| ¹⁴⁶Gd | dev, reserved | 4.076 | 0.0140 |
| ²⁰⁸Pb | holdout | 1.148 | 0.0013 |

Use measured ground-state rows in `nuclear/cards/data/measured/ame-nubase-radii.csv` (AME2020; Angeli–Marinova 2013), except for the ⁶⁸Ni radius: use `post2020/properties_long.csv`, [Malbrunot-Ettenauer et al., Table 1, 2021 v1](https://arxiv.org/html/2112.03382v1). Dashes mean forecast without an absolute score; never substitute another row.

Re-minimize four auxiliaries for every reading: ⁴⁰Ca (exposed holdout), ⁶⁶Ni (lockbox), ²⁰⁶Pb (dev), and **⁵⁶Ni (exposed lockbox, mass ordering only; no measurement join)**. I verified the twelve memberships with the split functions and reproduced the 726-ID lockbox digest `60332998bfeaf87b`.

### Frozen calculator

Fill complete multiplets separately for each species. Counts 20 and 40 fill oscillator shells through 2 and 3. Counts 28, 50, 82 and 126 fill shells through 2, 3, 4 and 5 respectively, plus the next stretched \(f_{7/2},g_{9/2},h_{11/2},i_{13/2}\) multiplet. At 64 add \(0g_{7/2},1d_{5/2}\) to 50. For ⁶⁶Ni and ²⁰⁶Pb remove the neutron \(1p_{1/2}\) and \(2p_{1/2}\) doublets from their parents. Closures are inputs, not predictions.

[#105, 7 December 2026](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) explicitly specifies the bounded degree-four even-channel bank. Use \(x_{qq'}=(\bar\Sigma_q+\bar\Sigma_{q'})/2-u_{qq'}\), where \(u\) is the ordered like-species direct-minus-exchange compliance trace divided by \(Q(Q-1)\), or the unlike direct trace divided by \(ZN\). This extends NG’s spectator subtraction without depending on the chosen occupied orbitals. Clip **only** polynomial arguments to \([0,3.6]\); use raw \(1+x_{pp}\) on full pp Coulomb. Count half the occupied \(V_{LS}\) field sum because the same nucleons generate and experience the field. The spectator mean and half-factor are **our completions**, not fits or author determinations.

Keep [replay choices 3 and 5–9](../../../../nuclear/theory/results/anchor-slater.md): kinetic compliance and CM terms, unchanged odd channels and LS fold, literal \(r_E\) charge operator, two independent pure-HO widths (\(K=0\)). The [later M05](../../../../nuclear/theory/results/m05-final-audit.md) fixes the `01ada1f` cluster-scale collapse, not the missing heavy shape lists.

Re-minimize five one-change variants: particle-weighted global \(\bar\Sigma\) at polynomial **and** Coulomb sites; \(\kappa=0\); \(\kappa=1\); scalar secant; scalar curvature. For clipped \(x\), the secant joins \(P(0),P(t)\), with M05 `sig_pp_4` for like pairs and `sig_pn_4` for pn. Curvature keeps like secants; its pn quadratic matches those endpoints and \(P'(0)\). These are not exact M05 C3/IE4 contractions. Score all six identically; only the primary can earn follow-up.

### Release gates

- **Exchange:** correct mixed-width pn spatial exchange on dense and axis paths, swapping ket widths as well as indices. For \(b_p,b_n=1.5,2.0\) fm and \(V=e^{-r_{12}^2/(4\,{\rm fm}^2)}\), require direct/exchange \((0.2437834332,0.2321287644)\) for \(0s,0s\), and \((D,X)=(0.1902699966,0.0876761759)\) for proton \(0p_x\), neutron \(0s\). Require traces \((T_{00},T_{10},T_{01},T_{11})=(D,X,D,X)\) for parallel spins, \((D,X,0,0)\) for opposite spins; tolerance \(10^{-8}\). Require dense/axis agreement within 1 keV on exposed O/Ca/Ni separately before and after correction; publish legacy shifts.
- **Species weighting:** unit compliance on \((Z,N)=(2,8)\) and its swap must give means \(A-1\), raw arguments \(A-2\). At \((2,8)\), constants \((c_{pp},c_{nn},c_{pn})=(0.1,0.2,0.3)\) must give means \((2.5,2.0)\), arguments \((2.4,1.8,1.95)\), global polynomial argument 2.1 and global Coulomb multiplier 3.1. Tolerance \(10^{-10}\).
- **Skins:** for centered determinants use \(D_q=\langle|\sum_{i\in q}\mathbf r_i|^2\rangle\), including exchange, and \(r_{q,\rm int}^2=r_{q,\rm lab}^2-2D_q/(AQ)+(D_p+D_n)/A^2\). Require proton/neutron mean squares \((1.6875,3.9375)\) fm² for ⁴He at widths \((1,2)\) fm, and \((1.35,2.10)\) fm² for filled proton \(0s\), neutron \(0s,0p\) at unit widths; tolerance \(10^{-8}\) fm². Do not use the charge-radius subtraction for skins.
- **Cost and convergence:** complete the [scaling task](../../../../.tasks/task-nuclear-calc-anchor-slater-scale.md); benchmark a repaired nonphysical \(i_{13/2}\) occupation on both grids first. The [legacy tosh receipt](../../../../nuclear/theory/results/anchor-slater-scale-work/cost-tosh.json) gives 0.516 s and 84.6 MiB, not a repaired-path guarantee. On cake/tosh, one thread per evaluation, cap at **8 GiB/evaluation and 48 forecast core-hours**. Run replay L-BFGS-B on \([0.9,3.5]^2\) fm from \((1.4,1.4),(2.4,2.4)\) on both grids: \((n_q,n_x,n_{LS},R_{LS}/{\rm fm})=(40,481,351,14),(64,961,1401,28)\); 288 minimizations. Require successful interior minima, spreads ≤0.05 MeV in energy, ≤0.001 fm in radii/skins, ≤0.10 MeV in binding differences and ≤0.01 fm² in the Ca shift itself. Report the lower fine-grid minimum; propagate endpoint ranges through every cut. A straddled cut is unresolved. This tests numerical convergence **within \(K=0\)**, not radial-model accuracy.

### Score and stop

Residual = prediction minus measurement; RMS is unweighted on identical rows. For AME comparison add \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) to nuclear binding per the [table convention](../../../../nuclear/cards/data/models/README.md#2-conventions-read-before-comparing). Use Geant4 v11.2.0 `block_bond.ld_terms/LD_G4` and its five-term unweighted refit to measured AME binding on non-lockbox dev \(Z,N\ge8\), excluding all twelve IDs. Publish fit IDs and coefficients. Use `massexplorer-unedf0.csv` (BMEX `e13ecb2`) on all applicable rows; flag [Ca and Pb calibration overlap](https://arxiv.org/html/1005.5145v1). Difference each control’s own predictions.

| Panel | Pass rule |
|---|---|
| Necessary mass ordering | Every \(B_{\rm nuc}>0\) and greater than every lighter same-\(Z\) **or** same-\(N\) roster binding for that reading, including ⁶⁶,⁶⁸,⁷⁸Ni against corrected ⁵⁶Ni. A violation denies bound-state credit there; retain the residual. These are separately calculated bindings, not continuum thresholds: `pair_mean` is not fragment-additive. |
| Absolute binding | Seven measured anchors: RMS ≤5 MeV and ≤ each LD RMS. |
| Local neutron addition | \(S_{2n}=B(A,Z)-B(A-2,Z)\) at ⁶⁸Ni and ²⁰⁸Pb: each positive, each absolute error ≤2 MeV. AME2020 `rct1.mas20.txt` uncertainties: 3.292 and 0.1085 keV. |
| Mean neutron gain | \((B_{48}-B_{40})/8\) in Ca and \((B_{132}-B_{100})/32\) in Sn: each absolute error ≤1 MeV/neutron. Propagate AME covariance if available; otherwise bound uncertainty by summed endpoint mass-excess errors divided by neutron count, plus neutron mass-excess uncertainty. **Each neutron panel separately** must also have RMS ≤ both LDs and UNEDF0. |
| Absolute charge radius | Six measured anchors: RMS ≤0.04 fm and maximum absolute error ≤0.08 fm. |
| Ca isotope shift | \(r_{\rm ch}^2(48)-r_{\rm ch}^2(40)\): absolute error ≤0.05 fm² against [0.001(3)[10] fm²](https://arxiv.org/html/1602.07906v1). Zero passes; this alone earns no mechanism credit. |
| Skin compatibility | Both within one quoted combined uncertainty: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm\sqrt{0.026^2+0.024^2}\) fm; [combined PREX v2](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. Print both pulls and the signed Pb-minus-Ca contrast versus \(+0.162\) fm. |

**Useful despite wrong absolute binding:** pass both neutron panels on endpoints satisfying mass ordering. Award independent size credit only for passing size panels. Advance to a new preregistration for the next occupation class only if the primary passes every panel, all twelve orderings, and both absolute RMS scores are ≤ UNEDF0’s. Otherwise stop expansion. Finite-nucleus gains and skins do not establish bulk \(J=32\)–38 MeV; that requires the asymmetry curvature of Coulomb-free matter at saturation.

Commit design first; then freeze solver, engine/bank, occupations, inputs, controls and scorer hashes; then timestamp predictions **before** joining measurements. For every endpoint and reading publish occupations, widths, energy components including Coulomb and LS, stresses/clipping, \(B,B/A\), lab/intrinsic/charge radii, skin, contrasts, ordering margins, numerical ranges, setup and marginal cost, and peak RSS. Append uncertainties, signed residuals, comparator and split scores separately. Contrasts inherit the stricter measurement split. Score holdout once at lap end and lockbox only at its next permitted [logged opening](../../../../nuclear/gap-loop/README.md#lockbox-openings). No denominator changes or protected-residual repairs. Pending access is not a pass; budget exhaustion is incomplete, not a physics failure.

### Open disagreements

- Use **one sigma** for skin credit: two sigma admits constant or reversed skins. Use the tighter radius RMS plus a maximum to prevent one large miss from disappearing in the average.
- Use **UNEDF0** for decisions because it covers all endpoints and its calibration overlap is documented. Report SLy4 alongside it, without choosing the easier comparator after scoring.
- Include threshold-only ⁵⁶Ni and retain both starts on both grids under the 48-core-hour cap rather than assuming 12 hours suffices. Neither corrected runtime nor the author’s missing pair and LS definitions is settled; later clarification needs a new version and fresh test.

VERDICT: SYNTHESIS
