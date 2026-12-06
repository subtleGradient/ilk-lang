# GAN result: ⁷Li magnetic strength: what is learned by changing only the proton moment?

Sides: A = openai/gpt-6.2-astra, B = openai/gpt-6.2-astra (effort high). Rounds: 3; plans converged; final audit by astra-B: no blocking objections.

**Freeze the ⁷Li screen at the M1 photon partial width.** Replacing Module 04’s circular proton moment with the empirical free moment, with everything else fixed, lowers the width from **6.14595 to 5.33691 meV (−13.16%)** and lengthens the M1 partial half-life by **11.253 fs**. That establishes sensitivity to one magnetic-operator input. It does not establish which moment better predicts the total level half-life.

### Frozen comparison

- **Target and energy.** Use one observation: the **73(2) fs total half-life** of stable ⁷Li’s first \(1/2^-\) level, whose sole listed transition is to the \(3/2^-\) ground state. Freeze [ENSDF Adopted Levels, Gammas](../../../../nuclear/cases/li7-magnetic/refs/adopted-target.md), Hu, Tilley, Kelley, Godwin et al., *Nucl. Phys. A* **708** (2002), cutoff 23-Aug-2001, header `200302`. In [`levels.7li.e1`](../../../../nuclear/data/refs.toml), the quoted CSV contains the half-life; the structured value is the **477.612(3) keV excitation energy**. Use the adopted **477.595 keV photon energy** for every width. It is derived from that measured level spacing with recoil already applied. Do not switch to the separate EC dataset’s direct photon measurement, 477.6035(20) keV, or borrow its uncertainty.
- **Intervention and control.** [Module 04, revision `d2bda8d`, lines 65–66 and 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) supplies the circular moment \(m=\mu_p/\mu_N=2.9814\), not the ovalized value. After replacing its rounded 0.47761 MeV with the common adopted photon energy, change **only** \(m\) to the [CODATA 2022 free value](https://physics.nist.gov/cgi-bin/cuu/Value?mupsmun), 2.79284734463(82). Keep the orbital factor \(3/7\); fit nothing. Lines 3144–3151 rewrite \(m_{\rm circ}\) as \(m_{\rm free}+(m_{\rm circ}-m_{\rm free})\). This is not a separate exchange-current calculation. Neither an eigenvector nor a predicted level spacing enters the pair.
- **Decision and stop rule.** Only score a defensible **total** half-life. For \(d=T_{\rm predicted,total}-T_{\rm adopted}\), use the [working decisions](../../../../nuclear/working-decisions.md): \(U=2u(d)\) plus justified absolute bounds, counted once. Pass if \(|d|+U\le7.3\) fs; miss if \(|d|-U>7.3\) fs; otherwise unresolved. Credit the circular moment over the free control only if it passes **and** the lower joint bound on \(|d_{\rm free}|-|d_{\rm circ}|\) exceeds 2 fs. Vary shared inputs together. Stop on failed normalization, a miss, or an unbounded decay correction; do not retune or score a lifetime-derived strength as a second target.
- **Exposure and budget.** This is retrospective: [V3.4, line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) already compares the model’s 107.1 fs **mean life** with experiment. Budget three scalar evaluations, one core, under one CPU-second expected, not timed. That excludes the literature audit and the original cost of producing the supplied inputs. No GPU, eigensolve or new infrastructure.

### Scalar result and normalization

For the moment pair, \(b=B_\downarrow(M1)/\mu_N^2=(2m-3/7)^2/(2\pi)\). For all rows use \(\Gamma_{\gamma M1}=(4\pi\alpha/9)E_\gamma^3 b/(m_pc^2)^2\) and \(T_{1/2,\gamma M1}=\hbar\ln2/\Gamma_{\gamma M1}\). The factor \(\ln2\) converts mean life to half-life. Reproduced with:

```sh
python3 -c 'import math as m
k=4*m.pi/(9*137.035999084)*.477595**3/938.272088**2
for b in [(2*p-3/7)**2/(2*m.pi) for p in (2.9814,2.79284734463)]+[3.13**2/2]:
 print(b,1e9*k*b,m.log(2)*6.582119569e-22*1e15/(k*b))'
```

| Input | Downward \(b\) | M1 photon width (meV) | M1 partial half-life (fs) |
|---|---:|---:|---:|
| Circular proton moment | 4.87455 | 6.14595 | 74.234 |
| Free proton moment, same operator | 4.23287 | 5.33691 | 85.487 |
| Published many-body amplitude | 4.89845 | 6.17608 | 73.872 |

Require the unrounded free/circular width ratio to equal the strength ratio (0.868362 rounded), and the half-life ratio its inverse, within \(10^{-12}\) relative. The level-energy uncertainty contributes about \(3u_E/E=1.9\times10^{-5}\) fractionally to each width and cancels in the ratio. Free-moment uncertainty is negligible here; fixing the circular literal for replay supplies no bound on model error.

**Admit the many-body amplitude as a table input.** [Pastore et al., arXiv:1212.3375v2, 28-Feb-2013, Table IX](https://arxiv.org/abs/1212.3375v2) lists the **downward** \(1/2^-\to3/2^-\) reduced M1 amplitude: impulse \(2.66(1)\), beyond-impulse \(0.47(1)\), total \(3.13(2)\,\mu_N\). Replace the entire scalar strength with \(3.13^2/(2J_i+1)=3.13^2/2\); no extra angular factor. As an absolute-unit check, 6.17608 meV agrees within uncertainty with the authors’ **calculated** 6.19(8) meV. Rounding can account for the difference. The literal coefficient in v2 Eq. (26) gives a tenfold discrepancy in its stated units; do not use it. The amplitude error propagates to about 0.94 fs, Monte Carlo statistics only.

The [calibration audit](../../../../nuclear/cases/li7-magnetic/refs/pastore-forward-input.md) distinguishes the AV18+IL7 GFMC transition wave functions from the AV18+UIX trinucleon wave functions used for the current fits. IL7 was fitted with AV18 to about 20 energies through \(A=10\). The model-III N3LO current at 600 MeV uses the deuteron and isoscalar trinucleon moments for isoscalar terms, and Δ saturation plus the isovector trinucleon moment for isovector terms. Thermal \(np\) capture constrained alternative parametrizations. Magnetic moments through \(A=8\) informed model selection. The ⁷Li transition half-life is not a stated fit datum. This is a calibrated comparator at known energy, not a fresh GFMC solve.

### Why the total is unresolved

One listed destination does not mean one photon multipole. For ground-state transition branch \(q\), photon-width ratio \(\delta^2=\Gamma_{\gamma E2}/\Gamma_{\gamma M1}\), and total conversion coefficient \(\alpha_T\),
\[
T_{\rm level}=T_{1/2,\gamma M1}\frac{q}{(1+\delta^2)(1+\alpha_T)}.
\]
The [transition records](../../../../nuclear/cases/li7-magnetic/refs/transition-inputs.md) say M1(+E2). The EC intensity 10.44(4) is per 100 **parent decays**, not \(q\). The measured \(\alpha_T=(7.3\pm1.1)\times10^{-7}\) shifts the circular result by only 0.000054 fs for conversion alone. But the tabulated \(\delta=0.20(20)\) was *inferred from that same measurement*: the two are not independent constraints. Its central value alone would shorten 74.234 fs by 2.86 fs at \(q=1\). In contrast, the 2002 TUNL experimental partial widths imply \(\delta^2\simeq5.2\times10^{-5}\).

The primary reductions and their dependencies have not been reconciled into a defensible joint bound here. Holding an E2 **fraction** fixed across rows would also differ from holding an absolute E2 **width** fixed while changing M1. Do not select either correction by agreement with 73 fs. **Report the partial widths; award no total-half-life win.**

**Deuteron decision: close the provenance check without a rerun.** [Module 00 output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) prints **+0.0098 fm²** for the binding-energy-fitted state, not V3.4 line 861’s **+0.2858 fm²**. Its [receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.receipt.txt) records exit 0, and the [revision comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) confirms unchanged scripts. [Module 01, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) does print +0.2858, explicitly **“Calibrated A=2”** against +0.2859. That settles the printed-precision test, not the author’s intent. No further solve is warranted.

### Open disagreements

The proposed total-half-life tolerance and required advantage were 8/4 fs versus 7.3/2 fs. Use **7.3 fs and strictly greater than 2 fs**: the former is an explicit 10% use tolerance, and the pair preserves the [original replay convention](00-astra-B-proposal.md). Neither choice is prospective or changes the partial-only conclusion. The physical E2 bound remains open; the decision not to invent one does not.

VERDICT: SYNTHESIS
