You are side A (astra-A); the other side is astra-B.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-hydrogen-pilot.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Freeze a fair first hydrogen line replay before the lane runs the comparison

Decide **only** the ¹H atomic pilot, not H→D transfer. The target is already
public and seen in `nuclear/data/refs.toml` and `nuclear/refs/codata22-hydrogen-theory.md`.
This is replay/development. Do not compute or tune on new residuals in the debate.
Prior: use the 1S–2S electronic hyperfine centroid in Hz in the rest frame,
reporting implementation fidelity to a Coulomb model separately from its
error against spectroscopy. A reduced-mass conventional calculation, a
radial finite-difference calculation under the same model, and the *actual*
infinite-mass formula in the d2bda8d cheat sheet are distinct methods. Missing
corrections are not numerical integration error. Do not silently add a
reduced mass to the upstream model. CODATA-adjusted R∞ makes this an exposed
input path, not independent prediction; a portable conventional higher-order
calculation is useful if justified, never a requirement to match 10 Hz.

Give exact reference row and source, conventions, allowed constant rows and
their dependencies, sign and unit conversion, equations and file lines at
upstream revision d2bda8d83b861568d0b79c8ab5d3c7d25769c766. Specify numerical
and use tolerances with different purposes, grid boundary and convergence
checks for both eigenvalues (not just 1s), uncertainty/omission rule, time
and gas caps on cake and tosh with treatment of opaque calls. Name conditions
for abstention, noncomparability and miss. Keep a no-route record for cb149d3,
do not treat that snapshot and the later formula as the same baseline.
Deliver a compact contract an implementer can freeze without making scientific
choices after comparison. Cite verified values only; explicit gaps are fine.



===== CONTEXT FILE nuclear/working-decisions.md =====
# Working decisions — UNRATIFIED

These are the lane's provisional choices, not `tools/gan` final audits. The two
paired runs at `3c23185` ended during attacks. At the intent holder's request
Astra continued from those transcripts without a Fable reply.

## What we will claim

Source: `log/2026/12/2026-12-06-1520-gan-*/`, then Astra xhigh continuation
`ses_db2d82c39ffeYTZb4Q6L8zjdtZ`. Follow Astra on the **uncertainty of the
difference**, since testing a residual against a larger theory error would
otherwise reward less precise methods. Given a frozen use tolerance ε, signed
residual d, and margin U (twice the joint standard uncertainty of d plus
justified absolute bounds, without double counting), pass if |d|+U ≤ ε,
miss if |d|−U > ε, otherwise unresolved. Unknown U cannot certify a pass.

Keep derivation, same-model cross-check, target adjustment, exposure, accuracy,
and resource caps as separate fields for each case × method × attempt. A fit
can miss. A known-data replay can agree without predicting anything. For public
retrodiction audit all inputs, reductions, model and threshold selection;
reserve blind credit for external evidence that output preceded disclosure.
Register the contract and implementation before comparison, preserve failures,
and count shared target observations once. A git timestamp proves neither
ignorance nor independent data.

Do not resolve the proposed two- versus ten-group domain minimum by fiat:
say “passed on [enumerated cells, independent groups, precision and caps]”
and name missing or failed cells. No generic “solved” or predictive label.

H 1S–2S with CODATA-adjusted R∞ is a calibration replay. For D the isotope
shift and the sum of that shift with a measured H frequency do not supply two
tests. Even a muonic radius can depend on electronic spectroscopy through
the theory used to extract it. Trace each edition to observations before
claiming target exclusion. The public reduced-mass comparison is exposed.

## Meter calibration only

Source: `log/2026/12/2026-12-06-1522-gan-*/`, then Astra high continuation
`ses_db2d82c24ffe7sPp9Aux2HIht2`. Follow Astra's single finite-difference
ground-state workload rather than ranking three solvers: it exercises loops,
division, precision, a pivot guard and a missing-level branch on six known
inputs without requiring a physical measurement.

