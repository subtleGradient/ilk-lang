<!-- openai/gpt-6.2-astra#xhigh · revise · ses_db08d6d74ffe4FPL6YVcX5ucEr · 230 s -->

### Objection ledger

| Objection | Disposition |
|---|---|
| Mirror partners were not assigned one Hamiltonian | **Conceded.** Freeze one complete-three-body kernel, one box term and identical projection rules. Test charge symmetry before comparing masses. |
| Mirror refinement may exceed the hardware budget | **Conceded.** Five to fifteen packets increases packet pairs from 15 to 120; doubling three angular grids makes the combined refinement 64× the original work. Time a packet pair first. |
| The octupole screening test is already decided | **Conceded; close it.** Both screened strengths pass the factor-of-two gate, but removing screening improves both. |
| The sphere and Gaussian controls are too weak | **Conceded and checked.** I reproduce 0.088 MeV mirror RMS for the one-offset sphere and 7.14% median deuteron error for the analytic bound-state control. Neither is a blind discovery. |
| M03 does not return its wavefunction; the proposed fold changes its radius | **Conceded.** Expose the normalized arrays before dressing. The dressed fold implies 2.243 fm, not 2.208 fm. |

### Revised build order

**Build the deuteron calculator first; authorize only a timing and symmetry pilot for mirrors; then attempt the three-nucleon charge distributions if their point data are recoverable.** None has demonstrated a speed advantage at matched accuracy. NG and M00–M04 below are the monograph and numbered scripts in the [source manifest](nuclear/theory/README.md#pin-and-sources), pin `d2bda8d`. Use the runnable Part II bank: \(G_S,C_{\rm FB}\) were fixed on \(E_d,a_{np}\) (NG 796–807). Freeze solver, roster, controls and gates before running; report numerical failures separately from experimental misses.

**1. Deuteron elastic charge monopole \(G_C(q)\) — `nuc-1-1`.** M03:272–312 solves the coupled \(S,D\) bound state with the pocket kinetic operator. Expose `rf,u_d,w_d` at line 310; neither the returned dictionary nor the later `w_srg` is the required wavefunction. M01:555–591 gives the forward, induced-charge, dressed Sachs factors \(G_E^{p,n}\); its argument is \(Q^2\) in GeV². **Our bridge** is an equal-mass, one-body charge operator without exchange currents:
\[
G_C(q)=(G_E^p+G_E^n)\int (u_d^2+w_d^2)j_0(qr/2)\,dr .
\]
No new fit. Require \(|G_C(0)-1|<10^{-5}\), grid halving and box enlargement changing \(G_C\) by <0.002, and \(-6\,dG_C/dq^2|_0\) within 0.5% of \(2.208^2-0.8195^2+0.9090^2\) fm². The subtraction replaces M03’s proton radius with M01’s dressed radius; it is not a correction fitted to deuterium.

Score all eight extractions at \(0<q\le2.5\ \mathrm{fm}^{-1}\) in [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2), not their fitted curve. Stop if either lowest point misses by >10%. For shape credit require median relative error below **both** 7.14% and the same-radius Gaussian’s error. The 7.14% control uses \(u\propto e^{-0.23161r}-e^{-1.0360r}\): decay length from \(E_d\), second length from M03’s point radius, dipole nucleon fold of the same slope. Also fold this tail with the identical M01 factors to isolate wavefunction shape. Report residuals in experimental uncertainties. **Cost:** one development day, minutes on cake/tosh; an ordinary two-body radial solve is comparable, the analytic control effectively instantaneous.

**2. Light-mirror ground-state displacement \(D=B_{n\text{-rich}}-B_{p\text{-rich}}\).** Pilot **¹³C/¹³N**; then **¹⁴C/¹⁴O and ¹¹B/¹¹C**, conditional on analogue ground-state \(J^\pi\). NG:822–823 specifies spectator-enhanced Coulomb; NG:1102–1110,1132 gives projected Hill–Wheeler. **Our fixed realization:** project \(H=h_{\rm c3}+V_{LS}+\Delta T_{\rm box,CM}\), using M04 `slater_ie_covariant(need_c3=True)` outputs at 2121–2131, `delta_t_box_cm` at 2134–2230 and the α reference at 2609–2611. No IE4, extra Gordon term or nucleus-specific switch. Use the full-\(K\) weights of 872–931, **not** their `slater_kernel_mw` call; retain norm cuts 941–951 and lowest surviving root. This is not a replay of M04’s asymmetric ⁷Li/⁷Be branches.

Reflect positions, widths and spinors by interchanging species, then recenter by mass. Use `temp.py`:2227–2243 for A=13 packets only; M04:1299–1316 for A=14. For A=11, our template puts each of the three trimer modes at M04:3252–3255 on each distinct valence site of the two-α configurations at 1229–1238, retaining the trimer’s internal \(z\)-axis. No measured core energies. NG:1228 inspected both carbon legs; the differences are transfer tests, not six unseen masses.

- **Implementation gate:** equalize masses, copy nn strong channels and response arrays to pp, zero explicit Coulomb, rebuild all dependent coefficients. Zeroing `VCoul_erf` alone leaves short-range Coulomb in M00:471–505. Require \(|D|<1\) keV.
- **Cost/convergence gate:** time representative diagonal and off-diagonal tiles on cake/tosh; stop if projected or actual cost exceeds **two hours per pair**, including checks. Double the default angular grids and test common valence rails scaled by 0.9 and 1.1 plus a doubled outermost separation. A shift >0.10 MeV is nonconvergence, not a physics verdict.
- **Accuracy gate:** compare nuclear binding differences from non-extrapolated AME2020, removing electrons and their binding consistently. Stop at A=13 for error >0.50 MeV; require three-pair RMS <0.35 MeV. The fixed sphere \(3\alpha\hbar c\,\Delta[Z(Z-1)]/(5\times1.2 A^{1/3}\,\mathrm{fm})\) gives 0.847 MeV RMS. Subtracting \(0.614\,\Delta Z\) MeV, fixed only on ⁷Li/⁷Be, gives **0.088 MeV** before the small electronic correction. Both take microseconds. Report first-order bare Coulomb on the same symmetric state. No practical advantage claim unless the solver beats the offset control and transfers without changes to a separately frozen family (reserve ¹⁰Be/¹⁰C). **Effort:** 2–4 days if the pilot passes.

**3. Three-nucleon elastic charge form factors — ³H and ³He.** First secure distinct separated charge measurements from [Beck et al., PRL 59 (1987)](https://doi.org/10.1103/PhysRevLett.59.1537); I verified the publication, not a point table. Stop before coding unless each card has ≥3 recoverable points with uncertainties at \(1\le q\le2.5\ \mathrm{fm}^{-1}\).

Expose `c_gs` from M03:543–574 on its antisymmetrized Gaussian bases, 888–954. **Our extension** of its radius operator is
\(F(q)=Z^{-1}\sum_i G_E^i\langle j_0(q\sqrt{1-\langle\Lambda\rangle}\,|\mathbf r_i-\mathbf R_{\rm cm}|)\rangle\).
Evaluate the Gaussian Fourier matrix elements; use M01:555–591 **bare** factors here to preserve M03’s stated radius convention. No fitted length or exchange charge. Require \(F(0)=1\) within \(10^{-6}\) and slope-derived mean-square radii within 0.5% of M03. Require median relative error in \(|F|\) <15% **on each nucleus**, beating both Gaussian and dipole controls matched to its predicted radius. Those controls take microseconds; the upstream M03 suite took 9.71 s on cake. Allow two development days and two CPU-hours; no speed claim against conventional few-body calculations.

### Closed tests and chart decision

**Archive the two-card E3 calculator, without retuning.** NG:925–931,1143,1226,1351 supply α charges, transmission and carbon’s bare E2. Our regular triangle/tetrahedron share \(d=(4\pi\,9.29)^{1/4}\) fm from that **one calibration**, with the first \(3^-\) exhausting the strength. Downward \(B(E3)\) from the vertex \(P_3\) sum gives **68.8, 154.7** screened versus **83.6, 188.2** bare. Measurements are [103(17), carbon (2023), Table 2](https://arxiv.org/html/2309.16586v1) and [205(10), oxygen (2014), Table 1](https://arxiv.org/html/1403.6773v2), in \(e^2\mathrm{fm}^6\). Mean absolute log error: **0.343 versus 0.147**. Geometry passes ×2; transferred screening loses. Its effect is indistinguishable here from shortening \(d\) by 3.2%.

- **Hydrogenic-1s:** retain as Dirac control. Defer He-like: cached ASD has 108 theoretical He-sequence entries and only one measured entry, neutral He.
- **Alpha-bond:** retain light binding benchmark; abandon unconditional FCC radii and heavy extrapolation. **Cluster-rotor:** retire rigid first-\(2^+\) energies and chart-wide E2.
- **Alpha-gas:** retire pairwise extrapolation. Finish the existing three-body run only; require converged positive threshold-relative energies and reduced errors for both frozen Ne/Mg candidates. The fitted carbon ground state earns no credit.
- **Odd-block-moment:** abandon the \(Z/A\) hub: zero of 271 lower-branch predictions closer than free Schmidt, not 271 wrong signs.
- **Block-bond v1/v2:** retire both. Exclusion alone cannot rescue v2: even lattice-only RMS was 270.6 MeV.

**Ask [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106) for an executable, non-double-counted spectator-dependent block energy through bulk coordination.** Light seams do not determine even the sign of the bulk neutron-excess penalty; better minimization of v2 makes masses worse. NG:1353–1370 names a ladder but does not independently supply its anchor energies. This is underdetermination, not an impossibility theorem. Reverse the decision for a frozen mass-independent functional with stable density, positive symmetry curvature and no stacking that beats a comparably calibrated liquid drop on both mass RMS and separation-energy signs on newly sequestered chains. Already inspected post-2020 scores are regression tests.

VERDICT: REVISED
