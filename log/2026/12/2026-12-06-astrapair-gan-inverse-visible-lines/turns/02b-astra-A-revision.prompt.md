You are side A (astra-A); the other side is astra-B.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-inverse-visible-lines.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# How can a small optical-line inverse test distinguish unique, ambiguous and absent candidates?

Decide the benchmark for `task-nuclear-measurement-inference` before scoring.
Do not run or tune a classifier on reference measurements now. Prior: use a
bounded classroom spectroscopy problem (ordinary visible Balmer lines in neutral
hydrogen), analytic Rydberg response, not a broad search across all nuclides.
Allow several candidate transitions and abstention. An unresolved doublet,
calibration offset, undeclared use of reference wavelengths in templates, or
air/vacuum error can produce a confident wrong answer.

Specify the exact candidate roster, wavelength/frequency convention, primary
or evaluated measurement rows (do not claim Ritz-calculated rows are measured),
permitted constants and exposure, rank statistic, error model and calibration
sensitivity, prior choices, rule for plausible sets and abstention. Give
synthetic unique/ambiguous/out-of-model fixtures and a held-out test split;
if uncontaminated measured inputs cannot be pinned, say so and distinguish
synthetic evidence from a reference catalogue sanity check. Set tolerances,
CPU resource limits and gas treatment in advance. Prefer stdlib or C99 on
one worker. Require a replayable receipt with per-candidate scores, raw inputs,
uncertainties, timings and all failures. Do not broaden the domain to justify
success. `nuclear/working-decisions.md` and `nuclear/solutions/v1/template.md`
give the provisional rules; this is never a claim of predicting new lines.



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



===== CONTEXT FILE .tasks/task-nuclear-measurement-inference.md =====
---
id: task-nuclear-measurement-inference
level: low
status: pending
blocked_by: ["task-nuclear-pilot-nucleus"]
---

# Rank plausible explanations for a measured spectrum

Start with a bounded spectroscopy example: infer which transitions or
isotopes best explain measured lines. Declare the candidate set, forward
response, noise and calibration uncertainty, and any prior assumptions.
Report ranked hypotheses with goodness of fit and sensitivity to assumptions.
Include ambiguous and out-of-model fixtures, and allow several plausible
answers or no adequate explanation.

Done when reproducible synthetic fixtures and held-out reference measurements
check ranking, ambiguity and abstention, with uncertainty, gas and wall time
recorded under the solution standard.



===== YOUR PLAN =====
**Objection ledger**

- **Reference admissibility — conceded.** The observable for the catalogue check is the evaluated feature *as published*. Its listed uncertainty is not an uncertainty budget for transferring it to an at-rest lamp. No physical pass or miss from that check.
- **Rank and correction sign — fixed.** Add a nonzero independent correction and test all four signed residuals, scores, ranks and decisions at every calibration setting against a separate arithmetic oracle.
- **Split independence — conceded.** The sealed synthetic split tests conformance, not generalization. Two labels behind identical coarse readings count as one distinct scorer input.
- **Execution limits — fixed in the contract, not yet verified on hardware.** Pin and test the launcher, stage only allowlisted bytes, enforce isolation and limits, and retain every trial disposition.

## Revised benchmark: `balmer-inverse/v1`

**Question and response.** Given one line position, which of four neutral-protium emission families at rest are consistent with it? The roster is exactly \(n\to2\) for \(n=3,4,5,6\) (α, β, γ, δ). Input is **vacuum wavelength in nm**. Reject air, unspecified medium, frequency, or pixel coordinates; do not infer units from magnitude. Known cross-family blends and unbounded frame corrections are unsupported. An unrecognized coincident emitter is indistinguishable by position alone.

Compute binary64 templates \(p_n=10^9(1+1/q)/[R_\infty(1/4-1/n^2)]\) nm. The only physical constants are CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(q=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). These adjusted inputs are exposed, not proven target-excluded. No fitted offsets, catalogue wavelengths, level tables, component weights or intensity priors in templates. This is a gross-structure response, not an exact unresolved-doublet centroid.

**Decision.** For raw position \(x\) and independently estimated instrument offset \(c\) (instrument minus standard), use \(y=x-c+s\). Run \(s=0,-0.020,+0.020\) nm; stresses are alternative fixed biases, not extra observations or uncertainties. Set \(d_n=p_n-y\); rank all four by increasing \(|d_n|\), reporting exact score ties jointly, then printing in \(n\) order. Equal priors conditional on roster membership; no membership prior or posterior odds.

