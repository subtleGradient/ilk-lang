<!-- openai/gpt-6.2-astra#xhigh · propose · ses_db098161cffecIekOw7LcDNZuc · 322 s -->

**Build three narrow calculators, not another mass surface.** My order is: **(1) light-cluster electric multipole strengths, (2) light mirror binding differences, (3) three-nucleon elastic charge form factors.** The first costs almost nothing to falsify; the second tests whether the strong-interaction error actually cancels; the third tests the *shape* of a computed wavefunction, not another number at zero momentum. None has yet demonstrated a speed advantage at matched accuracy.

Below, NG is `Nuclear Geometry/Nuclear Geometry.tex`, and M01/M03/M04 are the correspondingly numbered `trefoil_*.py` files there, all at **`d2bda8d`**. Retain the Part II bank, including its two upstream calibrations \(G_S\leftarrow E_d,\ C_{\rm FB}\leftarrow a_{np}\) (NG 794–807). No new Hamiltonian parameters. Freeze operators, rosters, comparators and predictions before joining target data; distinguish a missing measurement from a failed numerical solve.

### 1. \(B(E3)\) and \(B(E4)\) to the ground state of ¹²C and ¹⁶O

Predict the **first \(3^-\to0^+\) and first \(4^+\to0^+\)** strengths, not their energies. NG gives sealed \(2e\), spin-zero α blocks (924–931), a compact three-α ring (1210–1226), four α’s in ¹⁶O (1351), and multipole transmission \(T_L=(2L+1)/(2L+1+L\bar\Sigma)\) (1140–1148). **Ours:** equilateral triangle/regular tetrahedron, one symmetry-allowed ground-band transition exhausting the geometric strength, spherical α charge profiles, and transferring carbon’s \(\bar\Sigma=0.240\) to oxygen. These are testable assumptions, not a derived tetrahedral spectrum.

