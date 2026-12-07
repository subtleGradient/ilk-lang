<!-- openai/gpt-6.2-astra#xhigh · revise · ses_db083da51ffekNZ5sSSxjkfaY5 · 162 s -->

### Objection ledger

| Objection | Disposition |
|---|---|
| The deuteron control is too weak. | **Conceded and checked.** I integrated the published CD-Bonn amplitudes: normalization 0.9999998, point radius 1.9660 fm, median error **0.959%** with the same dipole fold. No conventional eigensolve is needed. |
| The slope check could be mistaken for agreement with experiment. | **Conceded.** The proposed fold gives 2.24276 fm versus [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?rd) 2.12778(27) fm: **11.1% high in mean-square radius**. This failure stands regardless of the finite-momentum result. |
| Trinucleon data are available; the charge operator is ambiguous. | **Fixed.** Collard Table II clears the data gate. NG uses laboratory coordinates directly; M03 contracts the proton second moment. Freeze separate operators and score both, without selecting the winner afterward. |
| Mirror convergence and cost gates cannot support a usefulness claim. | **Conceded.** I reproduce the neighbor-control errors of 20.48 and 7.25 keV. The 100-keV gate is for a coarse physics test only. Move mirrors to third and time the actual refined kernel first. |

### Ranked build plan

**Fund two charge-form-factor tests and one conditional mirror pilot. Do not fund another chart-wide mass fit.** This ranks information gained per day, not expected computational supremacy. None of the three has demonstrated a speed advantage at matched accuracy.

