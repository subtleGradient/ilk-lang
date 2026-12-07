<!-- openai/gpt-6.2-astra#xhigh · revise · ses_db08d6d62ffeIjoQ19AfH2LUIl · 215 s -->

### Objection ledger

| Objection | Decision |
|---|---|
| The carbon octupole fails its frozen gate. | **Conceded; stop the calculator.** [Kelley, Purcell & Sheu, ENSDF evaluation (2017)](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=12C&unc=nds) give **12(2) W.u. downward** for the 9.641-MeV \(3^-\). At \(A=12\) that is \(102.7(17.1)\ e^2{\rm fm}^6\). Our 50.3 is **2.04× low**, outside ×1.5; removing screening gives 61.2, closer but still outside. Oxygen was a seen pilot. No length refit and no substitution of the established 14.079-MeV carbon \(4^+\) for the questionable lower \(4^+\). |
| A uniform sphere is too weak a mirror comparator. | **Conceded.** I reproduced the A=12,15 neighbor interpolation from AME2020. Its errors on A=13,14 are only **20 and 7 keV**, before electronic corrections. Separate the test of the Hamiltonian from practical usefulness. |
| Compact-basis convergence can miss the proton tail; IE4 is not the carbon replay. | **Fixed.** Extend the valence coordinates outward on both partners, not just between existing packets. Specify one identical Hamiltonian and label it ours. |
| Three-nucleon form-factor tables are unconfirmed; the slope and a 0.05 absolute tolerance are insufficient. | **Conceded.** Require point-level provenance before coding, test the resolved high-\(q\) signal separately, and publish residuals in experimental uncertainties. The slope is an implementation check only. |

### Revised build order

**Build the deuteron calculator first. In parallel, spend half a day securing the three-nucleon data. Leave mirror masses third.** The first two test whether the calculated charge distribution predicts more than its radius; the third tests whether strong-interaction errors cancel. None has demonstrated a speed advantage at matched accuracy.

NG and M00–M04 below are `Nuclear Geometry.tex` and the numbered `trefoil_*.py` files in the [pinned source directory](repos/asymmetric-tensor/Nuclear%20Geometry/), revision `d2bda8d`. Retain the Part II bank: its two couplings were jointly calibrated on \(E_d,a_{np}\) (NG 794–807). **No new fitted physics parameters.** Freeze each operator, comparator, roster and scorer before computing residuals. Previously inspected measurements are benchmarks, not blind discoveries.

**1. Deuteron elastic charge monopole \(G_C(q)\) — `nuc-1-1`.** M03 272–312 solves the coupled S/D radial pocket Hamiltonian. Expose its normalized \(u,w\) *before* the optional D-wave dressing; the function does not return them. Use the forward dressed proton/neutron Sachs factors from NG 580–589 and M01 507–591 with the induced proton surface charge, never the inverse-radius closure. **Our bridge:** equal-mass center coordinates and one-body impulse charge, without exchange currents:
\[
G_C=(G_E^p+G_E^n)\int (u^2+w^2)j_0(qr/2)\,dr .
\]
Require \(G_C(0)=1\) within \(10^{-5}\), change below 0.002 on halving the grid spacing and doubling the box, and slope radius within 0.5% of **2.243 fm**. That is not M03’s 2.208 fm: dressing changes the proton radius from 0.8195 to 0.9090 fm.

Score all eight extractions at \(0<q\le2.5\ {\rm fm}^{-1}\) in [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2), not points sampled from their fit. First two must each be within 10%. The serious control is an analytic Hulthén wavefunction \(u\propto e^{-0.23161r}-e^{-1.0360r}\), lengths fixed by binding and the model point radius, times the slope-matched nucleon dipole \([1+q^2(0.9090^2-0.11699)/12]^{-2}\). I obtain **7.14% median relative error** without fitting an Abbott point. Stop unless the calculated median beats both that and the same-radius Gaussian. One engineering day; minutes on cake/tosh. A conventional two-body solve costs comparable time; the analytic control is effectively instantaneous.