Remove the known 4.20-fm spacing error by making this a **radius-conditional** calculator: \(R^2=r_{\rm ch}^2-r_{\alpha}^2\), using the independently measured ground-state radius and NG’s \(r_\alpha=1.690\) fm. No transition fixes a parameter. The addition theorem and downward detailed balance give, for \(n\) vertices,
\[
 B(EL\downarrow)=T_L^2\,\frac{(Ze)^2 R^{2L}}{4\pi n}
 \left[1+(n-1)P_L\!\left(-1/(n-1)\right)\right].
\]
**Cheapest first step, already checkable by arithmetic:** this gives carbon **50.3, 36.5** and oxygen **202.1, 414.9** in \(e^2{\rm fm}^{2L}\), respectively. Oxygen is a *pilot*, not blind: [Bijker & Iachello, v2, 2014, Eq. 6 and Table I](https://arxiv.org/html/1403.6773v2) report **205(10), 378(133)**; their conventional analytic model gives **181, 338** with a length from elastic scattering. Both methods cost microseconds. Oxygen does not establish an AMT advantage.

Freeze carbon now. Verify absolute strengths from the adopted evaluations or electron-scattering measurements: `ensdf/gammas.csv` has **no \(B(E3)\) or \(B(E4)\) column**. Stop expansion if carbon \(B(E3)\) misses by more than ×1.5, or if no independent absolute strength is recoverable. Report every available line; require lower median absolute log error than the **same-radius, \(T_L=1\)** control before crediting screening. Budget: half a day, mostly provenance.

### 2. Mirror displacement \(D=B_{\rm neutron\ rich}-B_{\rm proton\ rich}\)

Score bound ground-state pairs **¹³C/¹³N** and **¹⁴C/¹⁴O**; **³H/³He and ⁷Li/⁷Be are development checks only**. Compute both lowest eigenvalues in the observed analog \(J^\pi\) sectors from \(Hf=ENf\), then subtract. NG 797–798, 814, 822–823, 862 supply parity-gated forces, pocket kinetic energy, finite-charge and spectator Coulomb, and charge-symmetry breaking; 1102–1110 and 1130–1134 specify projection. An equal strong core can cancel without an accurate *absolute* core mass.

**Ours:** transfer the *entire* neutron-rich packet basis by exchanging p and n, recenter by mass, and solve again, rather than assigning a Coulomb monopole at an invented block distance. Use the explicit `temp.py` generator lists 2227–2255 as data, not its broken driver or its printed energies; port the projected IE4 kernel and radial-plus-tangential box prescription symmetrically. This matters: **M04 3273–3278 uses IE4 for ⁷Li but not ⁷Be**. Reproducing that subtraction is not an isospin test.

First require \(D<1\) keV **in absolute value** with equal masses and all charge-dependent terms switched off. Double angular quadrature and augment both bases identically with radial midpoints: stop if \(D\) moves by >50 keV. Score against non-`#` AME2020 binding differences, not raw atomic mass differences (remove free-particle and electronic contributions). Require **both** errors <0.30 MeV and smaller pair-averaged absolute error than the fixed uniform-sphere difference of \(3\alpha\hbar c\,Z(Z-1)/(5\times1.2 A^{1/3}\,{\rm fm})\). Also report the fixed liquid-drop difference. These controls take microseconds; microscopic NCSM is not the only alternative. Two pairs warrant a pilot result, not a chart claim. Budget: 2–4 development days, stop at 4 wall-hours/pair on cake or tosh; the existing 1,975-s M04 replay is a cost anchor, not a timing for this extension.

### 3. \(F_{\rm ch}(q)/F_{\rm ch}(0)\) on `nuc-1-2` and `nuc-2-1`

Extract the normalized correlated-Gaussian ground vector `c_gs` from M03 543–574, 888–954. Fold its intrinsic one-body densities with the forward nucleon electric form factors (NG 580–590):
\[
 F(q)= Z^{-1}\sum_i G_E^i(q^2)\langle j_0(qs|\mathbf r_i-\mathbf R_{\rm cm}|)\rangle .
\]
**Ours:** impulse approximation, no exchange charge, \(s=\sqrt{1-\langle\Lambda\rangle}\) extending M03’s *radius* convention to finite \(q\); use M01 507–579 with induced proton weights and `dressed=False` to preserve M03’s bare-plus-Foldy slopes. Never use M01’s inverse-radius target. Evaluate Gaussian matrix elements by Fourier transformation before angular averaging.

First gate: \(F(0)=1\) within \(10^{-6}\) and \(-6\,dF/dq^2|_0\) reproduces each M03 radius squared within 0.5%. Then use **all separated experimental charge-form-factor points** in \(1\le q\le2.5\ {\rm fm}^{-1}\), not fitted curve samples. Start with [Amroun et al., October 1994](https://doi.org/10.1016/0375-9474(94)90925-3); I verified the publication, not the point tables. Require ≥3 points per nucleus, mean absolute error in normalized \(|F|\) <0.05 on **each**, and improvement on the instantaneous Gaussian \(\exp(-q^2r_{\rm M03}^2/6)\) on each. Otherwise stop. Compare published few-body calculations where available; no benchmarked speed claim. Budget: 2–3 days; cap the two solves and operator checks at 2 hours on tosh.

### What not to rebuild

- **Hydrogenic 1s:** retain as Dirac pipeline control. **He-like:** defer. Counting `atomic/ionization_energies.csv` gives **108 theoretical, one measured** He-sequence IE in ASD v5.12; the sole measurement is neutral He, already discussed in CS 4044–4064. That file cannot validate an experimental isoelectronic extrapolation.
- **Alpha-bond:** retain light binding as a baseline; abandon heavy extrapolation and unconditional FCC radii. Calculator 1 bypasses, does not cure, the radius defect.
- **Alpha-gas:** finish only the already running one-parameter three-α test fixed on ¹²C ground energy. Require converged threshold-relative resonances and the correct positive sign for the preregistered Ne/Mg candidates; neither a fitted carbon energy nor switching level assignments is a rescue.
- **Cluster-rotor:** abandon first-\(2^+\) rigid energies (0/16 held-out hits or near hits). Calculator 1 changes both the observable and the size input.
- **Odd-block moment:** abandon the universal \(Z/A\) hub. The recorded failure is **0/271 closer than free Schmidt**, not 271 wrong signs: the residual CSV gives **109/271 signs correct** on that branch.
- **Block-bond v1 and v2:** retire both. Neither more contact fits nor a hard α core alone addresses neutron-excess overbinding; even uncollapsed v2 lattice states have 270.6 MeV RMS error.

**Question that changes the order:** #106: *Can you supply the executable spectator-dressed block energy functional, with the immersion response separated from pair and many-body terms, valid through bulk coordination?* Test it first on frozen light-to-dense configurations, not by refitting masses.

**Chart-wide objection:** NG 1355–1368 gives recursion identities conditional on unknown anchor energies and core operators, not a unique function of \((Z,N)\). Better minimization of the supplied approximation makes masses worse. This is evidence against present calculability, not an impossibility theorem. I would reverse the decision for a fixed, mass-independent implementation that gives path-independent anchor energies, stable bulk density without stacking, and beats the fixed liquid drop on a **newly sequestered** mass region and its separation energies without nucleus-specific choices.

VERDICT: PROPOSAL
