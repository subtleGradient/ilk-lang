You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== SYNTHESIS =====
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