File and line references below use the [upstream source manifest](../../../../nuclear/theory/README.md#pin-and-sources), pin `d2bda8d`. Freeze prediction code, point rosters, numerical checks and scorers separately. Use the runnable Part II bank: \(G_S,C_{\rm FB}\) were calibrated on \(E_d,a_{np}\) (NG:796–807); neither is a validation observable. No new fitted physics parameters. Run on cake/tosh, record wall time and peak memory, and keep numerical failures distinct from measurement misses.

**1. Deuteron elastic charge monopole \(G_C(q)\) — `nuc-1-1`.** M03:272–312 solves the coupled \(S,D\) pocket Hamiltonian. Expose normalized `rf,u_d,w_d` at line 310, **before** the separate `w_srg` construction. Our equal-mass one-body charge operator is
\[
G_C(q)=[G_E^p(Q^2)+G_E^n(Q^2)]\int dr\,(u_d^2+w_d^2)j_0(qr/2),
\qquad Q^2=(0.197327q)^2\ {\rm GeV}^2
\]
for \(q\) in fm⁻¹. Use the forward, induced-charge **dressed** M01:555–591 factors, not an inverse-PDE fit; omit exchange currents. Print the actual \(D\)-state probability: the [bare-bank replay](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) rounds it to 0.00%, unlike NG:861’s 5.04%.

Require \(|G_C(0)-1|<10^{-5}\), grid halving and box enlargement changing \(G_C\) by <0.002, and the slope within 0.5% of \(2.208^2-0.8195^2+0.9090^2\) fm². That last check verifies the fold, **not** the radius prediction.

Score all eight [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) extractions through \(q=2.5\), reporting residuals in quoted uncertainties. Stop if either lowest point misses by >10%. Cross **M03 versus [CD-Bonn, Appendix D, Table 20 (2000)](https://arxiv.org/html/nucl-th/0006014v1)** with **M01 versus** \([1+q^2(0.9090^2-0.11699)/12]^{-2}\). Enforce CD-Bonn’s coefficient constraints. For wavefunction-shape credit also beat the same-radius Gaussian and the \(u\propto e^{-0.23161r}-e^{-1.0360r}\) control under identical nucleon folding; its lengths come from binding and the model point radius. Beating the tail’s 7.14% dipole score but losing to CD-Bonn is **not** practical improvement. One development day; minutes per run versus a table quadrature. Eight points test one curve, not transfer between nuclei.

**2. Trinucleon elastic charge distributions — `nuc-1-2`, `nuc-2-1`.** Expose `c_gs` from M03:543–574 on its antisymmetrized \(S,D\) Gaussian bases (888–954). Our finite-\(q\) extension is
\[
F(q)=Z^{-1}\sum_i G_E^i(Q^2)\langle j_0(qs_i|\mathbf r_i-\mathbf R_{\rm cm}|)\rangle .
\]
Use analytic Gaussian Fourier matrix elements, mass-weighted CM and M01:555–591 **bare** factors for both isotopes, preserving M03’s nucleon-radius convention.

- **Primary:** \(s_p=s_n=1\), literal NG:814,820–823. **Secondary:** \(s_p=\sqrt{1-\langle\Lambda_p\rangle},\,s_n=1\), extending M03:727–735,937–954. Report the earlier all-nucleon contraction as a sensitivity check: the neutron contraction enters at \(q^4\), so matching the radius cannot validate it.
- Require \(F(0)=1\) within \(10^{-6}\) and each slope within 0.5% of its **own** analytic mean-square radius. Only the proton-contracted variant must reproduce M03’s printed radii.
- Score the ten rows per isotope at \(1\le q^2\le6\) fm⁻² in [Collard et al., HEPL-336 (1964), Table II, p. 28](https://www.osti.gov/servlets/purl/4621238). Verify transcription against the scan, not OCR alone. Stop promotion unless the primary median absolute relative error in \(|F|\) is <15% **on each isotope** and beats Gaussian and dipole curves matched to its predicted radius. Reserve [Beck et al. (1987)](https://doi.org/10.1103/PhysRevLett.59.1537) for independent replication if separated points are recoverable.
- Two development days, two CPU-hours maximum; upstream M03 took [9.71 s on cake](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out). Radius controls take microseconds. [Piarulli et al. (2013)](https://arxiv.org/abs/1212.1105) already report accurate chiral few-body curves in this range; published curves are cheap to consult, and I have not timed their solver.

**3. Light-mirror displacement \(D=B_{n\text{-rich}}-B_{p\text{-rich}}\) — timing pilot only.** Start with ¹³C/¹³N (\(1/2^-\)); then ¹⁴C/¹⁴O (\(0^+\)) and ¹¹B/¹¹C (\(3/2^-\)). NG:823 gives spectator-enhanced Coulomb; NG:1102–1110,1132 gives projected Hill–Wheeler. Our common Hamiltonian is \(h_{\rm c3}+V_{LS}+\Delta T_{\rm box,CM}\) (M04:2121–2230,2609–2611), projected with M04:872–931 weights and 941–953 norm cuts, lowest root. No IE4 or extra Gordon term. Swap species on identical packets and recenter. Use `temp.py`:2227–2243 for the five A=13 packets, M04:1299–1316 for A=14; for A=11 place each trimer mode at M04:3252–3255 on each distinct M04:1229–1238 valence site, retaining its axis. Carbon configurations are upstream-informed, not blind inventions.

Require \(|D|<1\) keV after equalizing masses, copying nn strong/response channels to pp, removing explicit **and embedded** Coulomb (M00:471–505), and rebuilding coefficients. Time diagonal and off-diagonal tiles. A=13 alone, adding 0.9× and 1.1× valence rails and doubling angular grids, costs **1,881,600 angle/parity evaluations** for the refined physical pair: 92 ms per 24 evaluations aggregate would consume two hours before other checks. Stop if total projected or actual cost exceeds two hours per pair. Test doubled outer separation and halved norm cuts; log retained ranks. Shifts >0.10 MeV mean unresolved.

Score electronically corrected, non-extrapolated [AME2020 binding differences](../../../../nuclear/atlas/ground-states.csv). Stop on A=13 error >0.50 MeV or three-pair RMS ≥0.35 MeV. Compare first-order bare Coulomb on the symmetric state, a uniform \(1.2A^{1/3}\)-fm sphere, and that sphere minus an offset per unit \(\Delta Z\) fixed on A=7 alone (0.088 MeV RMS before electronic correction). For A=13,14 also interpolate \(D/|N-Z|\) between A=12,15. These arithmetic controls cost microseconds. For practical credit, errors **including the full refinement spread** must beat the controls on matching rosters and transfer unchanged to reserved ¹⁰Be/¹⁰C. Allow 2–4 development days only if timing passes.

### Existing machines and the chart decision

- Keep **hydrogenic-1s** as a Dirac pipeline control; He-like screened-orbital agreement would not establish new physics.
- Keep **alpha-bond** only as a light binding benchmark. Abandon heavy extrapolation and FCC radii. Retire **cluster-rotor** for first-\(2^+\) energies (0/16 held-out hits or near hits). Close the two-card E3 test: removing screening improves both strengths.
- Retire pairwise **alpha-gas** extrapolation. Finish the existing three-body run; require converged positive threshold-relative energies and smaller errors for both frozen Ne/Mg candidates. Carbon calibration earns no credit.
- Abandon the **odd-block** \(Z/A\) hub: 0/271 lower-branch predictions closer than free Schmidt, not 271 wrong signs.
- Retire **block-bond v1 and v2**. Exclusion alone cannot fix v2: [lattice-only RMS was 270.6 MeV](../../../../nuclear/theory/results/block-bond-v2.md).

**One question for Binyamin ([#106](https://github.com/lilalittle/asymmetric-tensor/issues/106)): what executable block-energy functional counts spectator dressing once and remains valid from one contact to bulk coordination?** Light seams do not determine even the sign of the bulk neutron-excess penalty. Better minimization worsened v2; NG:1353–1370’s ladder does not independently supply anchor energies. That is underdetermination at this pin, not an impossibility theorem. Reverse the chart decision for a frozen, mass-independent functional with stable density, positive symmetry curvature and no stacking that beats a comparably calibrated liquid drop on mass RMS **and** separation-energy signs on newly sequestered chains. Already inspected post-2020 scores are regression tests.

VERDICT: REVISED
