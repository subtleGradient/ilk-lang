<!-- openai/gpt-6.2-astra#xhigh · synthesize · ses_db0745cf4ffeyuNfgBe58VllOS · 208 s -->

**Build the ³H/³He charge-form-factor calculator first, the low-energy neutron–proton scattering calculator second, and fund only a timing test for mirror binding energies.** The first two have runnable wavefunctions or interactions and measurements that did not set their parameters. Mirrors offer the best chance that errors in absolute binding cancel, but also the strongest cheap comparator. None of the three has demonstrated a speed advantage at matched accuracy.

Use the [upstream pin `d2bda8d` and its file abbreviations](../../../../nuclear/theory/README.md#pin-and-sources): NG is *Nuclear Geometry.tex*; M00–M04 are the numbered `trefoil_*.py` scripts. Use the Part II interaction, not the retired Part I nuclear fit. Its \(G_S,C_{\rm FB}\) were fixed jointly on \(E_d,a_{np}\) (NG 796–807). **No new fitted physics parameters** in these three builds. Before solving, freeze input hashes, operators, rows, controls and scorers. Record signed residuals, wall time and peak memory on cake or tosh. Previously inspected targets are untuned benchmarks, not blind discoveries.

### 1. Elastic charge form factor: ³H and ³He

**Cards:** dimensionless \(|F_{\rm ch}(q)|\) on `nuc-1-2` and `nuc-2-1`. Export the normalized ground vector `c_gs` from M03 543–574 for the antisymmetrized correlated-Gaussian bases and mass-weighted centers at 888–954. **Our extension** of NG’s laboratory-radius equation (814, 820–823) is the one-body charge operator
\[
F(q)=\frac1Z\sum_i G_E^i\!\left((0.197327q)^2\right)
  \left\langle j_0\!\left(q|\mathbf r_i-\mathbf R_{\rm cm}|\right)\right\rangle .
\]
Use \(q\) in fm⁻¹, \(Q^2\) in GeV², analytic Gaussian matrix elements, and the forward proton/neutron factors from M01 507–591 with `dressed=False` (Foldy term retained). No exchange-charge operator or measured radius. Require \(|F(0)-1|<10^{-6}\) and \(-6\,dF/dq^2|_0\) within 0.5% of the independently evaluated mean-square charge radius for **this operator**.

**First test:** all ten rows per isotope at \(1\le q^2\le6\ {\rm fm}^{-2}\) in [Collard et al., HEPL-336, Table II, October 1964](https://www.osti.gov/servlets/purl/4621238). These are charge magnitudes extracted from electron-scattering cross sections. Check transcription against the scan; at \(q^2=4\) the values are 0.175(4) and 0.1326(15). Stop unless median absolute relative error is **<15% on each isotope** and beats both Gaussian and dipole curves with the same predicted slope radius. Report high-\(q\) errors and signed pulls: 15% is a screening threshold, not agreement within experimental uncertainty.

**Practical test:** Fourier-transform the normalized [Argonne ³H](https://www.phy.anl.gov/theory/research/density/h3.density) and [³He](https://www.phy.anl.gov/theory/research/density/he3.density) AV18+UX point densities (17 December 2012) and fold with Kelly factors (M01 2069–2080). Two radial quadratures give **0.18044 and 0.13935** at \(q^2=4\); provisional median errors are **2.9% and 4.5%**. Generation of the VMC densities was expensive; using them today is not. Require lower median error on **both** nuclei before promotion. Cross both densities with both nucleon prescriptions to distinguish a wavefunction gain from a folding gain. A pass earns independent experimental replication and unchanged-operator transfer to ⁴He (M03 962–1039). **Budget:** 2–3 development days, two CPU-hours; the [M03 replay alone took 9.71 s](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out).

### 2. Unpolarized neutron–proton total cross section

**Card:** `nuc-1-0`, neutron projectile, barns indexed by laboratory energy. Use NG 796–807, 810–814 and M03 274–304, 336–356. **Our addition:** solve the singlet and coupled triplet \(S,D\) equations at positive CM energy, matching to free Riccati–Bessel waves outside the interaction, extending M03 407–422. With triplet eigenphases \(\delta_1,\delta_2\), the low-energy elastic approximation is
\[
\sigma=\frac{\pi}{k_{\rm cm}^2}\left[\sin^2\delta_s+
  3(\sin^2\delta_1+\sin^2\delta_2)\right].
\]
Replay \(E_d,a_{np}\) without refitting; neither counts as a prediction. Require cross-section changes below 0.2% on grid halving and matching-radius doubling. Check that omitted P waves and radiative capture are negligible at that tolerance before comparing elastic to total.

**First test:** [Daub et al. (2013), EXFOR 14356002, April 2015](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/143/14356.x4) contains **49 hydrogen points at 155–635 keV**. Stop if the 155-keV prediction misses **10.78(12) b** by >5%. Across all rows require median absolute relative error ≤3% and at least **33/49** within two quoted total uncertainties. Do not float normalization; report sensitivity to energy resolution and shared systematics.

Compare with zero-range scattering using the same inputs, \(a_s=a_{np}\), \(a_t=\hbar/\sqrt{2\mu|E_d|}\), and with pre-experiment ENDF/B-VII.1 interpolation. Both are effectively instantaneous. Beating zero range tests finite-range physics; practical promotion requires beating ENDF on median relative error and replicating unchanged on the overlapping [Clement hydrogen measurements, EXFOR 10173003](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/101/10173.x4). **Budget:** one development day, 30 CPU-minutes.

### 3. Mirror ground-state binding displacement — timing only initially

**Pairs:** ¹³C/¹³N, then ¹⁴C/¹⁴O; \(D=B_{\rm neutron-rich}-B_{\rm proton-rich}\), conditional on observed \(J^\pi=1/2^-,0^+\), respectively. Solve the lowest root of \(H^{J\pi}f=EN^{J\pi}f\) (NG 823, 1102–1110, 1132–1134). **Our construction:** exchange species in the bounded-width packets of `temp.py` 2223–2255, recenter by mass, and use identical IE4, spin-orbit and radial/tangential box operators on both partners (1649–1707; `use_ie4=True, need_c3=True, nc_box=6, include_tan=True`). Load definitions through line 2476 without running `main()`. This tests a **draft kernel**, not V3.4: lines 1373–1384 and 1418–1424 use stress averaging and packet-center weights rather than NG 1037–1053’s core-mode subtraction and coordinate operator.

Time diagonal and off-diagonal tiles first. At 7,040 tiles, 2.05 s/tile consumes four hours **before** further convergence checks. Stop if the projected complete run swaps or exceeds **four wall-hours/pair**; record *unresolved*, not a physics failure. Only a timing pass authorizes 2–4 development days.

Require \(|D|<1\) keV with masses and interactions made charge-symmetric, including removal of embedded pp Coulomb (M00 470–505). Double angular grids, add radial midpoints, extend valence centers to 4 then 8 fm, and lower norm cuts tenfold. Require retained outer basis directions and shifts <50 keV. Stop at either electronically corrected AME2020 error ≥0.30 MeV; require lower mean absolute error than uniform-sphere and first-order finite-charge Coulomb controls. For practical credit, mean error **plus** mean numerical uncertainty must beat **13.87 keV**: microsecond interpolation of \(D/|N-Z|\) between A=12 and 15 misses by only 20.48 and 7.25 keV on the [same masses](../../../../nuclear/atlas/ground-states.csv). Two pairs cannot establish transfer.

### What to retire

- **Hydrogenic-1s:** keep as a Dirac pipeline control. Do not promote helium on [agreement with theoretical reference values](../../../../nuclear/cases/he-sequence/result.md); conventional third-order perturbation theory already does better there.
- **Alpha-bond:** retain light \(N=Z\) binding as a baseline; abandon heavy extrapolation and FCC radii. **Cluster-rotor:** abandon the general spectrum/transition calculator; [0/16 held-out first-\(2^+\) energies](../../../../nuclear/theory/results/cluster-rotor.md) hit or came near. Named light configurations are not a spectrum generator.
- **Alpha-gas:** retire pairwise extrapolation. Finish only the running three-α-force test fixed on ¹²C ground energy. Require converged, positive threshold energies closer to **both** frozen ²⁰Ne/²⁴Mg candidates than the [pairwise results](../../../../nuclear/theory/results/alpha-gas.md), without changing the selected states. The assignments remain tentative.
- **Odd-block moment:** retire \(g_l=Z/A\). The [lower-branch result](../../../../nuclear/theory/results/odd-block-moment-residuals.csv) is **0/271 closer than free Schmidt**, not 271 wrong signs; 109 signs were correct.
- **Block-bond v1/v2:** retire both. RMS errors are 44.8/288.3 MeV versus 14.6 for the fixed drop. Preventing continuous collapse alone leaves [270.6 MeV lattice-only RMS](../../../../nuclear/theory/results/block-bond-v2.md).
- **Deuteron charge fold:** archive the [negative calculation](03a-astra-A-attacks-astra-B.md). At 1.15 fm⁻¹ it gives 0.42378 versus [Abbott v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) 0.474(8), a −6.28σ miss. Do not change the operator and rescore those data.

### What would reopen the chart

Ask Binyamin [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): **What executable block-energy functional counts pair binding, immersion and spectator dressing exactly once, from a light seam through bulk coordination?**

The strongest objection is underdetermination: agreement on light seams does not even fix whether neutron excess costs or releases energy in bulk. Better minimization made v2 worse. NG 1353–1368 assumes anchor energies and core potentials; the ladder does not calculate them at this pin. Refute that objection with a frozen construction that derives its anchors, gives stable density without stacking, positive symmetry-energy curvature and consistent particle/hole energies, then beats a comparably calibrated liquid drop on **both mass and separation-energy RMS on newly sequestered chains**. The inspected post-2020 set is now a regression test, not that experiment.

### Open disagreements

- **Trinucleon coordinates:** choose NG’s uncontracted laboratory operator as primary because NG 820–823 explicitly specifies it. Report M03’s proton contraction and its extension to neutrons as diagnostics only. The radius slope cannot decide neutron contraction because \(G_E^n(0)=0\).
- **Mirror scope and budget:** choose the two-pair, four-hour draft-kernel pilot over a broader two-hour-per-pair roster. It uses existing bounded packet lists rather than inventing another nucleus’s basis. Defer A=11/10 and any V3.4 claim; neither a timing pass nor a good draft result resolves the operator disagreement.

VERDICT: SYNTHESIS
