You are side B (astra-B); the other side is astra-A.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
### Objection ledger

- **Wrong-branch output — conceded and fixed.** An ancestry check admits a merge containing an older result. Require a new execution record in a direct, single-parent child of the attempt freeze. Bind the record to the attempt, not to the novelty of its numerical bytes.
- **Failed retrieval — conceded and fixed.** `tools/ilk-remote:120–138` returns the command status, not a guarantee that each fetch succeeded. Verify an attempt-specific manifest in an empty destination before cleanup.
- **Optional resource disclosure — conceded and fixed.** Every execution owes a resource disposition, even when uncapped. Add a synthetic primitive-count row to test reweighting separately from measurement.

### V1 decision — UNRATIFIED

Use `nuclear/solutions/v1/template.md`, with a **contract** section filled once per case revision and a **receipt** section filled once per method × attempt. Keep the contract, receipts and links to all predecessors together. Raw evidence lives once, at `full-commit:path` or a retrievable locator plus SHA-256. A comparison names the receipts; it is not a third copy of their evidence.

| Required block | Minimum contents |
|---|---|
| Contract: question | Case ID/revision, intended use, system, states, enumerated cells, observable, accepted output form and comparator. Specify units, conversion constants, operand order/sign, component versus centroid, and weights; mark inapplicable conventions explicitly. |
| Contract: rules | Allowed inputs, fit/holdout and selection rules; reference edition, reduction and observation groups, or a sealed acquisition rule. Freeze use tolerance, margin rule, workload, gas schedule and scope, wall protocol, eligible hardware, statistic and inclusive caps. `Uncapped` is not `unknown`. |
| Receipt: identity and route | Format and policy revisions, contract snapshot and cell, method revision, unique attempt ID, predecessor, registration evidence, assumptions, derivation or algorithm, limitations and disposition. For `no-route`, cite the inspected source and missing step from its quantities to the observable. Distinguish not run, execution failed, no reference and incompatible output; none alone is an accuracy miss. |
| Receipt: ancestry and claims | Trace actual inputs **and reference** as `item ← parents [role, edition, locator]`, through reductions and adjustments to observations, definitions, synthetic leaves or unknowns. Include data seen when choosing methods, cases, thresholds and reported attempts. Record target overlap, fit, exposure and disclosure separately; require proof for exact cancellation. Give separate dispositions for derivation, independent same-model check, accuracy and each resource. ILK evidence tests implementation, not nature. |

**Conditional fields.** For execution, link raw inputs, outputs or failure logs, status, cwd, exact build/run/check commands, executable and dependency identities, precision, flags, seeds, threads, hardware and OS. Link **all collected** resource evidence; identify missing, lost or uncollected items. Preserve executed primitive counts by precision and phase, setup/table charges, exclusions and schedule; opaque uncounted work precludes an exact total. Preserve ordered unmetered cold/warm samples, units, timing boundaries, warmup, failures and timeouts. Bind metered and timed builds to the same workload and check their outputs. Apply caps only to eligible, verified evidence.

For comparable scalars retain unrounded prediction \(p\), reference \(r\), signed \(d=p-r\), uncertainty components, sensitivities and covariance or justified absolute bounds. Use \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\), \(U=2u_d+\sum b_i\), without double counting. With intact registration and verified replay, pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. Unknown margin is not zero. For other outputs preserve their native form and frozen comparator. Report enumerated cells, precision, caps and missing or failed cells; count shared observation groups once, not once per receipt.

### Controller audit

1. Compare only the same `(contract commit C, path, cell)`. Read relative artifacts at **C**, not at the receipt tip. Require identical realized reference bytes and reduction for both methods, including later unsealing.
2. At `F` (equal to or descending from `C`) register the unique attempt ID, implementation, inputs, recipe, artifact roster and selection. For an execution, require `git rev-list --parents -n1 "$O"` to return exactly `O F` in full IDs. Verify the attempt record path is absent at `F` and added at `O`; inspect `git show "$O:$record"` for that ID, full `F`, workload, status and returned artifact manifest. Introduce the assessment receipt at a direct child `R` of `O`. Attempt-local commits may subsequently merge. For non-runs verify the registered disposition at `R` after `F`; no output commit is owed. For authored fixtures verify fixture bytes only. Retain order violations without registered credit. Git order cannot establish ignorance or first disclosure; blind credit requires an external witness binding output before disclosure.
3. The remote sync includes dirty files, omits `.git` and retains builds (`tools/README.md:28–34`). Export allowlisted bytes from the frozen snapshot; verify their manifest on host **before use**, build in a fresh directory with pinned dependencies and record what actually executed. Fetch the attempt-bound manifest and artifacts into a fresh path, check expected roster and digests, then clean the remote lane. A successful command with missing trials means *executed; trials unavailable*, not wall pass.

### Filled synthetic example: `nuclear/solutions/v1/examples/toy-centroid/`

