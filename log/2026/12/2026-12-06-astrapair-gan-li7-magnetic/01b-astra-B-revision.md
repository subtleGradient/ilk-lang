<!-- openai/gpt-6.2-astra#high · revise · ses_db2709337ffea4sdwkbBCEJgk7 · 79 s -->

**Objection ledger**

- **E2 evidence — conceded and fixed.** The blank mixing-ratio field is not the end of the audit. Published widths establish the scale of the E2 contribution, and an upward excitation strength provides a provenance lead. Neither supplies an independently verified M1 photon fraction.
- **Hamiltonian calibration — conceded and fixed.** The audit below distinguishes the energy and scattering data used for the wavefunctions from the magnetic moments used for the current.
- **Table IX cross-check — conceded and fixed.** Rounding of the printed amplitude accounts for the printed width. They are not independent Monte Carlo observations.
- **Timing of thresholds — conceded.** The 7.3 fs tolerance and \(>2\) fs paired advantage remain unchanged for replay. Neither was demonstrably chosen blind, and neither awards a pass today.

**Revised plan: report the M1 photon partial width; leave the total-half-life ranking unresolved.**

**Target and decision rule.** Freeze one target: the **73(2) fs total level half-life** of the first \(1/2^-\) state of stable ⁷Li. The [ENSDF adopted evaluation](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds) is Hu, Tilley, Kelley, Godwin et al., *Nucl. Phys. A* **708** (2002), cutoff 23-Aug-2001. The quoted CSV in [`levels.7li.e1`](../../../../nuclear/data/refs.toml) contains the half-life; the structured `value` is the excitation energy. Use **477.595 keV** for the photon in every row: ENSDF derives it from the \(477.612(3)\) keV level difference with recoil already applied. Do not apply recoil twice or count the energy as a prediction.

For a later total-half-life replay, follow the [working decisions](../../../../nuclear/working-decisions.md). For residual \(d=T_{\rm predicted,total}-T_{\rm adopted}\), pass if \(|d|+U\le7.3\) fs, miss if \(|d|-U>7.3\) fs, otherwise unresolved. \(U\) is twice the joint standard uncertainty plus justified absolute bounds, without double counting. Credit the substitution only if it passes **and** the lower joint bound on \(|d_{\rm free}|-|d_{\rm circular}|\) exceeds 2 fs. Propagate the same target, photon energy and branch information through both rows. Do not infer a correction from 73 fs or score a strength derived from it. This is an exposed replay: [V3.4, line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) already compares a 107.1 fs **mean life** to experiment.

**Controlled calculation.** [Module 04 at `d2bda8d`, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) gives \(B_\downarrow(M1)/\mu_N^2=(2m-3/7)^2/(2\pi)\). Change only \(m=\mu_p/\mu_N\): lines 65–66 give **2.9814** for the as-written circular moment and **2.79284734** for the free control. Neither eigenvectors nor calculated energies enter. Lines 3144–3151 rewrite the circular moment as \(m_{\rm free}+(m_{\rm circular}-m_{\rm free})\); that identity is not an exchange-current calculation.

```sh
python3 -c 'import math as m
k=4*m.pi/(9*137.035999084)*.477595**3/938.272088**2
for b in [(2*p-3/7)**2/(2*m.pi) for p in (2.9814,2.79284734)]+[3.13**2/2]:
 g=k*b  # MeV
 print(b, 1e9*g, m.log(2)*6.582119569e-22*1e15/g)'
```

| Input | \(B_\downarrow(M1)/\mu_N^2\) | \(\Gamma_{\gamma M1}\) (meV) | \(T_{1/2,\gamma M1}\) (fs) |
|---|---:|---:|---:|
| Circular moment | 4.87455 | 6.14595 | 74.23 |
| Free moment | 4.23287 | 5.33691 | 85.49 |
| Published GFMC + chiral current | 4.89845 | 6.17608 | 73.87 |