Count executed binary64 source additions, subtractions, products and comparisons
at 1 each, explicit FMA 2, divide/sqrt 4, exp/log/sin/cos/general real power
32. Store distinct primitive counts. Binary32 half price; ≤64-bit integer
data arithmetic/bit operations 1. Negation, abs, conversion, control, ordinary
memory, I/O and meter overhead omitted. Charge problem-specific setup/tables
separately; opaque library work has no exact total. No clock is converted to gas.
Store cold time and warm trials from unmetered execution. W0 is a retrospective
test of numerical accuracy and cost, **not** a ranking or physical prediction.
Cross-host parity and all proposed costs remain to be verified.



===== CONTEXT FILE .tasks/task-nuclear-pilot-atom.md =====
---
id: task-nuclear-pilot-atom
level: low
status: pending
blocked_by: ["task-nuclear-ilk-gas"]
---

# Pilot one atomic observable

Proposed first case: a hydrogen spectral transition. Fix the transition,
physical assumptions and accuracy target before choosing fixtures. Use a
closed-form result and an independent numerical method under the same model
to calibrate the checker; use independently published spectroscopy to
measure where that model stops being adequate.

Done when there is a checked portable baseline, a receipt per method, and a
comparison on an available machine with accuracy, gas, time and reproducible
inputs. Record how to handle effects outside the selected model.



===== YOUR PLAN =====
**Freeze H-centroid-v1 as one exposed replay, with three numerical outputs and one historical no-route record.** The question is whether each implementation evaluates its *own* stated model, then whether that output locates the measured line within a fixed frequency budget. Those are different tests. No new spectroscopy residual was calculated for this proposal.

**Target.** Use only `nuclear/data/refs.toml:924–938`, `[ref.h.1s2s]`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, explicitly reports the hyperfine centroid from two-photon spectroscopy referenced to a Cs fountain via a comb. CODATA 2022 Table XI A6 gives the same result in kHz (`nuclear/refs/codata22-hydrogen-theory.md:838–859`); multiply both value and uncertainty by 1000, do not count a second observation. Use isolated electronic ¹H, rest frame, zero external field, \(Z=1\), \(1S_{1/2}\to2S_{1/2}\); centroid of each level weighted by \(2F+1\), not a particular hyperfine component. Score ordinary frequency \((E_2-E_1)/h>0\), not angular frequency or the single laser photon frequency. Residual is **output minus A6**, in Hz. Do not average with A7.

**Input manifest.** Permit only `[ref.codata22.cRinf]` and, for the finite-mass methods only, `[ref.codata22.mp_me]` (`refs.toml:124–138,396–410`). Parse the printed decimals, \(C=cR_\infty=3.2898419602500(36)\times10^{15}\) Hz and \(q=m_p/m_e=1836.152673426(32)\); \(p=q/(1+q)\). Proton mass, not neutral atom mass. \(C\) uses exact SI \(c\) and adjusted \(R_\infty\): electronic H/D data including A5–A7, muonic Lamb shifts and theory, bound-state QED and other adjusted constants. The mass ratio uses Penning-trap mass and spin-frequency ratios, ion binding energies, bound-electron \(g\)-factor theory and HD⁺ spectroscopy/theory. These are CODATA 2022 rows, not independent draws. Use the *same* frequency scale throughout; do not import a second rounded Hartree, fitted Rydberg, level table or line-specific offset. The unit identity \(\alpha^2 m_ec^2/h=2C\) is C22 Eq. (26), not another measurement.

