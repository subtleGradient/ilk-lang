<!-- openai/gpt-6.2-astra#high · revise · ses_db2709371ffeXt8JIEaX42cAsn · 88 s -->

### Objection ledger

- **Deuteron rerun — conceded and removed.** The recorded Module 00 output already answers the four-decimal rounding question. Module 01 prints the manuscript value from a different, quadrupole-calibrated calculation.
- **Decay corrections — conceded and fixed.** The ENSDF CSV blanks do not mean conversion and E2 are unmeasured. The conversion estimate is small; the E2 sources imply materially different corrections unless their conventions are reconciled.
- **Threshold exposure — conceded.** The 8 fs tolerance and 4 fs advantage rule are retrospective. Replaying them cannot earn prospective accuracy credit. The 15.16% figure describes a **width change**, not an accuracy gain.

### Revised screen contract

**Target:** the **total level half-life**, 73(2) fs, of stable ⁷Li’s first excited \(1/2^-\) state, with a \(3/2^-\) ground state. Freeze [ENSDF Adopted Levels, Gammas](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds), Hu, Tilley, Kelley, Godwin et al., *Nucl. Phys. A* **708** (2002), cutoff 23-Aug-2001. The quoted CSV in [`levels.7li.e1`](../../../../nuclear/data/refs.toml) contains the half-life; its structured numerical value is the **excitation energy**, 477.612(3) keV. Use ENSDF’s **477.595 keV photon energy** for every row. It already includes recoil.

