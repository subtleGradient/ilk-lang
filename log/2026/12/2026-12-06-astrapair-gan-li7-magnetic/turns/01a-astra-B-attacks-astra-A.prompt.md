You are side B (astra-B); the other side is astra-A.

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
**Freeze the proton-moment substitution as a test of the partial radiative M1 width.** At the same photon energy and orbital factor, the circular moment gives a **15.16% larger width** than the empirical free moment. The corresponding partial half-life falls from **85.49 to 74.23 fs**. That moves it toward the adopted **total** half-life of 73(2) fs, but the two kinds of half-life are not interchangeable.

### Screen contract

- **One target:** \(T_{1/2}\) of stable ⁷Li’s first excited \(1/2^-\) state, decaying to the \(3/2^-\) ground state. Use [ENSDF Adopted Levels, Gammas](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=7LI&unc=nds), Hu, Tilley, Kelley, Godwin et al., literature cutoff 23-Aug-2001, published 2002. The quoted CSV in [`levels.7li.e1`](../../../../nuclear/data/refs.toml) gives **73(2) fs**, not a mean life. Its structured value, **477.612(3) keV**, is the excitation energy. Use the adopted **477.595 keV photon energy**, derived from that level spacing with recoil applied, for every row. Do not correct it for recoil again.
- **Cheapest first step:** read the literals and four arithmetic lines, not the eigensolver. [Module 04 at `d2bda8d`](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L1166-L1173) uses \(g_l=3/7\), the circular \(\mu_p=2.9814\) in nuclear magnetons, and a rounded measured-energy input of 0.47761 MeV. Freeze the common photon-energy refinement above. Change **only** \(\mu_p\) in the control, to [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?mupsmun) \(2.79284734463(82)\). No effective-\(g\) fit, ovalization, or energy selection. Lines 3144–3151 add the model-minus-empirical difference back to the empirical moment: identical Li amplitude, not independent exchange-current evidence.
- **Decision rule for the saved replay:** use an absolute lifetime tolerance of **8 fs** (four adopted experimental standard uncertainties; exploratory, not a physics constant). Following the [working decisions](../../../../nuclear/working-decisions.md), for a comparable total lifetime let \(d=T_{\rm calc}-T_{\rm obs}\), \(U=2u(d)+\) justified absolute bounds. Pass if \(|d|+U\le8\) fs; miss if \(|d|-U>8\) fs; otherwise unresolved. Require also a **greater than 4 fs** improvement in absolute error over the free-moment control *after* uncertainty in that paired improvement. Vary the same target, energy and branch inputs together, not independently for the two rows. Unknown corrections block a pass. This contract and the arithmetic below are an **exposed proposal**, not a claim of prospective registration: V3.4 line 1318 already prints the Li mean life against data.

### Conditional arithmetic and normalization check

With \(b=B_\downarrow(M1)/\mu_N^2=(2\mu_p-3/7)^2/(2\pi)\), use Module 04’s
\[
\Gamma_{\gamma M1}=(4\pi\alpha/9)E_\gamma^3 b/m_p^2,\qquad
T_{\gamma M1}=\hbar\ln2/\Gamma_{\gamma M1}.
\]
Here \(m_p\) is the proton rest energy; energies in the formula are MeV. I checked the scalar arithmetic with `python3 -c`, using lines 47–50 for the constants. The last row replaces the **whole strength**, not the proton moment.

| Input | \(b\), downward | \(\Gamma_{\gamma M1}\) (meV) | \(T_{\gamma M1}\) (fs) |
|---|---:|---:|---:|
| Module 04 circular | 4.87455 | 6.14595 | 74.234 |
| Same expression, free proton | 4.23287 | 5.33691 | 85.487 |
| Published GFMC + chiral currents | 4.89845 | 6.17608 | 73.872 |

**Many-body audit: admit the calculated matrix element.** [Pastore et al., PRC 87, 035503; arXiv v2, 28-Feb-2013](https://arxiv.org/html/1212.3375v2), Table IX, explicitly gives **⁷Li \(1/2^-\to3/2^-\)**: impulse amplitude \(2.66(1)\), current correction \(0.47(1)\), total reduced M1 amplitude \(3.13(2)\,\mu_N\). Square the **sum** and divide by \(2J_i+1=2\); no upward-strength conversion or extra \(3/(4\pi)\). Check against the authors’ calculated width **6.19(8) meV**, not their experimental column. This check matters: the arXiv HTML Eq. (26) displays **0.890** multiplying \((E/\hbar c)^3 b\); literally that gives **61.81 meV**, inconsistent with its own table. The common Module 04 formula corresponds to **0.08893** in those units and reproduces the table within rounding/statistical error. Do not tune a coefficient to the lifetime.

This was AV18+IL7 GFMC with a hybrid chiral current through N3LO. Section III.A specifies **model III, cutoff 600 MeV**: isoscalar electromagnetic constants fixed to the deuteron moment and the isoscalar trinucleon moment combination; isovector contact fixed to the isovector trinucleon combination, with isovector pion couplings constrained by \(\Delta\) saturation. Thermal \(np\) capture was a constraint in alternative parametrizations, not the model-III contact fit. Model choice was informed by magnetic-moment tests. The Li transition is not listed as a current fit datum; the width nevertheless uses experimental energy. The amplitude error alone implies about **0.94 fs** standard MC uncertainty, not a full Hamiltonian/current systematic error. We performed a table lookup, not a new GFMC calculation.

### What can be scored, and where to stop

ENSDF lists only the ground-state line from this level, below breakup, as **M1(+E2)**. The [gamma record](https://nds.iaea.org/relnsd/v1/data?fields=gammas&nuclides=7li) gives neither a mixing ratio nor a total conversion coefficient. One final level does not mean one pure M1 photon per decay. With \(b_{\rm line}\) the *total* fraction via that transition, \(\delta^2=\Gamma_{\gamma E2}/\Gamma_{\gamma M1}\), and \(\alpha_{\rm mix}\) the mixed-line conversion coefficient,
\[
T_{\rm level}=T_{\gamma M1}\, b_{\rm line}/[(1+\delta^2)(1+\alpha_{\rm mix})].
\]
No invented zeros; no second score for a strength extracted using the same lifetime. The energy uncertainty contributes roughly \(3(0.003)/477.595\) fractionally to the widths; the empirical moment error is smaller still. The circular literal is exact **for replay**, not a physical moment with known theory error.

**Stop after one scalar replay and source audit:** budget under one CPU-second for arithmetic, one core, no solver or GPU; upstream moments and GFMC are precomputed inputs. Preserve a normalization failure, tolerance miss or unresolved result without changing the operator. Here the width ratio is determined and the circular partial half-life is centrally closer, but a certified total-half-life advantage is **unresolved**. Neither the eigenvectors nor a predicted line energy was tested.

**Next: yes to the deuteron provenance check only.** Test whether Module 00’s normalized S/D integral *after its binding-energy fit* rounds to V3.4 line 861’s bare \(+0.2858\ {\rm fm}^2\). Include channel construction and repeated banded solves in that budget. If it fails to round there, record the discrepancy; do not borrow Module 01’s quadrupole-target fit or relabel the dressed result.

VERDICT: PROPOSAL