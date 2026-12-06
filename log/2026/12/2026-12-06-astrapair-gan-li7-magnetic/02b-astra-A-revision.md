<!-- openai/gpt-6.2-astra#high · revise · ses_db26de191ffePjsRbO7VtnivL1 · 75 s -->

### Objection ledger

- **Direction of substitution — fixed.** The intervention is circular → free. The relevant ratio is \(\Gamma_{\rm free}/\Gamma_{\rm circ}=0.868362\), not its reciprocal.
- **Total-half-life ranking — conceded.** A common E2 correction preserves the width ratio but need not preserve which half-life is closer to the target. The sensitivity check below shows the distinction.
- **Many-body calibration — fixed.** The trinucleon current fits used hyperspherical-harmonics AV18+UIX wave functions; the ⁷Li transition used GFMC AV18+IL7 wave functions.
- **Cost, exposure and next step — retained.** The CPU estimate is for scalar arithmetic only. The thresholds are retrospective. Existing deuteron receipts settle the claim at its printed precision.

### Frozen screen contract

**Target and inputs.** Use one target: the **total level half-life, 73(2) fs**, of stable ⁷Li’s first excited \(1/2^-\) state decaying to the \(3/2^-\) ground state. Freeze [ENSDF Adopted Levels, Gammas](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds), Hu, Tilley, Kelley, Godwin et al., *Nucl. Phys. A* **708** (2002), cutoff 23-Aug-2001. The quoted CSV in [`levels.7li.e1`](../../../../nuclear/data/refs.toml) contains the half-life; its structured value is the **excitation energy**, 477.612(3) keV. Use ENSDF’s **477.595 keV photon energy** in every width. It is derived from the level difference with recoil already applied.

