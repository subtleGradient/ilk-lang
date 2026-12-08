<!-- openai/gpt-6.2-astra#high · revise · ses_db26de158ffeECqhdAd0qk6gPr · 68 s -->

**Objection ledger**

- **Conversion and mixing — conceded and fixed.** The ⁷Be electron-capture dataset gives a measured conversion coefficient for the daughter transition. Its mixing ratio was *inferred from that coefficient*. The reason to withhold a total-half-life score is the uncertain M1 photon fraction, not the absence of conversion data.
- **Deuteron provenance — conceded and closed.** The existing Module 00 receipt and output settle the four-decimal rounding test. No new solve is warranted.
- **Photon energy — conceded and fixed.** Retain the adopted, recoil-adjusted 477.595 keV for every row. Distinguish it from the direct photon measurement; do not switch editions after seeing the comparison.

**Revised screen.** At fixed photon energy and orbital factor, substituting the circular proton moment for the empirical free moment **raises the M1 photon width by 15.16%**. This establishes sensitivity to the magnetic operator, not improved total-half-life accuracy or an independent spectrum prediction.

**Frozen target, control and stop rule.** Use one target: the **73(2) fs total half-life** of stable ⁷Li’s first \(1/2^-\) level, decaying to the \(3/2^-\) ground state. The [ENSDF adopted cards and edition record](../../../../nuclear/cases/li7-magnetic/refs/adopted-target.md) identify Hu, Tilley, Kelley, Godwin et al., *Nucl. Phys. A* **708** (2002), cutoff 23-Aug-2001, adopted header `200302`. In [the reference ledger](../../../../nuclear/data/refs.toml), `levels.7li.e1` quotes the half-life in the CSV; the structured `value` is the excitation energy. Use the adopted photon energy derived from the measured 477.612(3) keV level difference, **477.595 keV after recoil**. The EC card’s direct photon value, 477.6035(20) keV, would shorten the circular partial half-life by about 0.004 fs and leave the paired ratio unchanged. Neither photon energy needs another recoil correction.

Keep the existing 7.3 fs use tolerance and strict \(>2\) fs required advantage for replay. Under the [working decisions](../../../../nuclear/working-decisions.md), let \(d=T_{\rm predicted,total}-T_{\rm adopted}\), with \(U\) twice the joint standard uncertainty plus justified absolute bounds, counted once. Pass if \(|d|+U\le7.3\) fs; miss if \(|d|-U>7.3\) fs; otherwise unresolved. Credit the substitution only if it passes **and** the lower joint bound on \(|d_{\rm free}|-|d_{\rm circular}|\) exceeds 2 fs. Carry the same energy, target and decay corrections through both rows. If the M1 fraction lacks a defensible bound, **stop at partial widths**. No fit, second lifetime-derived strength target, alternate moment or branch selected by agreement. The thresholds are not blind: [V3.4, line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) already compares a 107.1 fs *mean life* to experiment.

**Scalar replay.** [Module 04 at `d2bda8d`, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) gives \(B_\downarrow(M1)/\mu_N^2=(2m-3/7)^2/(2\pi)\). Change only \(m=\mu_p/\mu_N\): 2.79284734 (free control) to 2.9814 (as-written circular, not ovalized). Lines 3144–3151 rewrite the same moment as \(m_{\rm free}+(m_{\rm circular}-m_{\rm free})\); this is not an exchange-current calculation. No eigenvector or calculated level spacing enters.

```sh
python3 -c 'import math as m
k=4*m.pi/(9*137.035999084)*.477595**3/938.272088**2
for b in [(2*p-3/7)**2/(2*m.pi) for p in (2.79284734,2.9814)]+[3.13**2/2]:
 g=k*b  # MeV
 print(b, g*1e9, m.log(2)*6.582119569e-22*1e15/g)'
```

| Input | \(B_\downarrow/\mu_N^2\) | \(\Gamma_{\gamma M1}\) (meV) | \(T_{1/2,\gamma M1}=\hbar\ln2/\Gamma_{\gamma M1}\) (fs) |
|---|---:|---:|---:|
| Free moment | 4.23287 | 5.33691 | 85.487 |
| Circular moment | 4.87455 | 6.14595 | 74.234 |
| Published many-body amplitude | 4.89845 | 6.17608 | 73.872 |

