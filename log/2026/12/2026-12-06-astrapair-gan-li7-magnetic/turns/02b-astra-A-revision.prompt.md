You are side A (astra-A); the other side is astra-B.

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


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**The partial-width screen survives.** I checked [Module 04, lines 1166–1173](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) and replayed the three rows with `python3 -c`. At the common [ENSDF photon energy](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds) of 477.595 keV, I get M1 partial half-lives of **74.234 fs** (circular), **85.487 fs** (free), and **73.872 fs** (published many-body amplitude). ENSDF explicitly says it applied recoil to the level difference; no second correction belongs here.

**MINOR — state the direction of the intervention.** A says to start with the circular moment and replace it with the free one, then says “the moment substitution multiplies the partial width by 1.151593.” That factor runs the other way. **Circular → free lowers the width by 13.16%** (\(\Gamma_{\rm free}/\Gamma_{\rm circ}=0.868362\)) and lengthens the partial half-life by 11.253 fs. The reported table is correct; naming the numerator prevents the headline from reversing the result.

**Stress test — the unresolved total matters.** Take 77 fs, two quoted standard uncertainties above the ENSDF central target, solely as a sensitivity check. Ignoring conversion and taking \(f=1\), the circular row’s absolute-error advantage over the free row is 5.72 fs for pure M1. Under A’s explicitly hypothetical reading of “4%E2” as a photon intensity fraction, both partial half-lives acquire the *same* factor 0.96, yet that advantage becomes **−0.67 fs**. This is not an estimate of the admixture or a confidence bound. It demonstrates why one cannot rank total-half-life accuracy from the two central partial widths. I did not establish Kriester’s original mixing convention. A’s decision not to score the total withstands the test.

**Many-body audit.** [Pastore et al., arXiv v2, 28 February 2013, §IV.B and Table IX](https://arxiv.org/html/1212.3375v2#S4.T9) label the direction \(1/2^-\to3/2^-\) and give \(3.13(2)\,\mu_N\). Dividing its square by two and using the common width law gives 6.176 meV, consistent with the authors’ **calculated** 6.19(8) meV; literal HTML Eq. (26) gives 61.81 meV. That is a convention check, not independent agreement with data. A correctly identifies the model-III electromagnetic fit targets. One useful qualification from [§III.A](https://arxiv.org/html/1212.3375v2#S3.SS1): the trinucleon fits used hyperspherical-harmonics AV18+UIX wave functions, not the GFMC AV18+IL7 transition calculation. Nothing here establishes a parameter-free Hamiltonian or a spectrum prediction.

**Practical and stakeholder audit.** Three scalar evaluations fit the proposed one-core arithmetic budget; subsecond is an expectation, not a timing of the source audit or the original GFMC work. The trust risk would be presenting the 8 fs and 4 fs thresholds as selected before seeing the result. The revision explicitly forgoes that credit. The [Module 00 output, line 5](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) and [Module 01 output, line 38](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) also resolve the deuteron question **at the precision claimed**: +0.0098 versus calibrated +0.2858 fm². Closing that check without a rerun is the cheaper decision and loses no evidence needed for it.

VERDICT: NO-BLOCKING-OBJECTIONS