Freeze use tolerance \(\epsilon=0.100\) nm. Use \(U_n=2u(d_n)+\sum B_i\), where \(u(d_n)^2=J\Sigma J^\top\) for the signed difference, and \(B_i\) are separately justified absolute bounds. For unknown correlations use the conservative sum of absolute sensitivity-weighted standard uncertainties; unknown magnitudes preclude certification. Do not double-count evaluator, rounding or calibration contributions. Gross-structure mismatch is tested against \(\epsilon\), not fitted away.

Pass if \(|d_n|+U_n\le\epsilon\); miss if \(|d_n|-U_n>\epsilon\); otherwise unresolved. Return all non-misses: `unique` requires one pass and three misses; `ambiguous` requires multiple non-misses; `none` requires four misses; an unresolved singleton gets `abstain` with that candidate retained. Incompatible metadata gets no physical decision. Report every stress result; withhold unconditional identification if status or plausible set changes. `none` excludes only this roster at this tolerance.

**Synthetic tests.** Constants are exact generator definitions. Model independent Gaussian repeatability and zero-point estimation errors, each with standard uncertainty 0.005 nm (zero point shared within a calibration group). Use fixed test realizations, not sampled accuracy estimates. Unless stated, \(c=0\), rounding bound zero.

| Public input (nm) | Required result |
|---|---|
| \(x=p_4+0.145,\ c=+0.080\) | Unique β at all settings. Worst pass margin uses \(0.085+0.01414214<0.100\); ignoring or adding \(c\) fails. |
| \(x=420\), nearest 30 nm, \(B=15\) | Rank δ, γ, β, α; plausible {γ, δ}, neither certified. Rank measures distance to the **printed center**, not resolution within the bin. |
| \(x=550\) | `none` |
| \(x=p_4+0.085\) | Nominal unique β; \(s=+0.020\) gives unresolved singleton, hence calibration-sensitive abstention. |
| Fine α input tagged `air` | Unsupported |

Reserve eight assessor-ordered conformance rows: one \(p_n\pm0.010\) per family, one 420 nm rounded reading generated from each of γ and δ, and absent fine readings at 520 and 580 nm. Seal signs, permutation, truth and hashes before execution. Require four unique identities, the same two-member set twice, and two empty sets, at all settings. Seven distinct scorer inputs; no claim of seven independent acquisitions. Separately implement a 50-digit stdlib `Decimal` oracle from the contract and serialized inputs, without importing scorer code. Require absolute agreement within \(10^{-9}\) nm for templates, corrected centers, residuals, scores and margins; exact agreement for full ordering, statuses, sets and sensitivity flags. Byte replay alone is not correctness.

**Reference check, after freeze only.** I checked the [NIST ASD v5.12 (2024) all-vacuum H I output](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on). Select only bare principal-number configurations with blank terms. These are evaluated **observed** wavelengths, not Ritz values; [ASD help](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) specifies one-standard-deviation uncertainties.

| Family | Vacuum nm ± listed uncertainty | Acquisition / evaluation reference |
|---|---|---|
| α | 656.460 ± 0.003 | Mitchell (1947), eclipse; L7400c29, systematic shift corrected |
| β | 486.271 ± 0.005 | Dyson (1906), eclipse; L7439c30, wavelength scale revised |
| γ | 434.1692 ± 0.0006 | Wood (1922); L7436c29, systematic shift corrected |
| δ | 410.2892 ± 0.0006 | Same Wood source and correction reference |

Assessor archives query, CSV, HTML notes, line-reference comments and reduction provenance with retrievable hashes. Fail closed on mismatch. ASD describes these unresolved entries as pertinent to solar-corona observations; that is not an acquisition description for Wood. All share Kramida’s evaluation; deeper calibration ancestry is unknown. Report descriptive distances and ranks to published positions only, physical compatibility `unsupported`. No uncontaminated measured holdout is pinned. That criterion requires a separately sequestered acquisition/reduction group with documented frame, calibration and feature uncertainty, independently assigned labels, and output bound before disclosure. The task remains open.

