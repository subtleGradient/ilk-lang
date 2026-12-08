<!-- openai/gpt-6.2-astra#xhigh · propose · ses_dae82472cffeGrXIwFelw1ZwlW · 241 s -->

**Freeze the eight-anchor forecast, with one two-width HO primary.** Make two decisions separately: can it predict absolute binding, and can it predict the response to adding neutrons? A success on the second does not erase a failure on the first. Nothing here requires a reserved energy or a new M05 shape.

**Roster and access.** My split manifest is below. I checked the rule in `nuclear/gap-loop/lockbox.py` against the measured-edge and post-2020 coverage metadata and reproduced the `holdout.py` hash rule. Shell execution was denied here; rerun both scripts on the listed `nuc-Z-N` IDs before signing. Lockbox takes precedence.

| Anchor | Z,N | Effective split | Purpose |
|---|---|---|---|
| ⁴⁸Ca | 20,28 | dev, reserved | isotope shift, skin, binding gain over ⁴⁰Ca |
| ⁶⁸Ni | 28,40 | lockbox | subshell closure, mass, radius, S₂ₙ |
| ⁷⁸Ni | 28,50 | holdout | neutron-rich forecast; AME2020 mass is systematics, **not** measured |
| ⁹⁰Zr | 40,50 | holdout | proton subshell vs neutron shell closure |
| ¹⁰⁰Sn | 50,50 | lockbox | heavy N=Z control |
| ¹³²Sn | 50,82 | dev, reserved | neutron-rich endpoint at the same Z |
| ¹⁴⁶Gd | 64,82 | dev, reserved | same N, different proton subshell |
| ²⁰⁸Pb | 82,126 | holdout | heavy limit, S₂ₙ and skin |

Freeze auxiliary **⁶⁶Ni** (lockbox), **²⁰⁶Pb** (dev) and exposed **⁴⁰Ca** (holdout). For S₂ₙ use only ⁶⁸Ni−⁶⁶Ni and ²⁰⁸Pb−²⁰⁶Pb: in our specified filling, removing the entire last \(p_{1/2}\) multiplet leaves a spherical determinant. Do not fill fractional holes elsewhere, insert a measured daughter, or call an eight-neutron difference S₂ₙ. Beyond the replay’s 28, freeze the filling sequence for both species (zero-based radial indices): \(1p_{3/2},0f_{5/2},1p_{1/2},0g_{9/2};\,0g_{7/2},1d_{5/2},1d_{3/2},2s_{1/2},0h_{11/2};\,0h_{9/2},1f_{7/2},0i_{13/2},2p_{3/2},1f_{5/2},2p_{1/2}\). This is our occupation assumption, not a predicted shell ordering.

**Operator.** Use `anchor_slater.py`’s `pair_mean`: half the sum of the two species’ mean compliances minus their mean mutual wake (like-pair trace divided by \(Q(Q-1)\); unlike by \(ZN\)). It is invariant under changes of occupied basis and removes the interacting pair from its own spectators, following NG’s spectator subtraction (NG L958, explicitly for clusters). Evaluate the **entire bank quartic** via `eval_poly`, as #105 says; log any clipping to [0,3.6]. Use \(\kappa=1/2\): NG describes a two-body LS torque (L1124ff); a sum of self-generated single-particle fields counts both partners. This motivates a convention, not a derivation of the exact LS functional. Keep CHOICE-3,5–9 of the replay, including CM, anti-screened Coulomb, and independent widths, radial \(K=0\). No target fits. The earlier scale collapse applies to `01ada1f`; `03af72a` fixed it, not the need to supply new tournament shapes.

Re-minimize five **one-change** variants: global \(\bar\Sigma\); LS off; LS full; scalar secant; scalar curvature. For the last two, in each even channel write \(P=\mathrm{poly[ch]},\,x=\mathrm{clip}(\Sigma),\,t=\) M05’s α reference `sig_pp_4` (like) or `sig_pn_4` (unlike). Use \(P(0)+[P(t)-P(0)]x/t\); for the curvature variant retain that like-pair rule and use \(P(0)+P'(0)x+[P(t)-P(0)-tP'(0)](x/t)^2\) for pn. These are specified **Slater analogues**, not the exact M05 C3/IE4 many-body contractions. Publish all scores; no envelope-as-success. An author clarification after freeze gets a new version.