| Record | Frozen calculation |
|---|---|
| RM analytic | Point Coulomb, nonrelativistic relative motion. \(E_n/h=-Cp/n^2\); output \(3Cp/4\). |
| RM radial | Independently solve the reduced radial equation for \(u=rR,\ell=0\), in reduced Bohr radii and reduced Hartrees: \(Hu=-u''/2-u/x\). Output \(2Cp(\lambda_2-\lambda_1)\). No analytic energies in the solver. |
| Upstream infinite mass | I checked `lilalittle/asymmetric-tensor` at `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`, [`Continuum Mechanics/Cheat Sheet - Condensed.tex`](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039), lines 744–746, 4027–4031, 4036–4039. Drift locking and circulation give \(v_n=Z\alpha c/n,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\), with \(P_cV_\tau=m_ec^2\). The excitation volume has potential \(+3/4\) and kinetic \(-3/8\) coefficients of \(\alpha^2 V_\tau\); hence \(\Delta E/h=(3/8)\alpha^2m_ec^2/h=3C/4\). Evaluate the symbolic result, not its rounded joule illustration. **No \(p\)**; the adjacent high-\(Z\) binding expression is not a two-level interval. This tests the conditional formula with an external scale, not a derivation of that scale. |
| `cb149d3ba7d35b41749ba769be4ae56bf76b13db` | Abstain, no absolute line route identified. `nuclear/upstream/inventory-cb149d3.md:46` identifies proportionalities and a conditional pressure-scaling theorem, not a normalized frequency. Null output, not zero or a miss. |

**Implementation gate.** Proposed fixed FD grids: \(L=48,96\); spacings \(s=1/32,1/64,1/128\) at each \(L\); Dirichlet \(u(0)=u(L)=0\), interior points only. Diagonal \(s^{-2}-1/(is)\), off-diagonal \(-1/(2s^2)\). Use binary64 tridiagonal Sturm counts and bisection on \([-1,0]\) for ordered indices 1 and 2, 40 halvings, replacing pivots of magnitude below \(10^{-100}\) by \(-10^{-100}\). Require count brackets straddling each requested index and two distinct negative levels. For **each** index and box require successive mesh changes of the same sign, coarse/fine change ratio in \([3,5]\). Require the finest raw eigenvalue change on doubling the box below \(10^{-9}\) reduced Hartree for each index. Report all raw values; final levels are \( (4\lambda_{128}-\lambda_{64})/3\) at \(L=96\) (subscripts denote inverse spacing). Require each within \(5\times10^{-9}\) reduced Hartree of \(-1/(2n^2)\), and final interval within **10 MHz** of RM analytic. Check both scalar methods within **2 Hz** of independent exact-rational evaluation on the printed inputs. These are implementation tolerances, not measurement uncertainties.

**Use gate.** Choose **1 GHz absolute** as the maximum error for a coarse line locator, a proposed engineering budget, not a spectroscopy standard. For each implemented output use \(U=2u(d)+B_{\rm num}\); conservatively upper-bound \(u(d)\) by \(10\,{\rm Hz}+\sum_{x=C,q}|\partial\nu_{\rm model}/\partial x|u(x)\) (first-order propagation; zero \(q\) derivative upstream). This avoids assuming zero covariance with A6. Bound numerical deviation using the exact same-model rational interval at the pinned inputs and the actual reported output, rounding the bound outward; do not correct the output. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. Missing margin: no certified decision. Relativistic binding, recoil beyond the included mass treatment, radiative shifts and proton structure are *omitted physics*; their absence is tested by the residual, not added to \(U\) to excuse it. No full-theory accuracy claim; defer higher orders rather than choosing terms after comparison.

**Execution and freeze.** Cheapest first step: seal row whitelist, equations, grids, checks and scorer in a hashed manifest; run `python3 -B -m unittest discover -s nuclear/policy -v` and synthetic sign/unit tests before connecting A6. Freeze implementation/build hashes before scoring. On **each of cake and tosh**, CPU, one thread, binary64, no fast math or contraction: proposed cap per method per complete evaluation **30 s wall and \(10^9\) source gas**, including setup and all required solver grids. Record first fresh-process time and five warm full recomputations separately; each must fit. Time uninstrumented; collect matching output and primitive counts separately under `working-decisions.md:44–51`, itemizing setup. Keep external oracle/scorer costs separate. Opaque numerical calls: log identity, dimensions, calls and elapsed time; gas unknown, never one cheap op or converted seconds. No gas-cap pass or cost ranking without comparable accounting and accepted fidelity.