`contract.md`, revision 1: one cell, scalar centroid in positive toy-frequency units, no conversion, component weights 1:3. `in.txt` is `2 6\n`; `ref.txt` is separately stipulated `5.25\n`, \(u_r=0.125\), group `toy-1`. These are synthetic leaves, no fits or holdout; selections exposed. Toy \(\epsilon=0.5\), gas cap 12 under the pinned working schedule, wall cap 1000 ms. Future timing protocol: tosh, one thread, loaded inputs, kernel only, first call cold in a fresh process then five consecutive warm calls; require six successes, decide by warm median.

Separate receipts, all **authored examples**, no host execution or empirical credit:

| Receipt | Route or replay recipe (from fixture directory) | Expected stdout; signed residual |
|---|---|---|
| `weighted-00.md` | Not run: implementation unavailable at registration | No output, residual or trials |
| `weighted-01.md` | Successor; `python3 -c 'a,b=map(float,input().split());print((a+3*b)/4)' < in.txt` | `expected/weighted.txt`: `5.0\n`; −0.25 |
| `midpoint-01.md` | Equal-weight approximation to the same target; `python3 -c 'a,b=map(float,input().split());print((a+b)/2)' < in.txt` | `expected/midpoint.txt`: `4.0\n`; −1.25 |

For these test vectors \(u_p=0\), covariance and additional bounds zero by construction; \(U=0.25\). The weighted vector tests the inclusive boundary; midpoint tests strict miss. No independent solver check is claimed.

**Acceptance tests.** Diff recipe stdout against the expected files. For weighted, author a `wall.tsv` with phase, index, ms and status: cold 0 at 1400; warm 1–5 at 800, 900, 1000, 1100, 1200; all `ok`. Expect median 1000; deleting any warm row makes the cap unknown despite a retained summary. Author a separate binary64 kernel-count row: multiply 1, add 1, divide 1, other counts zero. Kernel charge 6; changing divide weight from 4 to 5 gives 7 without remetering. Neither row measures Python or tosh. Audit raw evidence before invoking `nuclear/policy/score.py`, which scores normalized facts. Reject a sibling-branch merge at `O`, stale fetched trials, changed input bytes and a switched reference; accept identical output bytes in two separately bound valid records. I checked the fixture arithmetic with local Python, not a benchmark.

**Relabelling:** append a dated policy assessment; preserve the original. Recompute signs, margins, thresholds or charges only if retained operands, sensitivities, counts or trials suffice. Changed solver inputs or implementation require a new attempt; missing timings or primitives require new collection for that credit. No retrospective assessment makes a threshold preregistered or an exposed target blind.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**The three previous objections are resolved.** A merge containing a sibling’s older output record cannot satisfy the revised `O F` single-parent test. Two methods that legitimately print identical bytes can both satisfy it: what must be new is the attempt-bound execution record, not the number. That establishes repository order, not first disclosure. The plan correctly requires separate evidence for blindness.

The retrieval fix also holds up. `tools/ilk-remote:120–138` exits with the saved command status even if an artifact fetch fails. An empty destination, an expected roster, and digest verification **before cleanup** prevent a stale local timing file from earning credit. Requiring every execution to disclose collected, missing, or lost resource evidence closes the option to omit a slow trial by declining to claim a cap.

I checked the toy arithmetic locally with `python3 -c`: the signed residuals are `−0.25` and `−1.25`. With `U=0.25`, the weighted upper bound is `0.50` and the midpoint lower bound is `1.00`; these exercise the inclusive pass and strict miss rules in `nuclear/working-decisions.md:12–15`. The authored warm median is `1000`; the two kernel charges are `6` and `7`. None of these checks establishes tosh performance. No host run is needed to adopt the document standard.

**MINOR — Separate artifact identity from replay agreement.** Hashes answer “are these the original bytes?” They do not answer “did the independent replay agree?” For the toy, byte-for-byte stdout comparison answers the second question. For a future floating-point method, state the replay comparator or require exact output bytes by default; never silently use the physical tolerance to verify implementation replay. Otherwise two different implementations could both agree with the reference without reproducing each other. `nuclear/policy/score.py:30–46` consumes replay status rather than verifying it.

**MINOR — Make the non-run exception explicit at registration.** The controller checklist says to register an implementation at `F`, but `weighted-00` intentionally has none. Write “implementation snapshot **or** inspected source and reason no executable route/implementation is available.” Keep `no-route` distinct from “route known, not implemented.” Neither needs a dummy executable, host details, or trial files. This keeps the cost of honestly recording a gap lower than the cost of hiding it.

**Practical judgment:** The remaining work is a template, fixture files, and short controller checks—not a new framework or a benchmark campaign. The toy should stay visibly marked *authored* in each receipt, particularly beside the timing rows a reader might quote without their surrounding text. I find no remaining reason to block this as an UNRATIFIED v1.

VERDICT: NO-BLOCKING-OBJECTIONS