<!-- openai/gpt-6.2-astra#xhigh · revise · ses_dae789503ffeZERpj3oWZ1jK97 · 147 s -->

**Objection ledger**

- **Unequal-width exchange — conceded.** In `anchor_slater.py:243–263,443–459`, permuting zero oscillator indices leaves the direct integral unchanged; it does not exchange proton and neutron widths. Correct the matrix element before forecasting. Preserve the legacy result as a regression control, not the target for the correction.
- **Convergence — conceded.** Agreement in energy at one width pair does not establish agreement in an isotope shift. Re-minimize on an extended grid and test the scored differences themselves. \(K=0\) is a model restriction, not radial convergence.
- **Denominators and verdicts — fixed.** Freeze seven mass rows, six radius rows and the individual differences. Judge neutron addition independently of absolute size.
- **Charge operator and skin interpretation — conceded.** Use the directly measured Ca isotope shift, retain the literal charge operator, and score extracted skins without treating them as measurements of bulk \(J\).
- **Cost — confirmed, with a limit.** The one-thread tosh dummy \(i_{13/2}\) receipt records 0.516 s/evaluation and 84.6 MiB at `ddfe1771f98b3480`. It does not time the corrected forecast.

## Revised preregistration

**Freeze the design now; do not run the present calculator on a reserved nucleus.** The forecast is one spherical HO determinant per species, with independent energy-minimizing widths and no measured target input. The scale collapse in M05 `01ada1f` was fixed in `03af72a`; the newer tournament still has no geometry list for these heavy anchors. It is not a fallback.

**Roster and access.** Use these effective splits, with lockbox overriding holdout:

| Split | Primary anchors | Auxiliary endpoints, differences only |
|---|---|---|
| Dev, reserved for this test | ⁴⁸Ca, ¹³²Sn, ¹⁴⁶Gd | ²⁰⁶Pb |
| Holdout | ⁷⁸Ni, ⁹⁰Zr, ²⁰⁸Pb | ⁴⁰Ca (exposed replay) |
| Lockbox | ⁶⁸Ni, ¹⁰⁰Sn | ⁶⁶Ni |

Run `python3 nuclear/gap-loop/lockbox.py` and `holdout.py` with all eleven `nuc-Z-N` IDs and archive stdout before signing; shell execution was denied this turn. Assign each difference the stricter endpoint split. Thus Ni \(S_{2n}\) and the Sn gain are lockbox; Pb \(S_{2n}\), the Ca gain and Ca shift are holdout. These tests are model-unseen, not experiment-blind; log public values already seen during design.

Use the replay’s filling through 28. Thereafter fill complete multiplets in this fixed order for either species (zero-based radial indices):

- 28–50: \(1p_{3/2},0f_{5/2},1p_{1/2},0g_{9/2}\).
- 50–82: \(0g_{7/2},1d_{5/2},1d_{3/2},2s_{1/2},0h_{11/2}\).
- 82–126: \(0h_{9/2},1f_{7/2},0i_{13/2},2p_{3/2},1f_{5/2},2p_{1/2}\).

This assumes occupations; it does not predict magicity. Removing a complete \(p_{1/2}\) multiplet gives the two spherical \(S_{2n}\) daughters. No fractional holes or measured daughter energies.

**Operator.** Use `pair_mean`: half the sum of the two species’ mean compliances minus their mutual wake, from the like-pair trace divided by \(Q(Q-1)\) or unlike direct trace divided by \(ZN\). This is invariant under occupied-basis rotations and extends NG’s spectator subtraction (L958, for clusters) to nucleons. Use the **full bank quartic** in every even channel because [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) specifies `poly[ch](Σ_ab)`; retain `eval_poly` clipping to \([0,3.6]\) and report clipping. Set **\(\kappa=1/2\)** on the occupied LS-field sum: NG describes a two-body torque (L1124ff), so count each self-generated pair field once. This is our counting convention, not a derived normalization. Retain [replay](../../../../nuclear/theory/results/anchor-slater.md) choices 3 and 5–9, including kinetic compliance, CM, full anti-screened pp Coulomb and \(K=0\). No light-core residual selects these choices.

Re-minimize five one-change variants: global \(\bar\Sigma\) for every pair; \(\kappa=0\); \(\kappa=1\); scalar secant; scalar curvature. For even-channel polynomial \(P\), clipped argument \(x\), and M05 α reference \(t=\texttt{sig_pp_4}\) for like pairs or `sig_pn_4` for pn, the secant is \(P(0)+[P(t)-P(0)]x/t\). Curvature retains like-pair secants and uses \(P(0)+P'(0)x+[P(t)-P(0)-tP'(0)](x/t)^2\) for pn. These are Slater analogues, **not** exact M05 C3/IE4 contractions. Score every variant identically; none can rescue the primary. A later author clarification starts a new version.

