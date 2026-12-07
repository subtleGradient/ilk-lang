<!-- openai/gpt-6.2-astra#xhigh · revise · ses_db07aebd8ffeumqmjW6okNcD08 · 273 s -->

### Objection ledger

| Objection | Disposition |
|---|---|
| The deuteron charge fold already fails. | **Conceded; retire it.** I checked [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) and the arithmetic, not an independent eigensolve. At \(q=1.15\ {\rm fm}^{-1}\), the reported factors give \(0.494593\times0.856821=0.42378\), versus \(0.474(8)\): **10.6% low, 6.28 quoted uncertainties**. The eight-point median error is 24.38%, versus the attacker’s 10.18% with a Hulthén wavefunction and identical nucleon factors. Archive a replay; do not change operators and rescore. |
| Trinucleon data need not wait for Beck; neutron contraction is not verified by the slope. | **Fixed.** Collard supplies both isotopes. I checked the table text and the authors’ description: these are form factors separated from cross sections, not direct point-charge measurements. Keep our original operator as primary; label its neutron contraction explicitly. |
| Mirrors deserve timing, not a production run. | **Conceded.** Retain the four-hour cap and the cheap neighbor comparator. Also restrict the verdict to the draft kernel actually timed: its box operator differs from the pinned monograph. |

### Ranked build plan

**Build the trinucleon charge calculator first. Replace the failed deuteron fold with a free neutron–proton scattering test, not another deuteron charge prescription. Time the mirror kernel third.** None has demonstrated a computational advantage at matched accuracy.