The circular substitution **increases the partial width by 15.16% and shortens the partial half-life by 13.16%**. Check the unrounded width ratio against the strength ratio, and the half-life ratio against its inverse, to \(10^{-12}\) relative. The shared energy uncertainty contributes \(3u_E/E\simeq1.9\times10^{-5}\) fractionally to each width and cancels in the ratio. The moment literals define the prescriptions, not statistical estimates of model accuracy. Budget: one CPU process, expected under one CPU-second for scalar arithmetic including startup; not a measured audit time. The circular moment is precomputed and the GFMC amplitude is a lookup. No solver or GPU.

**Many-body comparator.** [Pastore et al., v2, 28-Feb-2013, §IV.B, Table IX](https://ar5iv.labs.arxiv.org/html/1212.3375#S4.T9) supplies the **downward** \(1/2^-\to3/2^-\) reduced amplitude: impulse approximation \(2.66(1)\), beyond-impulse contribution \(0.47(1)\), total \(3.13(2)\,\mu_N\). Square the total and divide by \(2J_i+1=2\); do not reverse the transition. The printing interval 3.125–3.135 maps to 6.156–6.196 meV, consistent with the paper’s calculated 6.19 meV. Its displayed Eq. (26), read literally with coefficient 0.890 and the stated units, gives 61.8 meV instead. Use the amplitude and the common conversion, not that coefficient. The amplitude’s statistical error propagates to about 0.94 fs; it does not bound current or Hamiltonian errors.

[​Carlson et al., *Rev. Mod. Phys.* **87** (2015), §II](https://ar5iv.labs.arxiv.org/html/1412.3081#S2) document AV18 fits to two-nucleon data and deuteron binding, and four IL7 parameters fitted to about 20 energies through \(A=10\). Separately, Pastore §III.A uses current model III at 600 MeV: the deuteron and isoscalar trinucleon moments constrain the isoscalar terms; Δ saturation and the isovector trinucleon moment constrain the isovector terms. Thermal \(np\) capture was an alternative constraint, not the model-III fit. Model selection also examined moments for \(A>3\). The ⁷Li transition width is not a stated fit observable. Admit this as a calibrated transition amplitude at known energy, not an independent spectrum calculation.

**Why stop at the partial width.** ENSDF lists only the ground-state line, **M1(+E2)**. For ground-state branch fraction \(b\), photon-width ratio \(\delta^2=\Gamma_{\gamma E2}/\Gamma_{\gamma M1}\), and mixed conversion coefficient \(\alpha_{\rm mix}\), the M1 photon fraction is \(f=b/[(1+\delta^2)(1+\alpha_{\rm mix})]\); hence \(T_{\rm total}=fT_{1/2,\gamma M1}\). One listed line does not establish \(f=1\).

Pastore Tables IX–X give experimental-column widths of \(6.30(31)\times10^{-3}\) eV (M1) and \(3.30(21)\times10^{-7}\) eV (E2). Their ratio, \(5.24\times10^{-5}\), suggests an E2-only shift of about **0.004 fs**, not a certified correction. The [2002 TUNL evaluation](https://nucldata.tunl.duke.edu/nucldata/HTML/A=7/07Li_2002.shtml) attributes \(B_\uparrow(E2)=8.3(5)\ e^2{\rm fm}^4\) to 1985WE08; spin averaging gives \(B_\downarrow=2B_\uparrow\). The primary extraction and an applicable internal-conversion coefficient remain unchecked. At a common \(f=0.91409\) the two prescriptions tie in absolute error at the central target; below it the free control is closer. That is a sensitivity check, **not** evidence for a missing branch. Without independent bounds on \(f\), award no total-half-life win. No refit, alternate moment, or alternate line.

**Next: yes, Module 00 quadrupole provenance only.** Use the [inventory’s Module 00 check](../../../../nuclear/exploration/lead-inventory.md): does the normalized S/D integral after fitting \(G_S\) to binding energy round to the V3.4 bare claim of \(+0.2858\ {\rm fm}^2\)? Report a mismatch and stop; a match establishes source consistency only. Include channel-bank construction and repeated banded solves in any replay budget. Do not substitute Module 01’s quadrupole-fitted output or build new infrastructure.

VERDICT: REVISED