Keep receipts for failures, host/build, inputs, levels, output, checks, signed error, margin, exposure and caps. Failed fidelity invalidates model attribution; wrong observable/units or unauthorized inputs are noncomparable; resource overruns are cap failures, not spectral misses. Unavailable host or unmet meter blocker is unverified. Success is a reproducible separation of these outcomes on **one shared observation**, not three predictions or a requirement that any method hit 10 Hz.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**No blocking objection to freezing the replay.** I checked the places most likely to change the comparison. [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1) explicitly give **2 466 061 413 187 035(10) Hz for the hyperfine centroid**. `nuclear/refs/codata22-hydrogen-theory.md:851–859` confirms A6 is that observation in kHz, not a second test. I also checked the [cheat sheet at d2bda8d, lines 4027–4039](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039): line 4028 identifies \(P_cV_\tau=m_ec^2\), and line 4039 gives the \(3/8\) excitation coefficient. Evaluating it as \(3cR_\infty/4\) is faithful to the symbolic equation and exposes the adjusted scale. Inserting the proton mass would not be faithful. The older no-route record is properly qualified as *no normalized route identified* (`nuclear/upstream/inventory-cb149d3.md:46`). I did not calculate a spectroscopy residual.

Ranked implementation risks:

1. **MINOR — A failed solver can still get a green accuracy field.** `nuclear/policy/score.py:126–136` computes accuracy independently of `cross_check`. That separation is intentional, but a downstream report that shows just “pass” could attribute a wrong-rank or unconverged FD output to the Coulomb model. Freeze two receipt fields: *observed output versus A6* and *eligible for model attribution*. A failed bracket, convergence, or fidelity check makes the latter false regardless of the former. Test this with a synthetic output equal to a dummy target and a deliberately failed second-level check. Likewise, retain `dependency=target-adjusted` alongside `exposure=lookup/replay`: the scorer’s single provenance label returns `fitted` first (`score.py:54–62`).

2. **MINOR — The two-level interval gate matters more than the bisection count.** At the allowed \(5\times10^{-9}\) reduced-Hartree error per level, opposite-sign errors could produce nearly **66 MHz** of interval error; passing both level tolerances does not imply passing 10 MHz. The proposal correctly requires both. Conversely, 40 halvings of a unit bracket give width \(2^{-40}\), about **6 kHz** on the \(2Cp\) scale per bracket: bisection depth alone is no reason to expect the mesh test to pass. Pin the returned value to the bracket midpoint, require finite pivots and outputs, and fail closed on a zero denominator in the convergence ratio. In \([-1,0]\), require \(N(a)<k\le N(b)\) for each requested rank \(k\); **do not require exactly two negative states in the box**. None of these checks calls for changing a mesh after comparison.

3. **MINOR — Cross-host feasibility is plausible, not demonstrated.** The six grids sum to 32,250 interior sites; two ranks × 40 bisections give 2,580,000 pivot visits before setup and endpoint checks. The largest tridiagonal has only 12,287 interior sites. I see no memory or workload contradiction on the hosts in `tools/README.md:9–15`, but these counts are neither executed gas nor a measured time. Define cold timing as fresh-process invocation on the remote host, excluding sync/build; require warm invocations to recompute every grid, not reuse eigenvalues. `task-nuclear-pilot-atom` is explicitly blocked by the pending meter task (`.tasks/task-nuclear-pilot-atom.md:4–5`; `.tasks/task-nuclear-ilk-gas.md:17–27`). Freeze now; do not certify delivery until the meter is ready. I did not run either host.

4. **MINOR — The 1 GHz threshold has no independent user validation.** It is defensible as the proposed pilot budget, not as a demonstrated requirement of an instrument or customer. A reasonable trust objection is that the lane already knew roughly where these models land: `nuclear/upstream/changes-cb149d3-to-d2bda8d.md:273–278` already discusses the upstream discrepancy. Put **“public replay; pilot-selected 1 GHz budget”** next to the pass/miss, not just in the manifest. A pre-run hash prevents moving this cutoff during the replay; it does not show the cutoff was chosen blind.

The plan gets the consequential distinction right: **the numerical bound belongs to the same-model check; omitted physics belongs to the comparison with nature.** There is no need to add higher-order terms, widen the margin, or require a 10 Hz match to make this pilot informative.

VERDICT: NO-BLOCKING-OBJECTIONS