File abbreviations follow the [upstream manifest at `d2bda8d`](../../../../nuclear/theory/README.md#pin-and-sources). Use the Part II bank, whose two couplings were calibrated jointly on \(E_d,a_{np}\) (NG 796–807). **Zero new fitted physics parameters.** Freeze code, rows, controls and gates before solving; record signed residuals, wall time and peak memory on cake/tosh. Inspected benchmarks are not blind.

**1. Elastic charge magnitude \(|F_{\rm ch}(q)|\): ³H and ³He, `nuc-1-2` and `nuc-2-1`.** M03 542–574, 888–954 provides an antisymmetrized correlated-Gaussian ground vector and mass-weighted center of mass. Export `c_gs` and evaluate the Gaussian Fourier matrix elements. **Our extension** of M03’s radius prescription is the one-body impulse operator
\[
F(q)=Z^{-1}\sum_iG_E^i(Q^2)
 \left\langle j_0\!\left(q\sqrt{1-\langle\Lambda_p\rangle}\,
 |\mathbf r_i-\mathbf R_{\rm cm}|\right)\right\rangle,\qquad Q^2=(0.197327q)^2\ {\rm GeV}^2.
\]
Use \(q\) in fm⁻¹ and M01 507–591 forward induced-charge, **bare-plus-Foldy** factors. No exchange charge or measured radius. M03 727–735 weights the contraction by **protons**; using it on neutrons too is ours. Since \(G_E^n(0)=0\), neutron contraction first affects \(q^4\). Report proton-only contraction and NG 820–823’s uncontracted coordinates as diagnostics, never substitutes for the primary.

Require \(F(0)=1\) within \(10^{-6}\) and the primary squared slope radius within 0.5% of M03’s. Score all ten rows per isotope at \(1\le q^2\le6\ {\rm fm}^{-2}\) in [Collard et al., Table II, p. 28 (1964 report; published 1965)](https://www.osti.gov/servlets/purl/4621238). Verify transcription against the scan; at \(q^2=4\) the rows read 0.175(4) and 0.1326(15). **Stop on either isotope** if mean absolute magnitude error is ≥0.05, fails to beat both model-radius Gaussian and dipole controls, or median relative error exceeds 25% on resolved \(q>1.75\) points.

For practical credit also beat the [Argonne AV18+UX density tables (Wiringa et al., 2014; archive updated 2025)](https://www.phy.anl.gov/theory/research/density/) folded with Kelly on each isotope; the preliminary median errors are only 2.9% and 4.5%. Cross the two densities with both nucleon prescriptions to identify what helped. Those tables cost just two quadratures. **2–3 development days, two CPU-hours maximum**; M03 alone took 9.71 s. A pass earns independent experimental replication and unchanged-operator transfer to ⁴He (M03 1029–1039), not a general charge-density claim.

**2. Low-energy unpolarized \(np\) total cross section: `nuc-1-0`, neutron projectile, energy-qualified rows in barns.** This tests the *energy dependence* of the parity-projected interaction without using a charge form factor. NG 796–807, 810–814 give the potential and divergence-form kinetic energy. Use M03 274–303 for the coupled triplet operator and 336–355 for the singlet. **Ours:** solve at positive CM energy, matching regular solutions to free Riccati–Bessel waves as in M03 407–422, generalized to the coupled channel. For the singlet phase and two triplet \(J=1\) eigenphases use
\[
\sigma=\pi k^{-2}\,[\sin^2\delta_s+3(\sin^2\delta_\alpha+\sin^2\delta_\beta)].
\]
This is a low-energy truncation. Check the omitted P waves with the odd-parity bank; require their correction and the grid/outer-matching-radius refinement each below 0.2%. Radiative capture is negligible at this precision ([Daub et al., 2013, §I](https://arxiv.org/abs/1211.2203)). Replay \(E_d,a_{np}\) as calibration checks, not hits.

The [author-supplied EXFOR subentry 14356002, April 2015](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/143/14356.x4) has **49 hydrogen points at 155–635 keV**, not a measured grid through 800 keV. Use every row and its total uncertainty, without floating normalization; report energy-resolution sensitivity. Stop if median absolute relative error exceeds 3% or fewer than two-thirds lie within two quoted uncertainties. The points share systematics: this is one experiment, not 49 independent confirmations. Compare against the instantaneous zero-range formula with \(a_s=a_{np},\,a_t=\hbar/\sqrt{2\mu|E_d|}\), and pre-experiment ENDF/B-VII.1 interpolation. Beating only zero range establishes finite-range information, not practical superiority. **One development day, 30-minute CPU cap.**

**3. Mirror binding displacement \(D=B_{n\text{-rich}}-B_{p\text{-rich}}\): ¹³C/¹³N, then ¹⁴C/¹⁴O. Timing pilot only.** Solve \(H^{J\pi}f=EN^{J\pi}f\) in the observed \(1/2^-,0^+\) sectors (NG 823, 1102–1110, 1132–1134). **Ours:** reflect `temp.py` 2227–2255 packets by exchanging species and recentering; use identical lowest-root IE4 + spin-orbit + radial/tangential box kernels on both sides (1649–1707, `nc_box=6, need_c3=True`). Load definitions through line 2476 only. This tests the **draft approximation**: lines 1373–1384 and 1418–1424 use stress averaging and packet-center weights rather than NG 1037–1053’s highest-core-mode subtraction and coordinate operator.

Time diagonal and off-diagonal tiles first. At 7,040 tiles, 2.05 s/tile consumes four hours before convergence checks. Stop on projected swapping or **four hours/pair**; budget failure means *unresolved*. Otherwise allow 2–4 development days. Require \(|D|<1\) keV after equalizing masses and all charge-dependent channels, including embedded pp Coulomb (M00 470–505). Double angular grids, insert radial midpoints, extend bounded-width valence rays to 4 then 8 fm, and lower norm cuts by a decade; require a retained outer direction and shifts <50 keV. Physics gate: both electronically corrected AME2020 errors <0.30 MeV and lower MAE than both uniform-sphere and first-order finite-charge Coulomb. Practical gate: MAE **plus** mean numerical uncertainty from decreasing refinement shifts <13.866 keV—the MAE of microsecond interpolation of \(D/|N-Z|\) between A=12 and 15. Two pairs cannot establish transfer.

### Retirements and reversal condition

- Keep **hydrogenic-1s** as a Dirac control. He-like ASD theoretical entries do not validate an experimental extrapolation.
- Keep **alpha-bond** only as a light binding baseline; retire heavy extrapolation and FCC radii. Retire **cluster-rotor**: 0/16 held-out first-\(2^+\) energies hit or near.
- Retire pairwise **alpha-gas** extrapolation. Finish only the running three-α-force test calibrated on ¹²C ground energy. Require converged positive energies closer to **both** frozen Ne/Mg candidates without reselecting levels; assignments remain tentative.
- Retire **odd-block-moment**: 0/271 lower-branch cases closer than free Schmidt, *not* 271 wrong signs. Retire **block-bond v1/v2**: 44.8/288.3 MeV RMS versus 14.6 for the fixed drop; [v2 before continuous collapse still gives 270.6](../../../../nuclear/theory/results/block-bond-v2.md).

**One question for Binyamin:** [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): what executable spectator-dependent block energy counts pair, immersion and many-body binding exactly once through bulk coordination?

**Chart-wide decision:** NG 1353–1370 conditions its ladder on unknown anchor energies and core operators. Light seams admit bulk responses with different neutron-excess penalties; better minimization of v2 makes masses *worse*. That is underdetermination, not an impossibility theorem. Reopen chart-wide work for a frozen functional with derived anchors, stable density, positive symmetry curvature and consistent particle/hole energies that beats a comparably calibrated liquid drop on **both mass and separation-energy RMS on newly sequestered chains**. The inspected post-2020 set is now a regression test.

VERDICT: REVISED