**Cheapest first test:** before scaling, test unequal-width pn spatial exchange. `gauss_1d` forms same-width bra–ket products on each coordinate, while `_traces` permutes indices for exchange. With one normalized 0s orbital per species, unit kernel and widths 1 and 2 fm, the direct spatial trace is 1 and the exchanged trace is \(|\langle p|n\rangle|^2=(4/5)^3=0.512\), **not 1**. Require \(10^{-8}\) agreement in this unit test and test a finite Gaussian by independent integration. Equal-width Brink checks and axis-vs-dense agreement cannot catch a shared wrong-width exchange. If it fails, stop before forecasting; preserve the replay, correct the matrix element and document the change on exposed controls only.

**Scoring contract.** Residual = prediction minus observation, unweighted across eligible nuclei. Report both raw residual and experimental \(1\sigma\); do not inflate error bars by variant spread.

| Endpoint | Frozen reference and pass threshold |
|---|---|
| Total binding | Wang et al., AME2020, non-`#` ground-state masses and quoted mass uncertainty. Compare in atomic-binding convention: add \(B_{\rm el}(Z)-Z\,13.6057\) eV to nuclear \(B=-E\), per `cards/data/models/README.md` §2. Pass: total-B RMS ≤5 MeV and ≤both liquid-drop RMS values. Report B/A separately. |
| Neutron addition | Both S₂ₙ residuals ≤2 MeV in absolute value, using AME2020 `rct1` uncertainties. Also require each mean binding gain per neutron, (⁴⁸Ca−⁴⁰Ca)/8 and (¹³²Sn−¹⁰⁰Sn)/32, within 1 MeV/neutron. Both endpoints calculated independently. |
| Charge distribution | Use replay `rE`; compare to published Angeli–Marinova (2013) rms radii and quoted uncertainties; for ⁶⁸Ni use the pinned post-2020 radius from arXiv:2112.03382 with its source uncertainty. RMS ≤0.05 fm. Separately require \(|\delta_{\rm calc}-\delta_{\rm obs}|\le0.05\ {\rm fm}^2\) for \(\delta=r_{\rm ch}^2(48)-r_{\rm ch}^2(40)\); report zero-shift control. For differences use published covariance where available, otherwise sum absolute propagated \(1\sigma\) contributions as a conservative bound. |
| Point neutron skin | Subtract the common replay CM correction from each species’ mean-square point radius before taking roots. Require **both** skins within one quoted combined uncertainty: [CREX v2](https://arxiv.org/abs/2205.11593), 0.121 ±0.026(exp) ±0.024(model) fm in quadrature; [combined PREX, v2](https://arxiv.org/abs/2102.10767), 0.283 ±0.071 fm. Other skins are predictions only. |

Missing measurements remain dated, unscored forecasts; never substitute theory or AME `#`. These are publicly evaluated tests, not experiment-blind discoveries (the Ni radius appeared during source identification). Neither a skin nor an isotopic binding slope measures bulk \(J\); these test finite-nucleus consequences, not the numerical claim \(J=32\)–38 MeV.

**Controls and verdict rule.** Use `block_bond.py:ld_terms` with fixed `LD_G4` and with its five coefficients independently fit by unweighted least squares to measured AME atomic bindings, \(Z,N\ge8\), dev/non-lockbox only, excluding every named endpoint. Publish fit IDs and coefficients. Use `massexplorer-sly4.csv` (BMEX `e13ecb2`) for masses, differences, charge radii and skins; flag possible calibration overlap. Compare identical rows. **Useful despite bad masses** requires passing neutron addition, charge and skin gates and matching or beating SLy4 RMS on the two S₂ₙ rows. That earns a differential-only replication. Chart-wide follow-up additionally requires the binding gate and binding RMS no worse than SLy4; otherwise stop expansion.

**Execution fence.** Require scaling receipts (axis/dense <1 keV, radial-flexibility diagnostic, dummy i13/2 cost), ≤8 GiB/evaluation on cake/tosh. Freeze hashes of engine, bank, calculator, variants, occupations, optimizer, scorer and data before running. Require interior minima from starts (1.4,1.4) and (2.4,2.4) within 0.05 MeV, refined quadrature changes <0.05 MeV and <0.001 fm. Budget 48 core-hours; exhaustion, nonconvergence or missing required predictions means incomplete, no promotion. Commit predictions before joining truth. Report per nucleus/variant widths, energy components, Σs, point/charge radii, convergence, setup/evaluation cost, RSS, split, residuals and controls. Score holdout once at lap end; defer lockbox-dependent scores until the next permitted opening, log it, and never use it for repairs.

VERDICT: PROPOSAL
