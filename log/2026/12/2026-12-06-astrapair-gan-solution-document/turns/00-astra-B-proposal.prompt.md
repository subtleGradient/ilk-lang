You are side B (astra-B); the other side is astra-A.

ROLE: proposer (round 0, blind; the other side is answering the same question independently).
Answer the question in QUESTION below with a concrete plan or decision. State assumptions, what would falsify the
plan, the cheapest first step, and how success is checked. End with the line: VERDICT: PROPOSAL

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-solution-document.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# What is the smallest replayable receipt for comparing two methods?

Decide the v1 solution-document standard, not a physical tolerance or a claim
that any case passed. Prior: one frozen case contract shared across methods;
one Markdown receipt per attempt, referencing immutable raw inputs, output
and timing samples rather than copying them. Template and filled synthetic
example belong in `nuclear/`. Keep working rules UNRATIFIED.

Read `.tasks/task-nuclear-solution-standard.md`, `nuclear/working-decisions.md`
and `nuclear/questions/define-solved.md`. ILK tests numerical implementation;
its ledger alone does not compare a model with nature. Host files lack `.git`
after rsync. Prefer a small auditable artifact over a new framework.

Specify required fields versus conditional fields, handling of missing routes,
unit/sign/centroid conventions, input and observation ancestry (incl. selection),
validation of commit order and byte identity, residual and covariance or bound,
caps and raw resource trials. Show two comparable methods under one synthetic
case including a deliberately incomplete attempt; do not use a real measurement
or invent a host run. Identify what can and cannot be relabelled without rerun.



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



===== CONTEXT FILE .tasks/task-nuclear-solution-standard.md =====
---
id: task-nuclear-solution-standard
level: low
status: pending
blocked_by: ["task-nuclear-define-solved"]
---

# Standardize solution documents

Choose a durable location and publish one versioned Markdown template shared
by all cases. Include problem ID and revision, observable and domain, inputs,
units and conventions, model and assumptions, derivation or algorithm,
reference provenance, fit versus held-out data, accepted output form and
tolerance, and known limitations. Record the reproducible command, code and
data revisions, observed error, uncertainty, gas schedule and gas used,
wall-clock timing protocol, and hardware and software details. Link to the
contract, raw results and checker evidence. Put each alternative in its own
receipt under the same case ID; report missing or incomparable results.

Done when a filled example and a blank template show how to reproduce a result
and compare different theories or algorithms under the same question.
