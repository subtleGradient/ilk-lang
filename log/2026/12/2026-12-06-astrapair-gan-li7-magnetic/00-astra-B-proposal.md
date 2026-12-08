<!-- openai/gpt-6.2-astra#high · propose · ses_db2744e95ffeKwdfO3frWzwqS2 · 109 s -->

**Decision: run the moment substitution as a conditional M1-width screen; do not certify a total half-life.** At fixed photon energy and orbital factor, the circular moment increases the predicted M1 strength by **15.16%** and shortens the M1 partial half-life by **13.16%** relative to the free-proton control. That is a testable consequence of changing one input. It is not evidence that the model calculated the level spacing, the nuclear wavefunctions, or an exchange current.

**Freeze the comparison.** The one experimental target is the **total level half-life, \(73(2)\) fs**, for \(^{7}\mathrm{Li}(1/2^-_1)\to{}^{7}\mathrm{Li}(3/2^-_{\rm gs})\). It is in the quoted CSV, not the structured `value`, of [`levels.7li.e1`](nuclear/data/refs.toml). The [ENSDF adopted dataset](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds) is Hu, Tilley, Kelley, Godwin et al., literature cutoff 23-Aug-2001, published 2002. Use its **477.595 keV photon** for every row: this is derived from the measured \(477.612(3)\) keV excitation with recoil applied, not a second independent measurement. Do not subtract recoil again. Module 04 uses 0.47761 MeV; using the adopted photon instead changes the width by less than 0.01%.

For a future comparison to the *total*, freeze an exploratory usefulness tolerance of **7.3 fs** (10% of the adopted central value) and require at least **2 fs** improvement in absolute error over the free-moment control. These are decision thresholds, not experimental errors. This is already exposed: [V3.4, line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) compares its 107.1 fs **mean life** with experiment, and the many-body paper prints experimental widths. Neither choosing this line nor setting a threshold now earns blind credit.

**Cheapest check and results.** Read the literals and evaluate them without importing [Module 04, revision `d2bda8d`](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173). Lines 65–66 supply \(m=\mu_p/\mu_N=2.9814\) (circular) and \(2.79284734\) (free; agrees at the printed precision with [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?mupsmun)). Hold \(g_l=3/7\) fixed. Lines 3144–3151 substitute \(m_{\rm emp}+(m_{\rm mod}-m_{\rm emp})\), identically \(m_{\rm mod}\); do not count that as a fourth method.

| Input | \(B_\downarrow(M1)/\mu_N^2\) | \(\Gamma_{\gamma M1}\) (meV) | \(T_{1/2,\gamma M1}\) (fs) |
|---|---:|---:|---:|
| Circular proton | 4.87455 | 6.14595 | 74.23 |
| Free proton, otherwise identical | 4.23287 | 5.33691 | 85.49 |
| Published GFMC + chiral current | 4.89845 | 6.17608 | 73.87 |

Reproduce the central values with this scalar command; MeV to **milli**electronvolts is a factor of \(10^9\).

```sh
python3 -c 'import math as m
k=4*m.pi/(9*137.035999084)*.477595**3/938.272088**2
for b in [(2*p-3/7)**2/(2*m.pi) for p in (2.9814,2.79284734)]+[3.13**2/2]:
 print(b, 1e9*k*b, m.log(2)*6.582119569e-22*1e15/(k*b))'
```

Check that the two scalar widths have the strength ratio and their half-lives its inverse, to \(10^{-12}\) relative before rounding. Budget: one CPU process, expected under one CPU-second including startup, no GPU or eigensolve; not a timing measurement. Charge the circular moment as precomputed input and GFMC as a table lookup, not as equal-cost derivations.

**Many-body audit: admit the amplitude, not the experimental column.** [Pastore et al., PRC 87, 035503; arXiv v2, 28-Feb-2013](https://arxiv.org/abs/1212.3375v2), [§IV.B, Table IX](https://ar5iv.labs.arxiv.org/html/1212.3375#S4.T9), explicitly gives the **downward** \(^{7}\mathrm{Li}\) row: IA \(2.66(1)\), beyond-IA \(0.47(1)\), total \(3.13(2)\) nuclear magnetons. These are amplitudes, not strengths. Square the total and divide by \(2J_i+1=2\); no detailed-balance reversal or extra angular factor. The common conversion reproduces their calculated \(6.19(8)\) meV within rounding/statistics. There is a useful trap: literal Eq. (26) in the v2 rendering, \(0.890(E/\hbar c)^3B\), gives **61.8** meV with the stated units, inconsistent with Table IX. The common prescription corresponds to **0.08893** in those units. Use the tabulated amplitude and check against the tabulated width; do not silently propagate that factor of ten.

The calculation uses AV18+IL7 wavefunctions and a chiral current through N3LO. Section III.A identifies **model III, cutoff 600 MeV**: the isoscalar electromagnetic constants use the deuteron moment and isoscalar trinucleon moment; the isovector sector uses Δ saturation and the isovector trinucleon moment. Thermal \(np\) capture was an alternative constraint, not the model-III fit. Model selection also examined magnetic moments beyond \(A=3\). The Li transition width is not among the stated current-fit observables. This is a calibrated many-body transfer calculation at experimental energy, not parameter-free spectroscopy. Its amplitude error gives about **0.94 fs statistical** uncertainty in the partial half-life, not a bound on Hamiltonian or current error.

**Stop rule.** ENSDF lists only the ground-state line, marked **M1(+E2)**; the [gamma record](https://nds.iaea.org/relnsd/v1/data?fields=gammas&nuclides=7li) supplies neither mixing ratio nor total conversion coefficient. A sole listed line is not a measured unit *M1 photon* fraction. If \(b\) is the total branch fraction to ground, \(\delta^2=\Gamma_{\gamma E2}/\Gamma_{\gamma M1}\), and \(\alpha_{\rm mix}\) is its conversion-to-photon ratio, then \(T_{\rm total}=T_{\gamma M1}\,b/[(1+\delta^2)(1+\alpha_{\rm mix})]\). Being below pair threshold does not forbid conversion electrons. Do not infer corrections from the target or score the adopted strengths as independent measurements.

Absent independent bounds, **stop at the table**: 74.23 fs is numerically nearer 73 fs than 85.49 fs, but that is not a certified improvement for the total. If bounds become available, propagate them jointly, including the shared energy (\(3u_E/E\simeq1.9\times10^{-5}\)), the 2 fs target error, and applicable numerical/statistical uncertainties. For residual \(d\), use the [working decision](nuclear/working-decisions.md): pass if \(|d|+U\le7.3\) fs, miss if \(|d|-U>7.3\) fs, else unresolved; \(U\) is twice joint standard uncertainty plus justified absolute bounds. Require the **lower** joint bound on \(|d_{\rm free}|-|d_{\rm circular}|\) to exceed 2 fs. Unknown corrections block certification, not the algebraic sensitivity result. No refit, ovalized replacement, or alternate line on a miss.

**Next: yes to deuteron quadrupole provenance only.** Ask whether Module 00’s normalized S/D integral (lines 396–420), after fitting \(G_S\) to binding energy, rounds to the claimed bare **+0.2858 fm²**. Stop on mismatch and report it. Do not substitute Module 01’s explicitly quadrupole-fitted result (line 1204), or budget just the final quadrature while ignoring bank construction and repeated banded solves. No new solver or expanded survey.

VERDICT: PROPOSAL