I reproduced the three rows with `python3 -c`. Reject a replay if the unrounded paired width ratio differs from the strength ratio, or the half-life ratio from its inverse, by more than \(10^{-12}\) relative. The 13.16% shorter circular partial half-life is the inverse-width effect. The propagated level-energy uncertainty contributes about \(3u_E/E=1.9\times10^{-5}\) fractionally and cancels in the ratio. Moment literals define the prescriptions; their digits do not bound model error. Budget: one process, expected under one CPU-second for arithmetic including startup, not a measured runtime. Charge the circular moment as precomputed and the many-body amplitude as a lookup; run neither solver.

**Many-body admission.** [Pastore et al., v2, 28-Feb-2013](https://arxiv.org/abs/1212.3375v2), [Table IX transcription and calibration audit](../../../../nuclear/cases/li7-magnetic/refs/pastore-forward-input.md): the **downward** reduced M1 amplitude in \(\mu_N\) is \(2.66(1)\) impulse plus \(0.47(1)\) beyond impulse, reported total \(3.13(2)\). Square the *total* and divide by \(2J_i+1=2\). The amplitude’s printing interval accounts for the difference from the paper’s 6.19(8) meV calculated width; that width is not independent evidence. Use the common conversion above, not the discrepant printed coefficient 0.890 in Eq. (26). The reported Monte Carlo error propagates to about 0.94 fs, not a Hamiltonian or current systematic bound.

AV18 uses two-nucleon data and deuteron binding; four IL7 parameters were fitted to about 20 nuclear energies through \(A=10\) ([Carlson et al., 2015, §II](https://arxiv.org/abs/1412.3081)). Pastore’s model-III current at 600 MeV uses deuteron and isoscalar trinucleon moments for isoscalar terms, Δ saturation and the isovector trinucleon moment for isovector terms. Thermal \(np\) capture constrained an alternative parametrization. Model selection examined magnetic moments through \(A=8\). The ⁷Li transition half-life is not a stated fit observable. Admit the amplitude as a calibrated conventional comparator conditional on known energy, not as a fresh GFMC solve.

**Why the total remains unresolved.** The [transition cards and width provenance](../../../../nuclear/cases/li7-magnetic/refs/transition-inputs.md) identify one outgoing line, M1(+E2). The EC intensity 10.44(4) is per 100 *parent decays*, not the daughter branching fraction. For total ground-state branch \(b\), the M1 photon fraction is \(f=b/[(1+\delta^2)(1+\alpha_T)]\) and \(T_{\rm total}=fT_{1/2,\gamma M1}\). The measured \(\alpha_T=(7.3\pm1.1)\times10^{-7}\) and inferred \(\delta=0.20(20)\) share the 1964Kr04 conversion measurement; do not propagate them as independent data. For \(b=1\), conversion alone shifts the circular result by only 0.000054 fs, but \(\delta=0.20\) shortens it by 2.86 fs. At \(\delta=0.40\), \(f=0.8621\), below the central-target ranking reversal at \(f=0.91409\). These are sensitivity points, not confidence limits.

The 2002 TUNL experimental E2/M1 photon-width ratio is about \(5.2\times10^{-5}\), or \(|\delta|\simeq0.0072\), within the imprecise conversion-derived estimate. The primary extractions and their dependencies have not been reconciled here. Do not average the reductions or choose the one favoring a moment. **No total-half-life win is awarded.**

**Deuteron decision: close the provenance check now.** [Module 00 output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) prints **+0.0098 fm²**, not V3.4’s **+0.2858 fm²**; its [cake receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.receipt.txt) records exit 0 and 19 s wall. The [revision comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) confirms unchanged Python. [Module 01, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) prints +0.2858 as **calibrated**, against +0.2859. This disproves agreement of the recorded Module 00 result at the claimed precision; it does not establish how the author chose the manuscript value. No rerun or new infrastructure.

VERDICT: REVISED