**Intervention and control:** [Module 04 at `d2bda8d`, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) uses the circular proton moment \(m=\mu_p/\mu_N=2.9814\), orbital factor \(3/7\), and rounded experimental energy 0.47761 MeV. With the common photon-energy refinement above, change **only** \(m\) to the [CODATA 2022 free value](https://physics.nist.gov/cgi-bin/cuu/Value?mupsmun), 2.79284734463(82). Do not fit either input. Do not substitute the ovalized moment. Lines 3144–3151 write \(m_{\rm emp}+(m_{\rm mod}-m_{\rm emp})\): for Li this returns the original amplitude, not a calculated exchange current.

**Decision and stop rule:** use the [working decisions](../../../../nuclear/working-decisions.md) only if a defensible conversion to total half-life exists. For \(d=T_{\rm level}-T_{\rm obs}\), set \(U=2u(d)+\) justified absolute bounds without double counting. Pass if \(|d|+U\le8\) fs; miss if \(|d|-U>8\) fs; otherwise unresolved. Claim an advantage only if the circular row passes and the lower uncertainty bound on \(|d_{\rm free}|-|d_{\rm circ}|\) exceeds 4 fs, varying shared energy, target and decay corrections together. Unknown corrections block certification. [V3.4 line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) already compares the mean life with data. Retain these exposed thresholds; do not optimize them or count a lifetime-derived strength as another target.

Budget one scalar replay plus source inspection: **under one CPU-second expected for arithmetic**, one core, no GPU or eigensolver. Book both moment inputs and the published many-body amplitude as precomputed. Stop on a normalization discrepancy, miss or unresolved total; no new solver or replacement operator.

### Scalar replay and many-body check

With \(b=B_\downarrow(M1)/\mu_N^2=(2m-3/7)^2/(2\pi)\), use Module 04’s \(\Gamma_{\gamma M1}=(4\pi\alpha/9)E_\gamma^3 b/(m_pc^2)^2\) in MeV and \(T_{\gamma M1}=\hbar\ln2/\Gamma_{\gamma M1}\), **not** the mean life \(\hbar/\Gamma\). I checked the three rows with `python3 -c` using the module constants at lines 47–50.

| Input | Downward \(b\) | M1 photon width (meV) | M1 partial half-life (fs) |
|---|---:|---:|---:|
| Circular proton | 4.87455 | 6.14595 | 74.234 |
| Free proton, same operator | 4.23287 | 5.33691 | 85.487 |
| Published GFMC + chiral current | 4.89845 | 6.17608 | 73.872 |

**The moment substitution multiplies the partial width by 1.151593.** Energy and width normalization cancel in this ratio. The circular partial half-life is numerically closer to 73 fs; that alone does not test the total half-life, the spectrum, or any eigenvector. The energy uncertainty contributes about \(3(0.003)/477.595\) fractionally to each width; the free-moment uncertainty is negligible at this scale. The circular literal is fixed for replay, not a moment with a known physical error bar.

**Admit the third row as a table comparator, not another moment substitution.** [Pastore et al., PRC **87**, 035503, arXiv v2 (28-Feb-2013)](https://arxiv.org/html/1212.3375v2), Table IX, gives the **downward** ⁷Li \(1/2^-\to3/2^-\) reduced M1 amplitude: impulse \(2.66(1)\), current correction \(0.47(1)\), total \(3.13(2)\,\mu_N\). Replace the whole scalar strength by \(3.13^2/(2J_i+1)=3.13^2/2\). No extra \(3/(4\pi)\). The common conversion reproduces the authors’ **calculated** 6.19(8) meV within their quoted uncertainty; the literal 0.890 coefficient in arXiv HTML Eq. (26) would give a tenfold discrepancy. No normalization was fitted to experiment.

Section III.A uses AV18+IL7 GFMC wave functions with a hybrid N3LO current, model III, 600 MeV cutoff. The isoscalar electromagnetic constants were fixed to the deuteron moment and isoscalar trinucleon moment combination; the isovector contact to the isovector trinucleon combination, with isovector pion couplings constrained by \(\Delta\) saturation. Thermal \(np\) capture was a constraint in other parametrizations. Magnetic-moment tests informed model selection; this Li transition is not listed as a current fit datum. The amplitude uncertainty propagates to about 0.94 fs (Monte Carlo statistics only). Neither a full theory uncertainty nor a fresh many-body solve is claimed.

### Why stop at the partial width?

ENSDF lists just the ground-state line below breakup, **M1(+E2)**. With \(f\) the fraction of *level decays* via that transition, \(r=\Gamma_{\gamma E2}/\Gamma_{\gamma M1}\), and \(\alpha_T\) the mixed-line conversion coefficient,
\[
T_{\rm level}=T_{\gamma M1}\frac{f}{(1+r)(1+\alpha_T)}.
\]
A single final level does not imply a pure M1 photon.

- ENSDF’s Additional Gamma Data gives \(B(E2)=19.7(1.2)\) W.u. Pastore Tables X and IX quote experimental widths \(3.30(21)\times10^{-7}\) eV and \(6.30(31)\times10^{-3}\) eV. Their central ratio is \(5.24\times10^{-5}\), an E2 shift of about **0.004 fs** for the circular row. This is a size check, not independent lifetime evidence.
- The [DDEP ⁷Be daughter-transition table, §2.2](https://www.lnhb.fr/nuclides/Be-7_tables.pdf) reports \(\alpha_T=0.00000073(11)\) and “M1+4%E2.” Conversion alone shifts 74 fs by about **0.000054 fs**. Its 10.44% intensity is per **parent** decay, not \(f\). The [January 2001 evaluation comments](https://www.lnhb.fr/nuclides/Be-7_com.pdf) trace conversion and mixing to Kriester (1964). I did not verify the primary paper’s interpretation or uncertainty for “4%E2.” **If** it denotes a 4% photon intensity fraction, the E2 shift is **2.97 fs**; it is not justified to set an amplitude ratio to 0.04 or to use 4% as a bound.

Do not choose between those readings by which improves agreement. **Report the partial widths; leave total-half-life accuracy and superiority unresolved.**

### Next decision: close the deuteron provenance check from receipts

No rerun. The [Module 00 output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) gives **+0.0098 fm²** for its binding-energy-fitted S/D state. The [cake receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.receipt.txt) records exit 0 and 19 s wall time; the [revision comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) confirms unchanged scripts. At the manuscript’s four decimal places this run **does not** reproduce V3.4 line 861’s +0.2858. The [Module 01 output, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) does print **+0.2858**, labeled “Calibrated A=2”; its line 1204 explicitly subtracts 0.2859 in the fit residual. That settles the reproducibility and calibration distinction, not how the manuscript’s author selected the number. Stop there.

VERDICT: REVISED
