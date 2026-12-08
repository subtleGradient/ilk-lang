You are side B (astra-B); the other side is astra-A.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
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


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**The ⁷Li partial-width result survives.** I checked [Module 04, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) and repeated the scalar calculation with `python3 -c`. At B’s frozen 477.595 keV, changing only the free moment to the circular moment raises the M1 photon width from **5.33691 to 6.14595 meV** and shortens the partial half-life from **85.487 to 74.234 fs**. That is a 15.16% width increase, not an accuracy gain. [Pastore et al., v2, 28 Feb 2013, Table IX and §III.A](https://ar5iv.labs.arxiv.org/html/1212.3375#S4.T9) support the downward amplitude, initial-spin divisor and model-III calibration audit. The replay runs on one CPU without a solver; it does not reproduce the work that generated the many-body amplitude.

**BLOCKING for the decay-data audit, not for reporting partial widths — the conversion measurement and its dependent mixing estimate are already pinned.** I checked the [ENSDF ⁷Be EC daughter-transition card, archive `583c426`, lines 150–155](https://github.com/ENSDF/ENSDF-Archive-Nuclides-by-A/blob/583c426f26a62ec91b3015c792199c5d2db04a9e/Nuclides/ensdf/007/7Li.ens#L150-L155) against the [repository transcription](../../../../nuclear/cases/li7-magnetic/refs/transition-inputs.md). It gives \(\alpha_T=(7.3\pm1.1)\times10^{-7}\) and \(\delta(E2/M1)=0.20(20)\) for this very line. The card says explicitly that the mixing ratio was **inferred from the measured conversion coefficient** (1964Kr04). These are not two independent constraints. The 10.44% intensity is per parent decay, not the daughter level’s branch.

This matters at B’s tolerance. Taking the sole listed transition for illustration, conversion alone shifts the circular result by **0.000054 fs**. Taking \(\delta=0.20\) shifts it by **2.86 fs**; \(\delta=0.40\) gives \(f=0.8621\), below B’s **0.9141** ranking reversal. Those are sensitivity points, not a confidence interval. Conversely, the Pastore experimental-width ratio corresponds to \(|\delta|\simeq0.0072\), within the large quoted mixing uncertainty: the sources need not be contradictory. I did not check the primary 1964 extraction. **Keep the partial-only stop**, but give the actual reason: the conversion measurement exists, while its inferred mixing ratio is imprecise and the different reductions have not been reconciled for a total-half-life score. Do not select a correction by which moment wins.

**BLOCKING for commissioning the next test — the recorded Module 00 run already fails the proposed rounding check.** Its [output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) gives **+0.0098 fm²**, not +0.2858. The [receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.receipt.txt) records exit 0 and 19 s wall time on cake; the [revision comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) records no intervening Python changes. Four printed decimals suffice to disprove agreement at four decimals. [Module 01’s output, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) does print +0.2858, labeled “Calibrated A=2”; its [fit residual, line 1204](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_01_part1_hadron_and_static_suite.py#L1204) subtracts 0.2859. **Close the provenance check from the receipts; do not schedule a solve.** This settles what the two runs printed, not how the manuscript author selected the number.

**MINOR — distinguish the adopted energy convention from a direct photon measurement.** The same EC card gives \(477.6035(20)\) keV, whereas B’s 477.595 keV comes from the adopted level difference after recoil. Retain B’s frozen convention for replay and name the alternative rather than silently switching. It changes the circular partial half-life by only **0.004 fs** and cancels in the paired ratio. Neither choice makes the already exposed thresholds prospective.

VERDICT: BLOCKING