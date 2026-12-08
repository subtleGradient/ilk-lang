<!-- openai/gpt-6.2-astra#xhigh · propose · ses_db0981632ffeEeiMd3HGLByTJK · 291 s -->

**Build three narrow tests: an octupole-strength calculator, a light-mirror displacement calculator, and a deuteron charge-form-factor calculator.** The first is the cheapest test of the geometry; the second has the best chance of being useful beyond a textbook calculation. None yet warrants a chart-wide release.

Below, NG, CS and M01–M04 denote the files in the [source manifest](nuclear/theory/README.md#pin-and-sources) at `d2bda8d`. Use the runnable Part II bank where specified: its two nuclear couplings were fitted to \(E_d,a_{np}\) (NG 807). Neither observable earns prediction credit. Freeze the card roster, solver, baselines and scoring script before joining measurements. The tolerances below are proposed engineering gates, not experimental uncertainties.

### 1. `polyhedron-e3`: \(B(E3;3^-_1\to0^+_1)\) in ¹²C and ¹⁶O

Test the **charge arrangement**, not the rigid moment of inertia that already failed. A regular tetrahedron has no quadrupole but does have an octupole. This gives ¹⁶O a measurable prediction where the old first-\(2^+\) rotor test selected the wrong kind of state.

NG 925–931 gives spherical \(0^+\) charge blocks, 1210–1226 the carbon ring and its **bare** downward \(B(E2)=9.29\ e^2\mathrm{fm}^4\), 1351 the four-α oxygen core, and 1140–1148 the transmission amplitude \(T_\ell\). **Ours:** equilateral triangle and regular tetrahedron with one common side \(d\); the lowest \(3^-\) exhausts the rigid ground-band octupole strength; transfer carbon’s \(\bar\Sigma=0.240\) unchanged. Fix the **one length** from the one upstream carbon E2 value, \(d=(4\pi\,9.29)^{1/4}=3.287\) fm. This is calibration, not a new prediction of carbon's size or E2.

The addition theorem for \(n\) equal charges at circumradius \(R\) gives the downward strength
\[
 B_\downarrow=T_3^2\,\frac{(Ze)^2R^6}{4\pi n^2}
 \sum_{ij}P_3(\hat R_i\!\cdot\!\hat R_j).
\]
With \(R=d/\sqrt3,\sqrt6\,d/4\), respectively, my predictions are **68.8 and 154.7 \(e^2\mathrm{fm}^6\)**. The identical unscreened calculation gives **83.6 and 188.2**. This comparison isolates what the continuum factor buys; [Bijker & Iachello, 2014, v2](https://arxiv.org/abs/1403.6773v2) already give analytic tetrahedral transition strengths.

**Cheapest first step:** freeze those four numbers and retrieve the two evaluated strengths, recording direction, units and source. The repo’s ENSDF `gammas.csv` has no `b_e3_wu` column; use the underlying evaluations, not missing-as-zero. Divide upward strengths by seven. Stop if either prediction misses by more than a factor of two; require lower mean absolute log error than unscreened to retain the *screening* claim. No reassignment to another \(3^-\). Half a day for provenance; milliseconds for either model. Two successes would validate a restricted geometry relation, not establish superiority to conventional cluster physics.

### 2. `mirror-ground-displacement`: a difference of two solved energies, not of two block-bond estimates

Predict \(D=B_{\rm neutron\ rich}-B_{\rm proton\ rich}\) for **¹³C/¹³N, ¹⁴C/¹⁴O, ¹¹B/¹¹C**, conditional on their analogue ground-state \(J^\pi\). Use ³H/³He and ⁷Li/⁷Be for implementation checks only: the author explicitly inspected both (NG 862, 1199). The attraction error can cancel in \(D\); an erroneous proton density need not.

Solve \(H^{J\pi}c=EN^{J\pi}c\) separately for each mirror on **identical spatial packets with proton/neutron labels interchanged** (NG 1102, 1132; M04 872–964). Use the pinned charge-dependent interaction, including finite-charge Coulomb and its pair/spectator correction (NG 796–807, 822–824); audit which symmetry-breaking terms the chosen kernel actually implements. Do not call a bare point-charge difference the full calculation.

**Our additions:** a common wrapper for the projected kernel and the reflected packet lists. For \(A=13\) take only the geometry from `temp.py` 2228–2245, not its claimed output; for \(A=14\) use M04 1299–1321. For \(A=11\) place the M04 \(A=7\) breathing trimer at the valence sites of the two-α template (1229–1238), including every prescribed site for both mirrors. No new fitted coefficient, independent mirror optimization of the basis, or experimental core energy. Score against non-`#` AME2020 **nuclear binding differences**, removing the small atomic electron-binding contribution consistently.

**First gate:** ¹³C/¹³N. Require \(D\) stable within 0.10 MeV on doubling angular quadrature and augmenting both bases with valence distances scaled by 0.9 and 1.1; stop if unconverged or wrong by \(>0.5\) MeV. On all three require RMS \(<0.35\) MeV **and** below the fixed uniform-sphere comparator \(3e^2\Delta[Z(Z-1)]/(5\times1.2 A^{1/3}\,\mathrm{fm})\), taking the proton-rich term first. Also publish the same-basis bare-Coulomb ablation. The sphere takes microseconds; a win against it would be accuracy, not speed. Budget 2–4 engineering days, at most two hours per pair on cake/tosh; the existing full M04 replay took 1,975 s. No speed claim against a shell-model calculation without a matched timing.

### 3. `deuteron-GC`: the finite-momentum elastic charge monopole on `nuc-1-1`

M03 272–312 actually returns internally normalized \(S,D\) radial components of the coupled bound state before the optional wavefunction dressing. NG 580–585 and M01 555–589 give forward nucleon \(G_E^{p,n}\). **Our bridge** is the nonrelativistic one-body charge operator, equal-mass center coordinates and no exchange charge:
\[
 G_C(q)=(G_E^p+G_E^n)\int (u^2+w^2)j_0(qr/2)\,dr .
\]
Use the forward dressed Sachs evaluator, **not** M01’s inverse proton-radius closure; no deuteron form-factor fit. Check \(G_C(0)=1\) within \(10^{-5}\) and grid/box changes below 0.002 in \(G_C\).

Score all [Abbott et al., Table 1, revised 25 Feb 2000](https://arxiv.org/html/nucl-ex/0002003v2) extractions with \(0<q\le2.5\ \mathrm{fm}^{-1}\), not samples from their smooth fitted curve. First gate: the two lowest-\(q\) points each within 10%; full gate: median relative error ≤10% and lower than a Gaussian with the same predicted rms radius. Report experimental residuals in sigma separately. The published empirical parametrization is essentially free to evaluate; a conventional two-body wavefunction costs a comparable radial solve. This tests transfer from a fitted binding energy to a charge distribution, not computational advantage. One day; minutes of CPU.

### Retirements and the chart-wide decision

- **Hydrogenic-1s:** retain as a Dirac pipeline control. **Do not prioritize He-like:** I counted 108 theoretical and **one measured** He-sequence IE in the cached ASD v5.12 CSV; that one is neutral He, already discussed at CS 4064. Those rows cannot supply an experimental element holdout.
- **Alpha-bond:** retain the published light binding benchmark; abandon its common 4.20-fm separation as a radius predictor. **Cluster-rotor:** retire chart-wide energies and E2; test only the compact, independently sized octupoles above.
- **Alpha-gas:** retire pairwise extrapolation. Finish the already-running three-body test; the fitted ¹²C ground state earns no credit. Require positive threshold-relative energies for the ²⁰Ne and ²⁴Mg candidates and improved errors for both without changing candidate or state-selection rule. Assignments remain tentative.
- **Odd-block-moment:** abandon the \(Z/A\) hub. The recorded result is *never closer than free Schmidt* on 271 lower-branch cases, not necessarily wrong sign on all 271.
- **Block-bond v1 and v2:** abandon both as mass predictors. Exclusion alone cannot cure v2: even lattice-only RMS was 270.6 MeV.

**One answer that would change the order:** issue **#106**: provide an executable, non-double-counted block energy functional versus spectator stress, including how to obtain the immersion response and enforce the seam. The strongest objection is underdetermination: the same few light seams permit incompatible bulk symmetry energies; optimizing v2 rewards neutron excess rather than penalizing it. The missing ladder does not fix this merely by naming anchor energies. Refutation would be a frozen, mass-independent construction with stable bulk density, positive symmetry curvature, no collapsed pairs, and better mass RMS and separation-energy signs than a comparably calibrated liquid drop on unseen isotope chains and subsequently measured masses. The already inspected post-2020 scores are regression checks, not a fresh blind test.

VERDICT: PROPOSAL
