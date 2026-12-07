<!-- openai/gpt-6.2-astra#xhigh · revise · ses_db083da1affe58JKiWSvnoGmgl · 292 s -->

### Objection ledger

| Objection | Decision |
|---|---|
| The deuteron can pass while losing to equally cheap formulas. | **Conceded.** I reproduced median errors of 7.141% (dipole), 4.845% (monopole) and 4.905% (Kelly). Require a win against all three **and** against a Hulthén wavefunction folded with the identical theory charge operator. |
| The deuteron tensor admixture and radius have been credited to the wrong calculation. | **Conceded.** The [Part I replay](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out), lines 34–39, actually contains NG’s 5.04% and 0.2858 fm²; there the quadrupole is **calibrated**. The [Part II replay](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out), line 5, prints 0.00% and 0.0098 fm². Keep the Part II wavefunction. Its dressed-charge slope is a check, not a hit. |
| The mirror pilot cannot establish a 14-keV advantage with 50-keV numerical stability. Its cost estimate omits the expensive refinements. | **Fixed.** Separate physics and usefulness thresholds; test retained tail directions and norm cuts. Time the refined kernel before authorizing either pair. |
| The trinucleon contraction conflicts with NG, and the two charge prescriptions do not demonstrate transfer. | **Conceded.** Keep the script convention primary, publish the no-contraction diagnostic, and reserve a same-operator transfer test. |

### Ranked build order

