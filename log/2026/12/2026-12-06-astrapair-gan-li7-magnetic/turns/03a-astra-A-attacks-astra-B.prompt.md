You are side A (astra-A); the other side is astra-B.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-li7-magnetic.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# ⁷Li magnetic strength: what is learned by changing only the proton moment?

Freeze a quick exploratory screen of stable lithium-7's first excited-state spontaneous decay. See the [inventory](../exploration/lead-inventory.md) for Module 04 and ENSDF lines. Prior: the moment substitution is cheap and can change a conditional half-life but this is not an independent spectrum calculation. Compare the as-written circular model moment with the empirical free moment using the *same* measured energy, width convention, and fixed orbital factor; do not fit. Audit whether a published many-body calculation really supplies the needed downward strength, and what it calibrated. Specify target & source edition, branch / E2 / conversion limitations, control and tolerance, expected CPU budget, uncertainty, exposure and stop rule before comparing. A table lookup is not a fresh many-body solve. Favor a clearly labeled partial-width result over inventing corrections for a total half-life. No new solver infrastructure. Select whether to pursue the deuteron quadrupole provenance check next; no expansion outside low-energy structure.



===== CONTEXT FILE nuclear/exploration/lead-inventory.md =====
# Next lead: the first excited state of stable ⁷Li

**Shortlist at upstream `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`.** The best cheap discriminator is the **magnetic transition strength** of ⁷Li, conditional on known line energy. Deuteron quadrupole structure is a useful provenance test; electronic hydrogen supplies a cheap negative control. None is a blind prediction. This is static source inspection: no solver runs, residuals, timings or method rankings by measured accuracy.

## 1. ⁷Li, first ½⁻ → ground ³⁄₂⁻: test the magnetic operator

- **Actual calculation.** [Module 04, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) sets the orbital factor to `3/7` and gives `B↓(M1)/μ_N² = (2 μ_p,mod − 3/7)²/(2π)` with moments in nuclear magnetons. Lines 65–66 hard-code the **circular** proton moment, not the later ovalized headline. Lines 3144–3151 rewrite the identical Li expression using `μ_p,emp + (μ_p,mod − μ_p,emp)`. That cancellation is not a new exchange-current calculation. Neither the eigenvectors nor the calculated line energy enters this strength. The lifetime code uses a **measured** photon energy cubed.
- **Target available.** The quoted CSV in [`refs.toml`, `levels.7li.e1`](../data/refs.toml) contains the ENSDF adopted spin, level energy **and half-life with uncertainty in fs**; the structured `value` is only the energy. Freeze the half-life as the single target. Convert model mean life by `T½ = ln(2) τ`. Verify branch fraction, possible E2 admixture, internal conversion and the excitation-to-photon energy convention before translating a partial M1 width into a total half-life. An unbounded correction blocks certification. Do not also score a strength inferred from that lifetime.
- **Fair competition.** Run the same scalar expression with the measured free proton moment as a cheap one-body control. That tests the model-moment substitution only. For a strong conventional comparator, pin the downward ⁷Li matrix element from a many-body calculation with electromagnetic currents (source to audit: Pastore et al., [Phys. Rev. C 87, 035503](https://doi.org/10.1103/PhysRevC.87.035503)); verify direction, units, calibration observables and uncertainty before admission. Use identical measured photon energy and width conversion for all three. The ENSDF record is locally verified; a conventional matrix-element table and calibration audit are **not** pinned locally.
- **Cost and falsifier.** With supplied moments the evaluation is constant-size arithmetic; book the upstream moment as precomputed input, and the conventional matrix element as a table input, not as free ab initio work. No reason to run the cluster solver. Freeze a lifetime tolerance, uncertainty budget and required advantage over the one-body control before evaluation. A miss falsifies this particular conditional lifetime prescription; indistinguishability from the control gives no evidence for the substitution. The published upstream comparison in [V3.4, line 1318](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1318) makes this retrospective.

## 2. Deuteron electric quadrupole moment: resolve which calculation owns the claim

[Module 00, lines 396–420](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_00_build_step12_bank.py#L396-L420) actually normalizes the coupled radial S/D state, fits `G_S` to the binding energy, then computes `Q_bare = ∫r² w(√8 u − w) dr / 20`. The singlet fit follows; it does not determine this wavefunction. In contrast, [Module 01, line 1204](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_01_part1_hadron_and_static_suite.py#L1204) explicitly fits a quadrupole target. Do not transfer its printed result to Module 00. The verified modern target is `d.Q` in [the reference ledger](../data/refs.toml), from molecular hyperfine data and four-body molecular theory; the historical `d.Q_bishop1979` entry is secondary-only.

Freeze **Module 00 only**. First falsifier: does its own full-precision integral reproduce the rounded bare claim at V3.4 line 861? This is a source-consistency question independent of measurement. For a physical comparison, separate the bare operator from a conventional deuteron calculation with two-body charge operators; audit whether its short-range coefficients used the quadrupole datum. A target-fitted comparator is calibration, not independent prediction. The [Filin et al. paper](https://doi.org/10.1103/PhysRevC.103.024313) is a starting point, not a locally verified independent quadrupole baseline. Cost: one 960-point quadrature **after** repeated 1920-dimensional banded ground-state solves and channel-bank construction. Gate this behind the Li lead; quoting quadrature cost alone would be misleading.

## 3. Atomic negative control: electronic H 2S₁⁄₂ − 2P₁⁄₂

The [condensed cheat sheet, lines 4027–4031](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4031) gives `E_n = −Z²α² m_e c²/(2n²)`. There is no orbital label or radiative term. **Our literal extension** to both levels gives exact degeneracy, not an upstream Lamb-shift calculation. If the shell law is claimed complete, a resolved nonzero centroid interval falsifies that reading; otherwise record “no route.” No numerical solver is needed. Use the [CODATA/Yerokhin–Pachucki–Patkóš transcription](../refs/codata22-hydrogen-theory.md), §11, for a conventional bound-state QED comparator, and Table XI A29 for the York observation. Pin sign, hyperfine reduction and a target-excluded constants edition before comparison; the 2022 adjustment includes A29. A table lookup and a fresh QED derivation have different costs.

**Do not spend the next run on:** more hydrogen gross-structure lines (same shell law), turning 21-cm field-null locations into frequencies (no energy map), or ⁶Li E2 dressing selection (several operators displayed against an exposed target). The [snapshot comparison](../upstream/changes-cb149d3-to-d2bda8d.md) documents those forks. Preregister the chosen implementation, comparator, observable, dependencies and miss rule under the [working decisions](../working-decisions.md) before opening a numerical comparison.



===== OTHER SIDE'S PLAN =====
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