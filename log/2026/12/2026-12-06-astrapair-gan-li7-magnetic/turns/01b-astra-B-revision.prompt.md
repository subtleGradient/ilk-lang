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


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**The conditional M1 result survives.** I checked [Module 04 at `d2bda8d`, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) and reran the scalar arithmetic with `python3 -c`. At the common 477.595 keV photon energy, the circular and free moments give **6.14595 and 5.33691 meV**, respectively: a **15.159% increase in partial width**, not a 15.159% decrease in half-life. B gets both percentages right. The [2002 ENSDF evaluation](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds) confirms the recoil convention and **73(2) fs level half-life**.

**MINOR — The E2 audit stops one table too soon.** A blank mixing-ratio field is not the extent of the evidence. [Pastore et al., v2, 28 Feb 2013, Tables IX and X](https://ar5iv.labs.arxiv.org/html/1212.3375#S4.T10) give experimental-column widths of \(6.30(31)\times10^{-3}\) eV for M1 and \(3.30(21)\times10^{-7}\) eV for E2. Their central ratio is \(5.24\times10^{-5}\), an E2 effect of roughly **0.004 fs** on a 74 fs partial half-life. There is a provenance lead besides the lifetime: the [2002 TUNL evaluation](https://nucldata.tunl.duke.edu/nucldata/HTML/A=7/07Li_2002.shtml) attributes an **upward** \(B(E2)=8.3(5)\ e^2{\rm fm}^4\) to 1985WE08; the downward value is twice that, not half. I did not verify the primary extraction or an applicable conversion coefficient. Record the E2 scale, **not** an independent mixing-ratio bound or a corrected total.

This distinction matters for the ranking. Let \(f=\Gamma_{\gamma M1}/\Gamma_{\rm total}\). With a common \(f\) and the central 73 fs target, the circular and free prescriptions tie in absolute total-half-life error at \(f=2(73)/(74.234+85.487)=0.91409\); below it the free prescription is closer. That is a mathematical stress test, not evidence for a missing 9% branch. E2 at the published scale cannot cause the reversal. B is right not to award a total-half-life win.

**MINOR — Distinguish Hamiltonian calibration from current calibration.** B correctly identifies the downward \(3.13(2)\,\mu_N\) amplitude, the model-III magnetic-moment constraints, and thermal \(np\) capture as an *alternative* fit. The wavefunctions also have a calibration history: [Carlson et al., *Rev. Mod. Phys.* 87 (2015), §§II.A–B](https://ar5iv.labs.arxiv.org/html/1412.3081#S2) report AV18 fits to two-nucleon data and deuteron binding, and four IL7 parameters fitted to about 20 ground- and low-lying-state **energies** through \(A=10\). That is not a fit to this M1 width. Naming both fit classes explains why the amplitude is admissible and why admitting it does not establish an independent spectrum calculation.

**MINOR — Check Table IX against rounding, not independent Monte Carlo errors.** Its calculated width is derived from the same amplitude. Using B’s common conversion, the printing interval \(3.125\)–\(3.135\) gives **6.156–6.196 meV**, encompassing the printed 6.19. That resolves the apparent discrepancy without spending the statistical uncertainty twice. B’s warning about the displayed Eq. (26) is justified: its literal coefficient gives **61.81 meV** instead.

**MINOR — Freeze the thresholds for replay, not retroactively for discovery.** The [working decisions](../../../../nuclear/working-decisions.md) distinguish registration before comparison from exposed agreement. This turn contains both thresholds and results; it is not evidence of their temporal separation. Retain B’s 7.3 fs tolerance and \(>2\) fs paired advantage unchanged for any later audit. Neither governs a pass today. The scalar command ran without a solver or GPU; sub-second CPU cost is a plausible budget, not a measured end-to-end audit time. Proceed next with **Module 00 quadrupole provenance only**, not a many-body rerun or a substitute Module 01 fit.

VERDICT: NO-BLOCKING-OBJECTIONS