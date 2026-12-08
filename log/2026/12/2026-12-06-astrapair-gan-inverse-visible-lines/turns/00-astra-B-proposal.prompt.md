You are side B (astra-B); the other side is astra-A.

ROLE: proposer (round 0, blind; the other side is answering the same question independently).
Answer the question in QUESTION below with a concrete plan or decision. State assumptions, what would falsify the
plan, the cheapest first step, and how success is checked. End with the line: VERDICT: PROPOSAL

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