[Module 04 at `d2bda8d`, lines 65–66 and 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) uses the circular moment \(m=\mu_p/\mu_N=2.9814\), orbital factor \(3/7\), and rounded experimental energy 0.47761 MeV. After the common photon-energy refinement, change **only** \(m\) to the [CODATA 2022 free value](https://physics.nist.gov/cgi-bin/cuu/Value?mupsmun), 2.79284734463(82). Fit nothing. Do not substitute the ovalized moment. Module 04 lines 3144–3151 use \(m_{\rm emp}+(m_{\rm mod}-m_{\rm emp})\); for Li this returns the original moment, not an independently calculated exchange current.

**Decision, exposure and budget.** Apply the [working decision rule](../../../../nuclear/working-decisions.md) only to a defensible total half-life. For residual \(d=T_{\rm level}-T_{\rm obs}\), let \(U=2u(d)+\) justified absolute bounds without double counting. Pass if \(|d|+U\le8\) fs; miss if \(|d|-U>8\) fs; otherwise unresolved. Claim a circular-moment advantage only if it passes and the lower uncertainty bound on \(|d_{\rm free}|-|d_{\rm circ}|\) exceeds 4 fs, varying shared inputs together. An unknown decay correction blocks certification. Both thresholds are exposed: [V3.4 line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) already compares the mean life with data. Do not retune thresholds or score a lifetime-derived strength as a second observation.

Budget three scalar evaluations, **under one CPU-second expected** on one core. This excludes source inspection and the original cost of producing the supplied moments and published amplitude. Stop on a normalization failure, miss or unresolved total. No eigensolver, new operator or solver infrastructure.

### Conditional M1 result

Use \(b=B_\downarrow(M1)/\mu_N^2=(2m-3/7)^2/(2\pi)\) for the two moment rows. For all three rows use Module 04’s constants and width law,
\[
\Gamma_{\gamma M1}=\frac{4\pi\alpha}{9}\frac{E_\gamma^3}{(m_pc^2)^2}\,b,\qquad
T_{\gamma M1}=\frac{\hbar\ln2}{\Gamma_{\gamma M1}}.
\]
The factor \(\ln2\) converts mean life to half-life. A `python3 -c` replay gives:

| Input | Downward \(b\) | M1 photon width (meV) | M1 partial half-life (fs) |
|---|---:|---:|---:|
| Circular proton | 4.87455 | 6.14595 | 74.234 |
| Free proton, same operator | 4.23287 | 5.33691 | 85.487 |
| Published GFMC + chiral current | 4.89845 | 6.17608 | 73.872 |

**Replacing the circular moment with the free moment lowers the M1 width by 13.16% and lengthens the M1 partial half-life by 11.253 fs.** The energy and width normalization cancel in the ratio. This measures sensitivity to the proton moment at fixed orbital factor, not accuracy of a spectrum or eigenvector. The level-energy uncertainty contributes about \(3(0.003)/477.595\) fractionally to each width. Free-moment uncertainty is negligible here; the circular literal is fixed for replay, not assigned a physical error bar.

**Many-body comparator.** [Pastore et al., PRC **87**, 035503, arXiv v2 (28-Feb-2013), Table IX](https://arxiv.org/html/1212.3375v2#S4.T9) supplies the **downward** \(1/2^-\to3/2^-\) reduced M1 amplitude: impulse \(2.66(1)\), beyond-impulse correction \(0.47(1)\), total \(3.13(2)\,\mu_N\). Replace the entire scalar strength by \(3.13^2/(2J_i+1)=3.13^2/2\), with no extra \(3/(4\pi)\). The resulting 6.176 meV agrees with the authors’ **calculated** 6.19(8) meV within their quoted uncertainty; the literal coefficient in HTML Eq. (26) gives ten times that width. This checks normalization against their calculation, not against experiment. The amplitude error contributes about 0.94 fs to the partial half-life, Monte Carlo statistics only.

[Section III.A](https://arxiv.org/html/1212.3375v2#S3.SS1) identifies a hybrid N3LO current, model III, cutoff 600 MeV. The isoscalar electromagnetic constants used the deuteron moment and isoscalar trinucleon moment combination; the isovector contact used the isovector trinucleon combination, with isovector pion couplings constrained by \(\Delta\) saturation. Thermal \(np\) capture constrained *other* parametrizations. The trinucleon fits used hyperspherical-harmonics AV18+UIX wave functions. Magnetic-moment tests informed model selection; the ⁷Li transition is not listed as a current fit datum. The third row is a **table lookup** from the AV18+IL7 GFMC transition calculation, neither a fresh solve nor a parameter-free spectrum prediction.

### Why the total remains unresolved

ENSDF lists one ground-state line below breakup, **M1(+E2)**. With \(f\) the fraction of level decays via that transition, \(r=\Gamma_{\gamma E2}/\Gamma_{\gamma M1}\), and \(\alpha_T\) the mixed-line conversion coefficient,
\[
T_{\rm level}=T_{\gamma M1}\frac{f}{(1+r)(1+\alpha_T)}.
\]
One final level does not imply a pure M1 photon. ENSDF gives \(B(E2)=19.7(1.2)\) W.u.; the experimental E2 and M1 widths quoted in Pastore Tables X and IX imply \(r\simeq5.24\times10^{-5}\). The [DDEP ⁷Be daughter-transition table, §2.2](https://www.lnhb.fr/nuclides/Be-7_tables.pdf) gives \(\alpha_T=0.00000073(11)\) and “M1+4%E2.” Conversion alone shifts the circular result by about 0.000054 fs. The 10.44% intensity is per **parent** decay, not \(f\). The [January 2001 evaluation comments](https://www.lnhb.fr/nuclides/Be-7_com.pdf) trace mixing to Kriester (1964); the primary convention and uncertainty for “4%E2” remain unverified.

For sensitivity only, take \(T_{\rm obs}=77\) fs, \(f=1\), and neglect conversion. The circular row’s absolute-error advantage is **5.72 fs** for pure M1 but **−0.67 fs** if “4%E2” means a 4% photon intensity fraction, multiplying both half-lives by 0.96. Neither scenario is a bound. **Report the partial widths; do not rank total-half-life accuracy.**

**Next decision: close the deuteron provenance check without a rerun.** [Module 00 output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) gives **+0.0098 fm²** from its binding-energy-fitted S/D state. The [receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.receipt.txt) records exit 0; the [revision comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) confirms unchanged scripts. This does not reproduce V3.4 line 861’s +0.2858 at the claimed precision. [Module 01 output, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) does print **+0.2858**, labeled “Calibrated A=2,” with 0.2859 in its quadrupole fit residual. That distinguishes the two calculations without inferring how the manuscript’s author selected the number. Stop there.

VERDICT: REVISED