**Authorize one deuteron calculation now, a half-day trinucleon data check in parallel, and only a timing pilot for mirrors.** None is yet a working transferable calculator. NG and M00–M04 denote the monograph and numbered scripts in [upstream `Nuclear Geometry/` at `d2bda8d`](https://github.com/lilalittle/asymmetric-tensor/tree/d2bda8d/Nuclear%20Geometry). Use the Part II bank: \(G_S,C_{\rm FB}\) jointly fixed by \(E_d,a_{np}\) (NG 796–807). **No new fitted physics parameters.** Freeze operators, scoring inputs and comparators before computing predictions; run on cake/tosh. The Abbott and mirror benchmarks have been inspected, not tuned on; neither is blind.

**1. Deuteron elastic charge monopole \(G_C(q)\), `nuc-1-1`.** M03 272–312 solves the coupled S/D radial pocket Hamiltonian. Export normalized \(u,w\) before the alternative dressing at 325–334. Print the unrounded \(P_D=\int w^2dr\); do not attribute a monopole success to the tensor force. Use forward, induced-charge, dressed nucleon Sachs factors from NG 580–589 and M01 507–591. **Our approximation:** equal-mass center coordinates and one-body impulse charge, no exchange currents:
\[
G_C(q)=(G_E^p+G_E^n)\int (u^2+w^2)j_0(qr/2)\,dr .
\]
Check \(G_C(0)=1\) to \(10^{-5}\), changes below 0.002 on halving grid spacing and doubling the box, and slope radius within 0.5% of 2.243 fm. That last value uses the dressed proton radius 0.9090 rather than 0.8195 fm; its **squared** slope is already 11.1% too large versus [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?rd).

Score all eight [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) extractions through \(2.5\ {\rm fm}^{-1}\), not samples from their fitted curve. Stop if either first point misses by >10%; for agreement with measurement require both within two quoted standard uncertainties. Report all eight signed pulls. Require median absolute relative error lower than the same-radius Gaussian and **every** Hulthén control: \(u_H\propto e^{-0.23161r}-e^{-1.0360r}\) (binding and model point radius; \(r\) in fm), times (i) slope-matched dipole, (ii) slope-matched monopole, (iii) [Kelly 2004](https://doi.org/10.1103/PhysRevC.70.068202), M01 2069–2080, or (iv) the identical M01 dressed factors. For (i–ii) the nucleon squared slope radius is \(0.9090^2-0.11699\ {\rm fm}^2\). These controls are instantaneous after tabulating the nucleon factors; only (iv) isolates the value of solving M03. **One development day, minutes of CPU;** no speed advantage over conventional two-body quantum mechanics claimed.

**2. Trinucleon elastic \(|F_{\rm ch}(q)|\), `nuc-1-2` and `nuc-2-1`.** First secure separated charge data at ≥3 distinct momenta **per nucleus** in \(1\le q\le2.5\ {\rm fm}^{-1}\), with uncertainties, normalization and original experiment IDs. [Beck et al. (1987)](https://doi.org/10.1103/PhysRevLett.59.1537) covers both nuclei; I verified the publication, not a usable point table. Deduplicate world-data compilations. Stop after half a day if provenance fails.

Export `c_gs` from M03 543–574 for its antisymmetrized S/D Gaussian bases, 888–954. **Our extension** of M03’s radius rule is
\[
F(q)=Z^{-1}\sum_i G_E^i(q)\left\langle j_0\!\left(q\sqrt{1-\langle\Lambda\rangle}\,|\mathbf r_i-\mathbf R_{\rm cm}|\right)\right\rangle .
\]
Use mass-weighted CM and M01 bare-plus-Foldy factors. Check normalization to \(10^{-6}\) and slope against M03’s squared radius to 0.5%. Publish contraction removed as a fixed diagnostic: NG 820–823 says the solved coordinates are already laboratory coordinates. It cannot rescue a primary miss.

On **each** nucleus require mean absolute magnitude error <0.05 and below both model-radius Gaussian and dipole controls; additionally require median relative error ≤25% above \(1.75\ {\rm fm}^{-1}\) on signals exceeding \(3\sigma\). No resolved point means no validated high-\(q\) result. Report pulls. **2–3 development days, two-hour compute cap**; M03 itself took 10 seconds on cake, and the analytic controls cost less. A pass earns an unchanged-operator test on ⁴He using M03 1029–1039, not a transfer claim from deuterium.

**3. Ground-state mirror binding displacement \(D=B_{\rm neutron-rich}-B_{\rm proton-rich}\): ¹³C/¹³N first, then ¹⁴C/¹⁴O.** Solve \(H^{J\pi}f=EN^{J\pi}f\) in the observed \(1/2^-,0^+\) sectors. NG 814, 823, 1102–1110, 1124–1134 specify pocket kinetics, spectator Coulomb, inclusion–exclusion and projection. **Ours:** reflect every carbon packet in `temp.py` 2227–2255 by \(p\leftrightarrow n\), recenter by mass, and use the same lowest-root IE4 Hamiltonian on both partners (`run_full_k_cov`, 1649–1707; `need_c3=True, nc_box=6, include_tan=True`, `sig_a0` at 1766). This replaces carbon’s IE3 choice. Import only the source through line 2476; the [replay receipt](../../../../nuclear/upstream/replay/cb149d3/cake/temp.receipt.txt) documents the console-text cut. Do not run `main()`.

Time diagonal **and** off-diagonal tiles and measure peak resident memory. At doubled angular resolution ten packets per partner already require 7,040 tiles: **2.05 s/tile exhausts four hours** before other checks. One A=14 complex intermediate alone is 288 MiB (1311–1346). Stop if projected total exceeds four hours/pair or requires swapping. Allow 2–4 development days only if feasible.

Require \(|D|<1\) keV for equal masses and charge-symmetric interactions, removing embedded pp Coulomb too (M00 470–505). Double Euler grids, insert radial midpoints, extend both partners’ valence rays to 4 then 8 fm at bounded widths, and relax both norm cuts (0.005, 0.002; `temp.py` 610–620) by a decade. Log retained ranks and verify an outer direction survives projection. **Physics pilot:** each refinement shifts \(D<50\) keV, both errors <0.30 MeV, and MAE beats the \(1.2A^{1/3}\)-fm uniform sphere and first-order finite-charge Coulomb on the same symmetric state. **Practical gate:** interpolating \(D/|N-Z|\) between A=12,15 costs microseconds. Using [AME2020](../../../../nuclear/atlas/ground-states.csv) and the [repo electronic correction](../../../../nuclear/cards/data/models/scripts/build.py), I get errors **20.482 and 7.249 keV**. Require solver MAE **plus** mean numerical uncertainty <13.866 keV. Estimate uncertainty per pair by summing final grid, basis and cut shifts after verifying decreasing shifts on further refinement; otherwise report *unresolved*. A budget stop is not a physics failure.

### Retirements and reversal condition

- Keep hydrogenic 1s as a Dirac control; do not count theoretical ASD He-like entries as measurements. Keep alpha-bond’s light binding baseline; abandon its heavy extrapolation and FCC radii.
- Retire the rigid rotor: 0/16 held-out first-\(2^+\) energy hits or near hits. Its radius-conditioned carbon E3 rescue also missed: 50.3 versus 102.7(17.1) \(e^2{\rm fm}^6\). No length refit.
- Finish only the running three-alpha-force test fixed on ¹²C ground energy. Require converged positive threshold energies closer to **both** frozen Ne/Mg candidates without reselecting states; assignments remain tentative.
- Retire the odd-block hub: **109/271** lower-branch signs correct, **0/271** closer than free Schmidt. Retire block-bond v1/v2: 44.8/288.3 MeV RMS versus 14.6 for the fixed drop; preventing continuum collapse alone leaves v2 lattice RMS at 270.6.

**One question:** [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): what executable spectator-dependent energy separates immersion, pair and many-body binding through bulk coordination without double counting?

**Why stop chart-wide work:** NG 1355–1368 requires anchor energies and core operators; it does not determine them. Mutually incompatible bulk responses reproduce the light seams. This is underdetermination, not an impossibility theorem. Reverse the decision for a frozen construction with derived anchors, stable density, positive symmetry-energy curvature, consistent particle/hole paths, and lower mass **and separation-energy** RMS than a comparably calibrated liquid drop on newly sequestered chains. The inspected post-2020 set is now a regression test.

VERDICT: REVISED
