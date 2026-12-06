You are side B (astra-B); the other side is astra-A.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
**Objection ledger**

1. **Held-out is not blind — conceded.** An unused acquisition group can earn held-out credit with documented selection and exposure. Only *blind* credit requires external evidence that output preceded disclosure. The four catalogue rows qualify for neither.
2. **Boundary and invalid-input tests — fixed.** Add exact equality tests for both decision boundaries. Reject invalid uncertainties before ranking; missing evidence is not spectroscopic ambiguity.
3. **Launcher availability — conceded; preflight required.** Test isolation, deadline enforcement, child reaping and failure capture on `tosh` before admitting a benchmark trial. Those controls are not yet verified.

## Benchmark to freeze: `balmer-inverse/v1`

**Scope.** Given one rest-frame **vacuum wavelength in nm**, identify which, if any, of four neutral-protium Balmer emission families are consistent with it: α \(3\to2\), β \(4\to2\), γ \(5\to2\), δ \(6\to2\). Reject air wavelengths, unspecified media, frequencies, pixels, known cross-family blends and unbounded frame corrections. A position consistent with one family does not exclude a coincident emitter outside the roster.

**Templates and exposure.** Use the reduced-mass Rydberg response in binary64:
\[
p_n=\frac{10^9(1+1/q)}{R_\infty(1/4-1/n^2)}\ {\rm nm}.
\]
The only physical constants are CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(q=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). They are adjusted, exposed inputs, not demonstrably independent of hydrogen spectroscopy. No fitted offsets, catalogue positions, fine-structure tables, component weights or intensity priors enter the scorer. The formula gives a gross-structure position, not an exact unresolved-doublet centroid.

**Ranking and decision.** Let \(x\) be the raw position and \(c\) an independent calibration estimate defined as *instrument minus standard*. Compute \(y=x-c+s\) for \(s=0,-0.020,+0.020\) nm. The latter two settings are bias stresses, not additional observations or uncertainties. Rank all candidates by increasing \(|d_n|\), where \(d_n=p_n-y\); give exact ties equal rank and display them in \(n\) order. Priors are equal conditional on roster membership; no membership probability or posterior odds are asserted.

Freeze the use tolerance at \(\epsilon=0.100\) nm. For each signed difference use \(U_n=2u(d_n)+\sum_i B_i\), with \(u^2=J\Sigma J^\top\) and separately justified absolute bounds \(B_i\). For unknown correlations use the conservative sum of absolute sensitivity-weighted standard uncertainties. Do not double-count calibration or rounding, or add model discrepancy to excuse a miss. Missing, negative or nonfinite uncertainty, invalid covariance or nonfinite operands yield `unsupported`, not a plausible set.

| Candidate verdict | Test |
|---|---|
| Pass | \(|d_n|+U_n\le\epsilon\) |
| Miss | \(|d_n|-U_n>\epsilon\) |
| Unresolved | Otherwise |

Retain all non-misses. One pass and three misses means `unique`; multiple retained means `ambiguous`; four misses means `none`; one unresolved singleton means `abstain`, naming the survivor. Report every setting and withhold unconditional identification if the status or set changes. `none` excludes only the declared roster at this tolerance.

**Synthetic conformance.** Treat constants as exact generator definitions. Model independent Gaussian repeatability and calibration-estimation errors, each with standard uncertainty 0.005 nm; the latter is shared within a calibration group. Use fixed realizations, not estimated success rates. Unless specified, \(c=0\) and \(B=0\).

| Public input | Required result |
|---|---|
| \(x=p_4+0.145,\ c=+0.080\) nm | Unique β throughout. Worst pass slack is \(0.100-0.085-2\sqrt{2}(0.005)=0.0008578644\) nm. |
| 420 nm, rounded to nearest 30 nm, \(B=15\) nm | Rank δ, γ, β, α; retain {δ, γ}, neither certified. Center distance ranks the printed reading, not the emitters within its bin. |
| 550 nm | `none` throughout |
| \(x=p_4+0.085\) nm | Nominal unique β; \(s=+0.020\) gives unresolved β alone. Flag sensitivity. |
| Fine α tagged `air`; separate inputs with missing, negative and nonfinite uncertainty | `unsupported` for each |

Unit-test the shared comparator with exactly representable \((|d|,U,\epsilon)\): \((0.0625,0.0625,0.125)\) must pass; \((0.1875,0.0625,0.125)\) must be unresolved. These tests do not replace the science tolerance.

Reserve eight assessor-ordered rows: one \(p_n\pm0.010\) per family, a rounded 420 nm reading generated once from γ and once from δ, and fine readings at 520 and 580 nm. Seal signs, order, truth and hashes before execution. Require four correct unique identities, the same two-member set twice and two empty sets at every setting. An independent 50-digit stdlib `Decimal` oracle, reading the serialized inputs without importing scorer code, checks every template, corrected center, signed residual, score and margin to \(10^{-9}\) nm absolute, and every ordering, verdict, set and sensitivity flag exactly. Report together: **synthetic conformance; eight reserved rows, seven distinct inputs, no held-out acquisition**.

**Exposed catalogue check, after freeze.** The [NIST ASD v5.12 H I query (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on) gives these evaluated **observed vacuum wavelengths**, selecting bare principal-number configurations with blank terms, not Ritz or component rows:

| Family | Published nm ± listed standard uncertainty | Line reference |
|---|---:|---|
| α | 656.460 ± 0.003 | L7400c29, Mitchell |
| β | 486.271 ± 0.005 | L7439c30, Dyson |
| γ | 434.1692 ± 0.0006 | L7436c29, Wood |
| δ | 410.2892 ± 0.0006 | L7436c29, same Wood source |

Archive query, exact table bytes, notes and reduction references before comparison; fail closed on mismatch. Report descriptive distances and ranks only. ASD describes the unresolved positions as pertinent to solar-corona observations; its listed uncertainties do not bound transfer to an at-rest lamp. All share an evaluation; deeper calibration ancestry is unknown. No reference row was scored here. **The measured cell remains open:** it needs an unused acquisition/reduction group with documented selection, frame, feature definition, independent labels, calibration, uncertainties and exposure. External pre-disclosure proof is additional for blind credit only.

**Execution and receipt.** Follow `nuclear/solutions/v1/template.md`: freeze `nuclear/solutions/v1/balmer-inverse/contract.md` at K; bind implementation, independent checker, launcher, runtime and manifest at F. On Linux `tosh`, stage verified allowlisted blobs outside the synced worktree. Preflight the frozen launcher with harmless probes: controller sentinel unreadable, network isolated, limits active, forced timeout killed and reaped with its failure record retained. Failure blocks execution, not spectroscopy.

Expose only pinned runtime, `score.py` and anonymous stdin. Run `python3 -I score.py`, one process on one CPU, 128 MiB address-space limit, 2 CPU seconds, 3 s monotonic launch-through-exit deadline per batch of ≤8. Require every unmetered trial within caps: first fresh process, then five fresh processes with warm caches; no cold-disk claim.

Meter setup, uncertainty, scoring and ordering separately under `nuclear/working-decisions.md`; record primitive counts, weighted kernel gas **uncapped**, exclusions and opaque work. Never convert time to gas. Require metered/unmetered decision-byte agreement. Register outputs at O and receipt at R; preserve raw inputs, uncertainty components, separate truth, per-candidate unrounded results, provenance, commands, hashes, host, ordered timings, exits and every failure. Independently replay canonical decision bytes excluding timing metadata. Report accuracy, coverage, exposure, gas and cap compliance separately. No hardware pass, measured identification or prediction of new lines is claimed.

VERDICT: REVISED