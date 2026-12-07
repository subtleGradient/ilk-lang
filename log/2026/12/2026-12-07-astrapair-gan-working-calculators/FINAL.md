# GAN result: Which calculators from Binyamin's theory can actually work, and in what order?

Sides: A = openai/gpt-6.2-astra, B = openai/gpt-6.2-astra (effort xhigh). Rounds: 3; plans did not converge; final audit by astra-B: BLOCKING (see DISSENT.md).

**Build the ³H/³He elastic charge-form-factor calculator first. Finish the independent neutron–proton cross-section replay second; don’t build an ENDF replacement. Fund only a timing test for mirror binding energies.** The first has runnable wavefunctions and an untuned shape measurement. The second already shows that the interaction predicts useful energy dependence, but its advantage over table lookup does not replicate. The third could benefit from cancellation of binding-energy errors, but must resolve differences at the tens-of-keV scale to be useful. None has demonstrated a speed advantage at matched accuracy.

Use the [upstream files at `d2bda8d`](../../../../nuclear/theory/README.md#pin-and-sources): NG is *Nuclear Geometry.tex*; M00–M04 are the numbered scripts. Use the Part II nuclear interaction: \(G_S,C_{\rm FB}\) were fixed jointly on \(E_d,a_{np}\) (NG 796–807). **No new fitted physics parameters.** Freeze operators, row lists, input hashes, comparators and scorers before further model–data comparisons. Record signed residuals, wall time and peak memory on cake or tosh. Inspected measurements are untuned benchmarks, not blind discoveries.

### 1. Elastic charge magnitude \(|F_{\rm ch}(q)|\) — ³H and ³He

**Cards:** `nuc-1-2` and `nuc-2-1`, dimensionless, indexed by momentum transfer. Export `c_gs` from M03 543–574 for the antisymmetrized correlated-Gaussian bases and mass-weighted centers at 888–954. **Our extension** of NG’s laboratory-radius operator (814, 820–823) is
\[
F(q)=Z^{-1}\sum_i G_E^i\!\left((0.197327q)^2\right)
\left\langle j_0\!\left(q|\mathbf r_i-\mathbf R_{\rm cm}|\right)\right\rangle ,
\]
with \(q\) in fm⁻¹ and \(Q^2\) in GeV². Evaluate the Gaussian matrix elements analytically. Use M01 507–591 forward Sachs factors with `dressed=False`, retaining the Foldy term. Using the **free-proton finite-\(q\) factor inside the nucleus is ours**: NG 740 changes the proton geometry in medium. No exchange charge or measured radius. Use uncontracted laboratory coordinates as primary; report M03’s proton contraction and its extension to neutrons as diagnostics only. Neither can rescue a primary miss. Require \(|F(0)-1|<10^{-6}\) and \(-6\,dF/dq^2|_0\) within 0.5% of the independently evaluated squared radius **for this operator**.

**First measurement test:** all ten charge-magnitude extractions per isotope at \(1\le q^2\le6\ {\rm fm}^{-2}\) in [Collard et al., HEPL-336, Table II, p. 28 (1964)](https://www.osti.gov/servlets/purl/4621238). Check transcription against the scan; at \(q^2=4\) the values are 0.175(4) and 0.1326(15). Stop unless **each isotope** satisfies all three:

- All-row median absolute relative error <15%, lower than both Gaussian and dipole controls with the same predicted slope radius.
- Mean absolute magnitude error <0.05.
- Median absolute relative error **≤25% on resolved \(q>1.75\ {\rm fm}^{-1}\) points** (signal \(>3\sigma\)). A good low-\(q\) median cannot qualify the full curve.

Report pulls; passing these screens is not agreement within experimental uncertainty. For practical promotion also beat the normalized [Argonne ³H](https://www.phy.anl.gov/theory/research/density/h3.density) and [³He](https://www.phy.anl.gov/theory/research/density/he3.density) AV18+UX densities (17 December 2012) folded with Kelly factors (M01 2069–2080), on each isotope’s all-row median. The provisional benchmarks are **2.9% and 4.5%**; using the published densities costs two radial quadratures, not a fresh Monte Carlo run. Cross both densities with both nucleon prescriptions to identify whether the wavefunction helped. A pass earns independent experimental replication and unchanged-operator transfer to ⁴He (M03 962–1039). **Budget:** 2–3 development days, two CPU-hours; [M03 alone took 9.71 s](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out).

### 2. Unpolarized neutron–proton total cross section — replay and archive

**Card:** ¹H target `nuc-1-0`, neutron laboratory energy, barns. Use NG 796–807, 810–814 and M03 118–135, 274–304, 336–356. **Our addition:** match the positive-energy singlet and coupled triplet \(S,D\) solutions to free Riccati–Bessel waves (extend M03 407–422). With CM momentum \(k\) and triplet eigenphases \(\delta_{1,2}\), the low-energy elastic approximation is
\[
\sigma=\pi k^{-2}\!\left[\sin^2\delta_s+3(\sin^2\delta_1+\sin^2\delta_2)\right].
\]

I independently reproduced the point-energy scores by radial matrix recurrence, and the calibration values \(a_{np}=-23.7400\) fm and \(E_d=-2.22457\) MeV. The latter two earn no predictive credit. At 155 keV, mesh refinement from 960 points/24 fm to 3,840 points/48 fm changes **11.0748 to 11.0636 b**. Against 10.78(12) b this passes the 5% stop but is **2.36 quoted uncertainties high**.

| Experiment, no floated normalization | Rows | Median absolute relative error: M03 / ENDF | Within two quoted errors: M03 / ENDF |
|---|---:|---:|---:|
| [Daub, EXFOR 14356002, April 2015](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/143/14356.x4), 155–635 keV | 49 | 1.665% / 1.730% | 45 / 43 |
| [Clement, EXFOR 10173003, December 2000 revision](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/101/10173.x4), 501.10–634.20 keV | 56 | 3.078% / 1.255% | 35 / 49 |

The ENDF scores are the [audit’s](91-audit.md), using [ENDF/B-VII.1](https://www.nndc.bnl.gov/endf-b7.1/download.html), hydrogen rev. 532 (2011-12-05), MF3/MT1. Clement quotes statistical errors and predates ENDF; Daub quotes total errors. **Daub passes** the ≤3% median and ≥33/49 two-error screens, beating the instantaneous zero-range control (9.41%, using \(a_s=a_{np},\,a_t=\hbar/\sqrt{2\mu|E_d|}\)). **Practical promotion fails on Clement.** Even the narrow Daub advantage reverses under a common −0.35% shift of its central values, a systematic-sensitivity check, not a correction.

Finish by checking <0.2% mesh sensitivity across the roster and folding both predictions with the experimental resolution; preserve the point-energy scores. The audit’s diagonal P-wave estimate and ENDF capture contribution are each \(<10^{-4}\) b at the endpoints. **Cap:** half a development day, 30 CPU-minutes. Archive the finite-range result; neither experiment is unseen, and neither warrants retuning.

### 3. Mirror ground-state binding displacement — timing only

**Pairs:** ¹³C/¹³N, then ¹⁴C/¹⁴O. Predict \(D=B_{\rm neutron-rich}-B_{\rm proton-rich}\), conditional on observed \(J^\pi=1/2^-,0^+\), respectively. Solve the lowest \(H^{J\pi}f=EN^{J\pi}f\) root (NG 823, 1102–1110, 1132–1134). **Our construction:** exchange species in `temp.py` 2223–2255’s bounded-width packets, recenter by mass, and use identical IE4, spin-orbit and radial/tangential box operators (1649–1707; `use_ie4=True, need_c3=True, nc_box=6, include_tan=True`). Load definitions through line 2476 without running `main()`. This tests the **draft kernel**, not V3.4: lines 1373–1384 and 1418–1424 use averaged stress subtraction and packet centers instead of NG 1037–1053’s core-mode subtraction and coordinate operator.

Time diagonal and off-diagonal tiles. At 7,040 tiles, 2.05 s/tile exhausts four hours before further checks. Stop as **unresolved** if the complete refined run would swap or exceed four wall-hours/pair. Only a timing pass authorizes 2–4 development days.

Require \(|D|<1\) keV with equal masses and charge-symmetric interactions, removing embedded pp Coulomb too (M00 470–505). Double angular grids, insert radial midpoints, extend valence centers to 4 then 8 fm and lower norm cuts tenfold. Require retained outer directions and shifts <50 keV. Stop if either electronically corrected AME2020 error reaches 0.30 MeV or the two-pair mean absolute error fails to beat both uniform-sphere and first-order finite-charge Coulomb controls. For practical credit require **mean absolute error plus mean numerical uncertainty <13.866 keV**; sum final absolute refinement shifts per pair only after demonstrating decreasing shifts. Microsecond interpolation of \(D/|N-Z|\) between A=12 and 15 misses by just 20.482 and 7.249 keV on the [same masses](../../../../nuclear/atlas/ground-states.csv). Two pairs cannot establish transfer.

### Retirements

- **Hydrogenic-1s:** keep as a Dirac control. The [He-like comparison](../../../../nuclear/cases/he-sequence/result.md) used theoretical references; conventional third-order perturbation already does better.
- **Alpha-bond:** retain light \(N=Z\) binding as a baseline; abandon heavy extrapolation and FCC radii. **Cluster-rotor:** retire the general spectrum/transition calculator: [0/16 held-out first-\(2^+\) energies](../../../../nuclear/theory/results/cluster-rotor.md) hit or came near. Named light configurations are not a spectrum generator.
- **Alpha-gas:** retire pairwise extrapolation. Finish only the running three-α-force test fixed on ¹²C ground energy. Require converged positive threshold energies closer to **both** frozen ²⁰Ne/²⁴Mg candidates (+4.43/+4.82 MeV) than the [pairwise results](../../../../nuclear/theory/results/alpha-gas.md), without reselecting states. Both assignments remain tentative.
- **Odd-block moment:** retire \(g_l=Z/A\). The [lower branch](../../../../nuclear/theory/results/odd-block-moment-residuals.csv) has 0/271 closer than free Schmidt, **not** 271 wrong signs; 109 signs are correct.
- **Block-bond v1/v2:** retire both: 44.8/288.3 MeV RMS versus 14.6 for the fixed drop. Preventing continuous collapse alone leaves [270.6 MeV lattice-only RMS](../../../../nuclear/theory/results/block-bond-v2.md).
- **Deuteron charge fold:** archive the [negative calculation](03a-astra-A-attacks-astra-B.md): 0.42378 versus [Abbott et al. (2000)](https://arxiv.org/html/nucl-ex/0002003v2) 0.474(8) at 1.15 fm⁻¹. Do not change the operator and rescore.

### What would reopen chart-wide work

Ask Binyamin [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): **What executable block-energy functional counts pair binding, immersion and spectator dressing exactly once, from a light seam through bulk coordination?**

The strongest objection is **underdetermination at this pin**, not an impossibility theorem. Light seams do not fix even the sign of the bulk neutron-excess penalty: v2 rewards extra dineutrons, and better minimization worsens binding. NG 1353–1368 requires anchor energies and core potentials rather than deriving them there. Reopen the chart for a frozen construction with derived anchors, stable density without stacking, positive symmetry-energy curvature and consistent particle/hole energies, then require it to beat a comparably calibrated liquid drop on **both mass and separation-energy RMS on newly sequestered chains**. The inspected post-2020 results are regression tests, not that experiment.

### Open disagreements

None on the audit’s corrections or the build order. The NG/M03 coordinate difference and the draft/V3.4 mirror-operator difference remain physics uncertainties; neither is a license to switch prescriptions after scoring.

VERDICT: SYNTHESIS