**Execution and receipt.** Apply `nuclear/solutions/v1/template.md`: freeze `nuclear/solutions/v1/balmer-inverse/contract.md` at K; bind scorer, independent checker, launcher, runtime and manifest at F. On `tosh`, stage verified frozen blobs in an empty sandbox, not the synced worktree. Expose only pinned runtime, `score.py` and anonymous stdin; no labels, oracle, catalogue files or network. Use a network namespace, one CPU affinity slot, one process, `python3 -I score.py`, `RLIMIT_AS=128 MiB`, `RLIMIT_CPU=2 s`, and parent monotonic 3 s kill deadline from launch through output and exit. Fail closed if controls unavailable. Per batch of ≤8 readings, record first fresh-process trial and five fresh-process warm-cache trials; all must meet caps, no cold-disk claim.

Separately meter template setup, uncertainty, scoring and ordering under `nuclear/working-decisions.md`’s source-operation schedule; primitive counts and weighted kernel gas mandatory, **uncapped**. Disclose opaque runtime and exclusions; never convert time to gas. Require metered/unmetered decision-byte agreement. Register artifacts at O and receipt at R per template: preserve raw inputs, labels separately, all per-candidate unrounded values and uncertainty components, exposure, hashes, commands, host, timings, exits, timeouts and failures. Independently replay exact canonical decision bytes excluding timing metadata. Report coverage, accuracy, gas and cap outcomes separately. No reference classifier run, hardware result or new-line prediction is claimed.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**The previous blockers are resolved.** The revised benchmark can be frozen for synthetic conformance and a descriptive catalogue check. It cannot close the measured-inference task.

I checked two points that could have reversed that judgment:

- **Calibration and ambiguity:** Using `python3 -c` on the synthetic definitions, I get \(2u=0.0141421356\) nm. For the nonzero-correction β fixture, the worst stress gives \(d=-0.085\) nm and leaves **0.0008578644 nm** inside the pass boundary. Ignoring the correction instead gives a nominal miss. For the 420 nm reading, the center distances are 9.7065, 14.1730, 66.2738 and 236.4696 nm in δ, γ, β, α order. Both δ and γ round to 420 nm. The test therefore distinguishes *ranking the printed center* from *identifying which line produced the reading*. The separate arithmetic oracle now checks both.
- **Reference admissibility:** The [NIST ASD v5.12 H I query (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on) returns the four stated positions, uncertainties and reference codes in the **observed vacuum wavelength** column. Its note explicitly distinguishes the unresolved features from laboratory component groups. The [Rydberg constant](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [proton/electron mass ratio](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) match CODATA 2022. Reporting distances to the published features without issuing an at-rest physical verdict respects what those records establish. I did not score a reference row or verify the deeper calibration ancestry.

**Remaining objections, all MINOR:**

1. **Do not make external blindness a prerequisite for ordinary held-out credit.** `.tasks/task-nuclear-measurement-inference.md:17–19` asks for held-out measurements; `nuclear/solutions/v1/template.md:83–86` requires external evidence of output before disclosure specifically for **blind** credit. A genuinely unused acquisition group, with its selection and exposure documented, could test held-out performance without proving external blindness. The distinction does not rescue the present four rows: they were inspected during design. Keep the measured cell open, but do not impose the stronger requirement on every future attempt.

2. **The fixtures do not test the equality branches.** Replacing `≤` by `<` at the pass boundary, or `>` by `≥` at the miss boundary, would survive the listed end-to-end fixtures. Add two predicate-level tests using exactly representable binary64 operands: test \((|d|,U,\epsilon)=(0.0625,0.0625,0.125)\) for `pass`, and \((0.1875,0.0625,0.125)\) for `unresolved`. Those are unit tests of the comparator, not a change to the 0.100 nm science tolerance. Also reject missing, negative or nonfinite uncertainty before comparison; missing information should not be reported as spectroscopic ambiguity.

3. **Practical risk is launcher availability, not spectroscopy cost.** `tools/README.md:9–15,28–32` supports the choice of Linux `tosh` but not the availability of the requested namespace controls; the normal sync includes untracked files. Preflight the actual frozen launcher there with a harmless dummy batch. Verify that the scorer cannot read a controller-only sentinel and that a timed-out child is reaped and its trial retained. I have not verified those controls or caps on `tosh`. The plan’s fail-closed rule is enough: a launcher failure is an execution failure, not evidence against the line model.

The principal trust risk is presenting “eight held-out rows passed” without saying **synthetic, seven distinct inputs, no held-out acquisition**. Keep those facts together in the result headline, as well as in the receipt. With that scope, I find no reason to delay freezing the benchmark or to broaden the roster.

VERDICT: NO-BLOCKING-OBJECTIONS