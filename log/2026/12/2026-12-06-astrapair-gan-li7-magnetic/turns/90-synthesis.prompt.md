You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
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


===== PLAN B (astra-B) =====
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


===== LAST ATTACK ON A =====
**The conditional M1 result survives.** I checked [Module 04, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173), the [CODATA 2022 free moment](https://physics.nist.gov/cgi-bin/cuu/Value?mupsmun), and the [2002 ENSDF adopted dataset](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds). ENSDF gives 73(2) fs for the **level**, not the M1 component, and explicitly says recoil was already applied to the 477.595 keV photon energy. My `python3 -c` replay gives 6.145946 and 5.336906 meV. Circular → free therefore **reduces the M1 width by 13.16%** and increases the M1 partial half-life from 74.234 to 85.487 fs. No eigenvector enters that difference.

**MINOR — distinguish a common E2 *fraction* from a common E2 *width*.** A’s factor of 0.96 is correct for the stated sensitivity test: hold the hypothetical photon intensity fraction fixed across rows. But that is not the same intervention as changing only the M1 operator while keeping an absolute E2 width fixed. For example, take the same hypothetical 4% fraction in the circular row and hold its implied E2 width constant. With \(f=1\) and no conversion, the resulting half-lives are **71.265 and 81.573 fs**, not 0.96 times each partial half-life. The M1 width ratio remains invariant; the **total** width ratio does not. Neither convention establishes the physical admixture. I could not verify Kriester’s primary convention. This distinction strengthens, rather than overturns, the stop decision: do not rank total-half-life accuracy.

**Many-body and practical audit.** [Pastore et al., arXiv v2, 28 February 2013, §III.A and Table IX](https://arxiv.org/html/1212.3375v2#S4.T9) support the revised account. The downward \(3.13(2)\,\mu_N\) gives \(b=3.13^2/2\) and 6.176 meV, consistent with their *calculated* 6.19(8) meV. That checks the convention without testing against the observed lifetime. The deuteron and trinucleon moment fits, distinct trinucleon fit wave functions, and magnetic-moment-based model selection are disclosed. The ⁷Li transition is not listed as a current fit datum; the quoted statistical error is not a bound on model error. Three scalar evaluations are credible within the proposed CPU budget. The trust objection would be claiming a subsecond GFMC calculation or a prospective win under the 8 fs and 4 fs thresholds; the revision claims neither.

**The cheaper deuteron decision is supported.** The [Module 00 receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.receipt.txt) records exit 0, its [output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) prints +0.0098 fm², and [Module 01, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) prints +0.2858 fm² explicitly labeled “Calibrated A=2.” The [revision comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) verifies identical script blobs. No rerun is needed to establish the disagreement at printed precision.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**No blocking objection to the partial-width screen.** I checked the moment literals and strength formula in [Module 04 at `d2bda8d`, lines 65–66 and 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) and repeated the scalar calculation with `python3 -c`. At the common 477.595 keV photon energy, replacing the free moment with the circular one raises the M1 photon width from **5.33691 to 6.14595 meV (+15.16%)**. Neither an eigenvector nor a predicted level spacing enters. The result establishes sensitivity to that substitution, not greater accuracy against the **73(2) fs total half-life**.

**MINOR — the ranking reversal is a useful stress test, not evidence that large E2 mixing is likely.** The [ENSDF EC card, revision `583c426`, lines 150–155](https://github.com/ENSDF/ENSDF-Archive-Nuclides-by-A/blob/583c426f26a62ec91b3015c792199c5d2db04a9e/Nuclides/ensdf/007/7Li.ens#L150-L155) gives not only the measured conversion coefficient but also interpolated pure-M1 and pure-E2 coefficients, \(7.73\times10^{-7}\) and \(2.96\times10^{-6}\). At B’s stress point \(\delta=0.40\), weighting those coefficients by photon intensity gives \(\alpha_{\rm mix}=1.075\times10^{-6}\), about **3.1 quoted measurement standard errors** above the observed coefficient, ignoring theory uncertainty. So the reversal is arithmetically real, but treating that point as a one-standard-error alternative just because the card prints `0.20(20)` would be misleading. B correctly does **not** do so. I did not verify the original 1964 extraction or uncertainties on the interpolated coefficients; this check supplies no replacement confidence interval. Keep the partial-only stop.

**MINOR — distinguish consistency from proof in the many-body width check.** [Pastore et al., arXiv v2, 28 Feb 2013, Table IX](https://ar5iv.labs.arxiv.org/html/1212.3375#S4.T9) labels the ⁷Li amplitude \(1/2^-\to3/2^-\), total \(3.13(2)\,\mu_N\). The stated spin divisor gives the reported replay width, 6.17608 meV. An amplitude of \(3.13353\,\mu_N\) would give 6.19 meV and still print as 3.13. Thus rounding **can** explain the difference; the unprinted amplitude is unknown. The paired width-ratio check would also pass with a common unit error, so retain this absolute-width check alongside it. Neither check turns the calibrated amplitude into a fresh GFMC calculation.

**Practical and trust audit.** The scalar replay ran with standard-library Python; no solver or GPU is needed. The sub-second estimate applies to the arithmetic, not to producing the inputs or auditing the literature. The [original proposal](00-astra-B-proposal.md) already exposed both thresholds and results, so retaining the thresholds makes later replays comparable, not prospective. Finally, [Module 00’s output](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) prints **+0.0098 fm²**, whereas [Module 01’s calibrated row](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) prints **+0.2858 fm²**. That settles the four-decimal provenance test without a rerun or a claim about the author’s intent. Close it.

VERDICT: NO-BLOCKING-OBJECTIONS