**Release gates.** Correct pn spatial exchange using mixed-width bra–ket products at each coordinate. For normalized spatial orbitals, \(b_p=1,b_n=2\) fm and kernel \(\exp[-r_{12}^2/(4\,{\rm fm}^2)]\), require direct/exchange \(0.2962962963/0.2120123712\) for \(0s,0s\), and \(0.1646090535/0.0188455441\) for proton \(0s\), neutron Cartesian \(0p_x\) (Gaussian moments; absolute tolerance \(10^{-8}\)). Check legacy axis against legacy dense, then corrected axis against fixture-tested corrected dense on exposed cores, each within 1 keV in energy. Record old-to-new changes without demanding unequal-width legacy agreement. Recompute **both endpoints of every difference**, including ⁴⁰Ca, for each reading.

On cake/tosh use one thread per evaluation. Re-minimize from \((1.4,1.4),(2.4,2.4)\) fm with the replay’s bounded L-BFGS-B, widths in \([0.9,3.5]\) fm. Use \((n_q,n_x,n_{\rm LS},R_{\rm LS}/{\rm fm})=(40,481,351,14)\) and \((64,1201,1051,21)\); report the lower fine-grid minimum. Require optimizer success, interior minima, spreads across starts/refinement ≤0.05 MeV in energy, ≤0.001 fm in radii and skins, ≤0.10 MeV in binding differences and ≤0.01 fm² in the Ca shift. Repeat dummy cost at both resolutions. Require completed scaling receipts, ≤8 GiB/evaluation and ≤48 core-hours for the forecast. Failure means **incomplete**, not a physics miss or permission to drop rows.

**Controls and scores.** Residual = prediction minus observation; RMS is unweighted on the specified rows. Use fixed Geant4 `block_bond.py:LD_G4, ld_terms` and the same five terms refitted by unweighted least squares to AME2020 measured dev/non-lockbox ground states with \(Z,N\ge8\), excluding all eleven IDs. Publish training IDs and coefficients. Compare all applicable observables to `nuclear/cards/data/models/massexplorer-sly4.csv` (BMEX `e13ecb2`; possible calibration overlap).

| Verdict | Reference and pass rule |
|---|---|
| Absolute binding | Seven anchors excluding ⁷⁸Ni (AME2020 `#`). Use Wang et al., CPC **45**, 030003 (2021), unrounded masses and quoted uncertainties. Convert \(-E\) to atomic binding by adding \(B_{\rm el}(Z)-Z(13.6057\,{\rm eV})\) per models README §2. RMS ≤5 MeV and no worse than either LD. |
| Neutron addition | \(B(68)-B(66)\) in Ni and \(B(208)-B(206)\) in Pb: each error ≤2 MeV in magnitude; use AME2020 `rct1.mas20` uncertainties. Gains \([B(48)-B(40)]/8\) in Ca and \([B(132)-B(100)]/32\) in Sn: each error ≤1 MeV/neutron. Propagate covariance if available, otherwise report the summed endpoint uncertainties divided by neutron count as an upper bound. **Each** two-row RMS must be no worse than fixed LD, refit LD and SLy4 on those rows. |
| Absolute charge radius | Literal `rE`; six anchors excluding ⁷⁸Ni and ¹⁰⁰Sn. Angeli–Marinova (2013) tabulated rms radii and uncertainties; for ⁶⁸Ni use [Malbrunot-Ettenauer et al., v1 (2021)](https://arxiv.org/abs/2112.03382v1) and its quoted uncertainty. RMS ≤0.05 fm. |
| Ca isotope shift | \(r_E^2(48)-r_E^2(40)\): absolute error ≤0.05 fm² against [García Ruiz et al., v1, Table I (2016)](https://arxiv.org/html/1602.07906v1), \(0.001(3)[10]\) fm². Zero already passes. The omitted LS **charge current**, distinct from LS energy, has a free-space estimate of −0.101 fm² in ⁴⁸Ca ([Eq. 23, 2012](https://arxiv.org/html/1208.2249v1)); do not attribute this score solely to density. |
| Point skin | Subtract the replay’s common CM correction from each point mean-square radius before taking roots. Require both \(r_n-r_p\) within one combined uncertainty: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm\sqrt{0.026^2+0.024^2}\) fm; [combined PREX v2](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. These are extracted skins. |

**Decision and record.** Passing neutron addition alone earns a differential replication even if absolute binding or radii fail. Passing it plus radius, shift and skin earns multi-observable replication. Only that conjunction **plus** the binding pass and binding RMS ≤ SLy4 earns a preregistration for the next occupation class—not a chart-wide rollout or a measurement of bulk \(J=32\)–38 MeV.

Commit design, then corrected code/bank, scorer, split and data hashes before any reserved calculation; commit predictions before truth joins. For each nucleus and reading publish occupations, widths, energy components, \(B,B/A\), compliances, point/charge radii, skin, named differences, convergence, setup/evaluation costs and peak RSS; then sources, uncertainties, residuals and same-row controls. Missing measurements stay unscored. Open holdout once at lap end and lockbox only at its next permitted opening (at most once per three laps, logged). Until then the joint verdict is **pending**; never replace its denominator or use protected residuals for repairs.

VERDICT: REVISED