**2. Trinucleon elastic charge shape — `nuc-1-2`, `nuc-2-1`.** First recover separated experimental \(|F_{\rm ch}|\), \(q\), uncertainty, normalization and experiment ID: ≥3 distinct momenta per nucleus in \(1\le q\le2.5\ {\rm fm}^{-1}\). [Beck et al. (1987)](https://doi.org/10.1103/PhysRevLett.59.1537) measured both targets; I verified the publication, **not** a usable point table. Trace any Amroun world-data entries to their original measurements and deduplicate. If the data gate fails, stop before writing the operator.

Expose `c_gs` in M03 543–574 for the antisymmetrized correlated-Gaussian bases at 888–954. **Our extension** of its radius prescription is
\[
F(q)=Z^{-1}\sum_i G_E^i\langle j_0(q\sqrt{1-\langle\Lambda\rangle}\,|\mathbf r_i-\mathbf R_{\rm cm}|)\rangle .
\]
Evaluate the intrinsic Gaussian matrix elements including D components. Here freeze M01’s **bare-plus-Foldy** convention to match M03 940,954; do not select dressing by its residual. Check \(F(0)\) to \(10^{-6}\) and \(-6\,dF/dq^2|_0\) against the M03 squared radius to 0.5%.

On **each** nucleus require mean absolute \(|F|\) error <0.05 and lower than both instantaneous same-radius controls, \(e^{-q^2r^2/6}\) and \((1+q^2r^2/12)^{-2}\). Additionally require median relative error ≤25% on resolved points (\(|F|>3\sigma\)) above \(1.75\ {\rm fm}^{-1}\); no such point means no validated high-\(q\) shape. Report every residual and its uncertainty. Budget 2–3 development days, two hours compute maximum; the [full M03 replay](nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) took 10 seconds, not including this operator.

**3. Ground-state mirror displacement \(D=B_{\rm neutron-rich}-B_{\rm proton-rich}\) — ¹³C/¹³N and ¹⁴C/¹⁴O.** Solve \(H^{J\pi}f=EN^{J\pi}f\) in the observed \(1/2^-,0^+\) sectors respectively. NG 797–798, 814, 823, 1102–1110 and 1130–1134 give the interaction, pocket kinetic term, finite-charge/spectator Coulomb and projection. **Our Hamiltonian:** reflect *all* `temp.py` 2227–2255 packets by p↔n and recenter by mass; use `run_full_k_cov` 1649–1707 with `use_ie4=True, need_c3=True, nc_box=6, include_tan=True`, the box stress at 1766, and the lowest root with the norm cuts at 603–625. This changes upstream’s IE3 carbon choices. Carbon masses were inspected upstream; A=3,7 are development checks only.

Start with A=13. Require \(|D|<1\) keV with equal masses and a charge-symmetric kernel, including removal of Coulomb embedded in pp channels (M00 470–505). Recompute on doubled Euler grids, with radial midpoints, then with both partners’ outer valence sites extended along the same rays to 4 and 8 fm, keeping packet widths bounded (NG 1118). Require successive \(D\) changes <50 keV: ¹³N has \(S_p=1.943\) MeV versus \(S_n=4.946\) in ¹³C. Time a packet pair first; stop above four wall-hours per mirror pair on cake/tosh. Cost or convergence failure is not a physics result. Budget 2–4 development days.

Require both errors <0.30 MeV against electronically corrected AME2020 binding differences and lower mean absolute error than the fixed \(1.2A^{1/3}\)-fm uniform sphere **and** first-order finite-charge Coulomb on the same symmetric state. For practical use also beat the microsecond interpolation of \(D/|N-Z|\) between A=12 and 15: it gives 3.023 and 6.560 MeV versus 3.003 and 6.553 in the atomic convention. That comparator uses neighboring masses; beating only the sphere does not justify deployment.

### Retirements and the chart-wide decision

- **Hydrogenic 1s:** keep as a Dirac control. Defer He-like: the cached ASD table has 108 theoretical He-sequence entries and one measured entry, neutral He, already discussed upstream.
- **Alpha-bond:** retain light binding as a baseline; abandon its heavy extrapolation and unconditional FCC radii. **Cluster-rotor:** abandon rigid first-\(2^+\) predictions (0/16 held-out hits or near hits); the radius-conditioned higher-multipole rescue also failed.
- **Alpha-gas:** finish only the running three-body change fixed on ¹²C ground energy. Require converged, positive threshold-relative energies closer to **both** frozen Ne/Mg candidates without changing state selection. The assignments remain tentative.
- **Odd-block moment:** retire the \(Z/A\) hub. The lower branch has **109/271 correct signs but 0/271 closer than free Schmidt**.
- **Block-bond v1/v2:** retire both. Even without continuous collapse, v2 lattice RMS is 270.6 MeV; exclusion alone cannot repair the neutron-excess dependence.

**One question:** [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): *What executable spectator-dependent block energy separates immersion, pair and many-body contributions without double counting through bulk coordination?*

**Strongest objection:** NG 1355–1368 presupposes anchor energies and core operators; it does not determine them. Incompatible bulk responses can reproduce the same light seams. Better minimization then rewards the wrong response. To reverse the decision, require a frozen, mass-independent construction with stable density, positive symmetry-energy curvature, consistent particle/hole paths, and lower mass **and separation-energy** RMS than a comparably calibrated liquid drop on newly sequestered chains. The already inspected post-2020 scores are regression tests, not fresh evidence.

VERDICT: REVISED
