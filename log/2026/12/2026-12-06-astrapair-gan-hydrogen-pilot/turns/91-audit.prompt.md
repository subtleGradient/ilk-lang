You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== SYNTHESIS =====
# Freeze contract: `H-A6-replay-v1`

**Decision:** Compare three implementations on **one public ¹H observation**. First test whether each implementation computes its stated model; only then ask how closely its output locates the measured line. Label every use verdict **“public replay; pilot-selected 1 GHz budget.”** The target and an approximate discrepancy were already known (`nuclear/upstream/changes-cb149d3-to-d2bda8d.md:273–278`). The budget is not an instrument requirement. No new spectroscopy residual was calculated for this freeze.

### Observation and inputs

Use isolated neutral ¹H at rest, zero external field, \(Z=1\). The observable is the positive ordinary frequency \((E_{2S_{1/2}}-E_{1S_{1/2}})/h\), with each level averaged over its hyperfine components using normalized \(2F+1\) weights. Do not use a component, angular frequency, or single probe-photon frequency.

Only the scorer reads `[ref.h.1s2s]`, `nuclear/data/refs.toml:924–938`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., 15 July 2011, arXiv:1107.3101v1](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, explicitly report the centroid, with the probe linked by frequency comb to a Cs fountain. CODATA 2022 Table XI A6 is the same observation: **2 466 061 413 187.035(10) kHz**; multiply both value and uncertainty by exactly 1000 (`nuclear/refs/codata22-hydrogen-theory.md:851–859`). No A7 averaging or isotope transfer.

Allow only these printed CODATA 2022 rows; archive their full dependency lists:

- [`ref.codata22.cRinf`](https://physics.nist.gov/cgi-bin/cuu/Value?rydchz), `refs.toml:124–138`: \(K=cR_\infty=3.2898419602500(36)\times10^{15}\) Hz. SI \(c\) is exact; adjusted \(R_\infty\) uses electronic H/D spectroscopy **including A6**, muonic H/D Lamb shifts, bound-state theory and other adjusted constants.
- [`ref.codata22.mp_me`](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme), lines 396–410, **finite-mass methods only**: \(M=m_p/m_e=1836.152673426(32)\), \(q=M/(M+1)\). Use the bare proton. Dependencies include trap ratios, spin-precession/cyclotron ratios and bound-electron \(g\)-factor theory, binding energies, and HD⁺ spectroscopy/theory.

### Methods and attribution

| Record | Frozen calculation |
|---|---|
| **C — analytic, reduced mass** | Nonrelativistic point Coulomb: \(E_n/h=-Kq/n^2\). Return \(3Kq/4\) Hz. |
| **F — radial, reduced mass** | Independently compute two dimensionless S eigenvalues in reduced Hartrees. Return \(2Kq(\hat e_2-\hat e_1)\) Hz. No analytic level substitution. |
| **U — upstream, infinite mass** | Return \(3K/4\) Hz using \(\alpha^2m_ec^2/h=2K\). This is an externally normalized evaluation of the upstream equation, not a derivation of \(K\). **No \(q\).** |
| **Historical abstention** | `cb149d3ba7d35b41749ba769be4ae56bf76b13db`: `output=null`, no normalized absolute-frequency route identified. The proportionalities and conditional pressure theorem are documented in `nuclear/upstream/inventory-cb149d3.md:38–46`. Neither a miss nor the U implementation. |

For U, pin [`Continuum Mechanics/Cheat Sheet - Condensed.tex`, d2bda8d83b861568d0b79c8ab5d3c7d25769c766](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039). Line 4028 assumes \(v_1=Z\alpha c,\ m_ev_nr_n=n\hbar,\ m_ev_n^2r_n=Z\alpha\hbar c,\ P_cV_\tau=m_ec^2\). Line 4030 gives \(v_n=Z\alpha c/n,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\). Lines 4036–4039 give the H excitation directly: \(\Delta E=(3/4-3/8)\alpha^2P_cV_\tau\); divide joules by \(h\) for Hz. Do not use the rounded joule illustration or line 4031’s ground-state binding formula.

### Numerical fidelity — without A6

Use strict binary64, round-to-nearest, no fast math or contraction. For F solve \(-u''/2-u/x=eu\), \(u=rR\), in reduced Bohr lengths, with \(u(0)=u(L)=0\). Run \(L=48\) at \(s=1/32,1/64,1/128\), then \(L=64\) at \(s=1/128\). For \(1\le i<L/s\), set \(D_i=s^{-2}-1/(is)\), off-diagonal \(b=-1/(2s^2)\).

Count negative pivots at \(t\): \(P_1=D_1-t,\ P_i=D_i-t-b^2/P_{i-1}\). Reject nonfinite arithmetic; replace \(|P_i|<10^{-100}\) by \(-10^{-100}\) before counting and reuse; log hits. Require counts 0 and 2 at \([-1,-1/16]\). Bisect separately for ranks \(n=1,2\), moving the lower endpoint iff count \(<n\). After 38 halvings require endpoint counts \(n-1,n\); return midpoint.

For **each rank**, successive raw mesh changes at \(L=48\) must be nonzero, like-signed, coarse/fine ratio in \([3,5]\); finest-grid box change must be \(\le10^{-9}\) reduced Hartree. Return \(\hat e_n=(4e_{\rm fine}-e_{\rm middle})/3\) at \(L=48\). Require ordered negative levels, each extrapolate within \(10^{-8}\) reduced Hartree of \(-1/(2n^2)\), and F’s frequency within **10 MHz** of \(3Kq/4\). Separately require F’s serialized frequency within **4 Hz** of exact conversion of its *serialized extrapolates*. For C and U require **4 Hz** against their own exact formulas. Use rational printed inputs and lossless output bits. Undefined checks fail; no mesh retries.

### Spectroscopy and delivery decisions

For returned frequency \(p\), retain **signed** \(d=p-\nu_{\rm A6}\). Let \(S=3Kq/4\) for C/F or \(3K/4\) for U. Record \(B=|p-S|\) separately and use
\[
U_d=B+2\left[10\ {\rm Hz}+\sum_x|\partial_x S|u_x\right]
\]
over that model’s allowed inputs. This bounds first-order uncertainty without assuming independent adjusted inputs or an independent A6; \(B\) counts numerical discrepancy once, without correcting \(p\). Relativity, higher recoil, radiative and proton-structure effects, and U’s omitted leading finite-mass effect are **missing physics**, not integration uncertainty. No higher-order variant in v1.

With \(\epsilon=10^9\) Hz, pass if \(|d|+U_d\le\epsilon\); miss if \(|d|-U_d>\epsilon\); otherwise unresolved, including unknown margin. Use exact rational Hz; for `nuclear/policy/score.py` scale all four quantities to common-denominator integer counts. Wrong observable, units or unauthorized inputs: noncomparable. Failed fidelity: preserve the raw difference if meaningful, **no model-attributed verdict**. Test both decision boundaries, kHz conversion, reversed gap, dropped \(q\), half-frequency and failed second rank on synthetic data before joining A6.

Hash contract, inputs, source, checker, runner and flags before comparison. After the `task-nuclear-ilk-gas` blocker clears, run on **cake and tosh**, one CPU thread: **10 s wall and \(5\times10^7\) source gas per method per full evaluation**, including setup and every required grid. Time one fresh-process cold and five warm full recomputations without cached solutions; each must meet the cap. Exclude build, sync and external checker. Meter separately under `nuclear/working-decisions.md:44–51`; retain setup/kernel primitive counts and require identical timed/metered output bits. Log opaque computational calls, dimensions, versions, counts and time: unknown gas cannot pass or support ranking. Overrun is a delivery failure, not a spectral miss.

Fetch unique attempt receipts with `tools/ilk-remote --fetch PATH HOST -- CMD`; verify receipt identity and hashes locally. Retain all attempts, brackets, levels, outputs, checks, bounds, host/build, times and counts. Missing host or receipt means unverified. Neither host was benchmarked here. Report derivation, fidelity, accuracy, delivery, `dependency=target-adjusted` and `exposure=lookup/replay` separately under **one observation**.

### Open disagreements

- Use the shared \(K\) scale rather than separately rounded SI factors for U: identical physical equation, fewer inputs, explicit exposure.
- Use the four-grid workload and tighter delivery caps rather than six grids and looser caps: it tests mesh and box changes for both ranks at lower cost. Feasibility remains to be measured, not presumed.
- Preserve raw output agreement after a fidelity failure, but withhold model attribution: a wrong implementation can agree with a measurement.

VERDICT: SYNTHESIS