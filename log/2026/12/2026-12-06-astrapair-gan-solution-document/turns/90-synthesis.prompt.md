You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
### Objection ledger

- **Substituted reference — conceded and fixed.** Validate each assessment against the reference authorized for its cell *before* comparing assessments. Equal values, equal bytes, or two receipts making the same substitution do not establish authorization. A wrong reference invalidates the affected accuracy claim, not the prediction or independently supported costs.
- **Receipt introduction — conceded and fixed.** Ancestry alone does not show what a commit introduced. Inspect the receipt at its claimed introduction commit, verify its binding to the output, and check that the receipt path was absent from its parents.

### V1 decision

Put the blank template at `nuclear/solutions/v1/receipt.md` and the filled pair under `nuclear/solutions/v1/examples/toy-centroid/`. Use **one frozen contract per case revision and one Markdown receipt per method attempt**, including failures. Store raw evidence once; link it by repository, full commit and path, or retrievable locator plus SHA-256. No new ledger. The format is v1; the working interpretation remains **UNRATIFIED**.

**Freeze once in `contract.md`:** case ID/revision, intended use, observable, domain and cell roster; permitted inputs; accepted output form, units and conversions, sign/subtraction order, component selection and normalized centroid weights if applicable. Freeze the reference record or sealed selection procedure, use tolerance, uncertainty rule and accuracy comparator. Separately specify the comparator for replayed outputs, workload, charged phases, gas schedule, eligible platform, timer boundaries, trial/failure protocol and each cap or `uncapped`.

**Authorize, then pair.** Resolve a sealed selection once for the cell; append its realization without editing the freeze. Check each assessment’s selected observation IDs, editions, reduction and resulting bytes against the fixed record or that authorized realization. Only then pair assessments matching contract snapshot **and path**, cell and realization. Two assessments valid for different cells remain valid individually, not as a pair.

### Blank receipt

| Heading | Required content |
|---|---|
| **Identity and disposition — always** | Format and working-rule revisions, contract locator, cell, method revision, attempt ID, predecessor if retry, status, reason and limitations. `no-route`: cite searched source/revision and missing map to the observable. `not-run`: say why. Neither implies zero cost or a numerical miss. |
| **Evidence states — always** | Give separate states for conditional derivation, independent same-model check, target adjustment, exposure, registration/replay, accuracy and each cap. Mark missing or inapplicable evidence with a reason. Link any ILK checker revision, ledger key and build identity: they test implementation, not nature. |
| **Recipe — for a route** | Model, hypotheses, algorithm or derivation, pinned inputs and dependencies, cwd and exact build/run/reduce/check commands, precision, flags, threads and seed or determinism. For execution record actual build/script identity, hardware/device, OS/runtime/libraries, exits and output or surviving failure logs. |
| **Ancestry — for assessment** | Trace both inputs and reference through source editions, units, reductions and adjustments to observations and independent groups. Identify fit and holdout sets and data seen when selecting inputs, model, thresholds, stopping and reference. Unknown ancestry is not target exclusion. Count shared observations once. |
| **Difference — for an authorized comparison** | Preserve full-precision prediction \(p\), reference \(r\), and signed residual \(d=p-r\) in contract units. Record uncertainty components, sensitivities, covariance or justified conservative bounds. For scalars, \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\); unknown covariance is not zero. With \(U=2u_d+\sum B_i\) and no double counting, pass arithmetic if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. Unknown margin cannot certify agreement. |
| **Resources — for execution** | Link distinct executed primitive counts by phase and precision, including setup/tables; give schedule and total or identify opaque work. Link ordered unmetered cold/warm samples, units, resets, conditions and exits/timeouts. Bind answer, counted run and each timed trial to method entry point, build, consumed inputs, workload and output. Verify replay agreement outside the timer; instrumented builds may differ. No clock-to-gas conversion. |

### Registration and byte checks

1. On the coordinator register the contract, implementation, commands, pins and expected artifact roster at attempt freeze `F`. Derive the input manifest from committed blobs and pinned external bytes. On the host, stage only allowlisted files in a fresh directory, verify hashes before use, and clean-build or verify the executable. `tools/ilk-remote:75–79` syncs working files without `.git` and may preserve builds.
2. Return the attempt ID, full `F`, consumed hashes, actual builds and produced artifact hashes. Fetch to fresh paths and independently verify roster and bytes before cleanup. A zero command exit does not prove successful fetch (`tools/ilk-remote:120–138`).
3. For registered credit require `git rev-list --parents -n1 O` to report exactly `O F`. Check that `O` introduces the declared fresh attempt-output path, absent throughout `F`’s history, and that `git diff --name-status F O` contains only declared artifacts. Require a distinct receipt commit `C` descending from `O`; read `C:receipt-path`, check its attempt, `O`, output path and digest against the bytes at `O`, and verify the receipt path absent in every parent of `C`. Preserve violations without registration credit. This proves repository order, not blindness; blind credit needs external evidence binding output before disclosure.

### Filled synthetic pair

`T/1`, cell `x8`: `x.txt` contains ASCII `8\n`. Components \(a=x,\ b=x+4\) in ticks; estimate the signed centroid \((3a+b)/4\) as one integer line. The authorized reference is the example’s `ref.txt`, toy record `G/1`, containing `9\n`. Replay is byte-exact; illustrative use tolerance is one tick. Inputs and reference are exact toy definitions, openly selected with both methods and threshold; no physical observations, fit or holdout.

Toy caps: source gas ≤7 including setup; median of exactly three successful warm calls ≤8 ms after one cold call. Same idle single-thread host, fresh process for cold, same process for warms; include setup, exclude parsing, serialization and checking; no discarded trials. **These are authored reducer fixtures, not host measurements.**

| Receipt | Replay from example directory | Expected assessment | Resource fixtures |
|---|---|---|---|
| `weighted-01.md` | `python3 -c 'x=float(open("x.txt").read()); b=x+4; print(int((3*x+b)/4))'` | `9\n`; \(d=0,\ U=0\) | Setup add; kernel multiply, add, divide: gas 7. Cold 40; warm 6, 8, 14 ms: median 8. |
| `dominant-01.md` | `python3 -c 'x=float(open("x.txt").read()); print(int(x))'` | `8\n`; \(d=-1,\ U=0\); dominant-component approximation | No charged arithmetic: gas 0. Cold 30; warm 5, 7 ms: **incomplete**, no wall-cap decision. |

Link expected outputs, count records and trial records in each receipt; bind each supplied fixture result to its own method and expected bytes. Both residuals satisfy the toy predicate. Neither receipt earns empirical, registration, independent-check or measured-performance credit.

**Acceptance and relabelling.** Substitute a different record containing `9\n` in one receipt, then in both: deny accuracy for every substituted assessment and deny the paired comparison, preserving valid execution evidence. Reassess stored predictions against the authorized record and its covariance without rerunning the solver. Swap a timed output: deny that wall-cap claim. Do not fill the missing warm trial. New thresholds, gas weights or statistics may be applied retrospectively where raw facts suffice, never backdated. Missing ancestry or covariance needs evidence; unrecorded operations, changed hardware or changed timing boundaries need new trials. Lost blindness needs a new undisclosed target. Report enumerated cells, independent groups, precision, caps and gaps—not “solved.”

VERDICT: REVISED


===== PLAN B (astra-B) =====
### Objection ledger

- **Artifact identity versus replay agreement — conceded and fixed.** Verify hashes to recover the original bytes. Separately, rerun the frozen recipe and compare its output to the original under a registered replay comparator. Default: exact output bytes. The physical use tolerance is not a replay tolerance.
- **Registration without an executable — conceded and fixed.** Register an implementation **or** the inspected source, known route if any, and precise gap. Neither `no-route` nor `route-known/not-implemented` requires a dummy run.
- **Earlier order, retrieval and disclosure objections — fixes retained.** Require a new attempt-bound execution record, verify fetched artifacts before cleanup, and account for every planned resource trial. Mark authored resource rows as synthetic in the files themselves.

### V1 decision — UNRATIFIED

Use `nuclear/solutions/v1/template.md` with two fillable sections: **contract**, completed once per case revision, and **receipt**, completed once per method × attempt. Two methods are comparable on a cell only if their receipts point to the same frozen contract, cell and realized reference reduction. Keep every predecessor, including failures. Store raw evidence once; link it by `full-commit:path` or retrievable locator plus SHA-256. No new ledger or service is needed.

| Required section | Fields |
|---|---|
| Contract: question | Case ID/revision, intended use, system, states and enumerated domain cells; observable, native and accepted output forms, units and conversion constants, operand order/sign, component or centroid and weights. Mark inapplicable conventions explicitly. |
| Contract: rules | Allowed inputs; fit, holdout and selection rules; reference edition, reduction and observation groups, or a sealed acquisition rule. Freeze physical comparator, use tolerance and margin rule. Freeze resource workload, schedule, charged phases, timing boundaries, eligible hosts, trial count, statistic and inclusive caps, or state `uncapped`. |
| Receipt: identity and route | Format/policy revisions, contract pointer and cell, method/source revision, attempt ID and predecessor, registration evidence, model, assumptions, derivation or algorithm, limitations and disposition. Distinguish `no-route` (name the missing map to the observable), `not-implemented`, `not-run`, `execution-failed`, `incompatible-output` and `no-reference`. None by itself means an accuracy miss. |
| Receipt: ancestry and claims | For actual inputs **and reference**, record `item ← parents [role, edition, locator]` through adjustments and reductions to observations, definitions, synthetic leaves or explicit unknowns. Include data seen in choosing case, model, parameters, tolerance and reported attempts. Record target adjustment, exposure, disclosure, derivation, independent same-model check, accuracy and each resource separately. Shared observations count once; exact cancellation needs proof. ILK checker evidence concerns implementation, not agreement with nature. |

**Conditional on execution:** Link raw inputs, output or failure log, exit status, cwd, build/run/check commands, executable and dependency identities, flags, precision, seeds, threads, hardware and software. Record independent replay evidence and its comparison to the original output. If exact bytes are inappropriate, register the parser, fields, norm and numerical replay limit **before execution**. A broken replay invalidates registered accuracy credit; absent evidence leaves it unresolved.

Every execution owes a resource disposition, even if uncapped. Link executed primitive counts by precision and phase, problem-specific setup/table charges, exclusions and schedule revision. Opaque uncounted work prevents an exact total. Link ordered **unmetered** cold/warm samples with units, warmup, status and timeout; account for missing, lost and failed trials. Bind metered and timed builds to the same inputs and workload and compare outputs. No timing-to-gas conversion.

**Conditional on a comparable result:** Retain unrounded prediction \(p\), reference \(r\), signed residual \(d=p-r\), uncertainty components, sensitivities, covariance or justified absolute bounds. For a scalar, \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\); use \(U=2u_d+\sum b_i\) without double counting. With intact registration and verified replay, pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. Unknown margin is not zero. For other outputs use the frozen native comparator. Report enumerated cells, independent groups, precision, caps and gaps—not “solved.”

### Controller checks

1. On the controller verify `git merge-base --is-ancestor "$C" "$F"`: `C` freezes the contract; `F` freezes the unique attempt, implementation or inspected-source gap, inputs, recipe, replay comparator and expected artifact roster. Resolve each link at its declared snapshot, never at branch tip.
2. For execution, require `git rev-list --parents -n1 "$O"` to yield exactly `O F`. Verify the attempt record was absent at `F`, added at `O`, and binds ID, full `F`, workload, status and artifact manifest. Identical numerical outputs from different attempts are legitimate; borrowing another attempt’s record is not. Introduce the assessment receipt in a direct child of `O`; for non-runs a receipt after `F` suffices. Keep order violations visible. Git order does not prove blindness: require external evidence binding output before first disclosure.
3. `tools/README.md:28–34` documents dirty-file sync, omitted `.git` and persistent builds. Stage allowlisted bytes from `F`, verify their manifest on the host before use, build in a fresh directory and record actual executable/environment identities. Fetch into an empty attempt-specific destination and verify roster and hashes **before** remote cleanup: `tools/ilk-remote:120–138` returns command status, not fetch completeness. Missing trials cannot earn a wall-cap pass. Audit these facts before using `nuclear/policy/score.py`, which consumes rather than verifies replay status.

### Filled synthetic example

Under `nuclear/solutions/v1/examples/toy-centroid/`, `contract.md` defines one cell: positive toy-frequency centroid with component weights 1:3, no conversion. `in.txt` contains `2 6\n`; `ref.txt` separately stipulates `5.25\n`, standard uncertainty `0.125`, group `toy-1`. Both are synthetic leaves; no fits or holdout, selection exposed. Toy \(\epsilon=0.5\); replay comparator exact stdout. Kernel gas cap 12 under the pinned working schedule; wall cap 1000 ms on tosh, one thread, inputs loaded, first kernel call cold in a fresh process then five warm calls. Require all six successes; decide by warm median.

Each row denotes a separate **authored fixture receipt, not a host run**. Commands use the fixture directory as cwd.

| Receipt | Route or replay recipe | Expected output; residual |
|---|---|---|
| `weighted-00.md` | Route specified by the contract; implementation absent from registered fixture roster. Not executed. | No output, residual or trials owed |
| `weighted-01.md` | Successor: `python3 -c 'a,b=map(float,input().split());print((a+3*b)/4)' < in.txt` | `expected/weighted.txt`: `5.0\n`; −0.25 |
| `midpoint-01.md` | Equal-weight approximation to the same centroid: `python3 -c 'a,b=map(float,input().split());print((a+b)/2)' < in.txt` | `expected/midpoint.txt`: `4.0\n`; −1.25 |

Diff each recipe’s stdout against its expected file. By stipulation \(u_p=0\), covariance and extra bounds zero, hence \(U=0.25\). The weighted vector exercises the inclusive boundary `0.50`; midpoint exercises the strict miss branch `1.00 > 0.50`. Neither establishes empirical accuracy or an independent solver check.

Label weighted’s `wall.tsv` rows **authored**: cold `1400` ms; warm `800,900,1000,1100,1200` ms, ordered and all `ok`. Expected median: `1000`; deleting one warm row makes the cap unknown. Its authored binary64 kernel row has one multiply, one add, one divide, others zero: charge `6`, or `7` if divide is reweighted from four to five. These test scoring, not Python or tosh performance. I checked the arithmetic locally with Python; no host evidence is claimed.

**Relabelling:** Append a versioned assessment; never overwrite the original. Recompute signs, margins, thresholds, gas weights or trial statistics only where retained evidence suffices. Changed solver inputs, implementation or workload require a new attempt; missing timings or counts require new collection for that credit. No retrospective rule makes an exposed target blind or a post hoc threshold preregistered.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**BLOCKING — “Reject pairing only” is the wrong result for a substituted reference.** The revision fixes agreement *between* receipts, but its acceptance test conflates two checks: **did this attempt use the reference authorized by the contract**, and **did the two attempts use the same reference**? In `T/1`, the contract fixes `ref.txt`. Substituting a different record containing `9\n` preserves the numerical subtraction, not the attempt’s accuracy assessment against the frozen reference. Substituting that record in *both* receipts is the sharper test: the pairwise identity check now succeeds, although neither assessment used the authorized record.

This matters even at exactly equal reference values, not just equal rounded values. For a synthetic stress test, take \(p=r\), \(u_p=u_r=1\), no absolute bounds and \(\epsilon=1\). If the reference shares the prediction’s entire uncertain contribution, covariance 1 gives \(U=0\). An independent reference of exactly the same value and uncertainty has covariance 0 and gives \(U=2\sqrt2\), changing the decision from pass arithmetic to unresolved. I checked the margins with `python3 -c`. The distinction follows directly from `nuclear/working-decisions.md:10–24`: uncertainty belongs to the **difference**, and shared observations matter.

The repair needs one sentence and one negative test, not another manifest. **Validate each assessment against the contract’s fixed reference or its single authorized realization before comparing assessments.** A wrong reference leaves the raw prediction, execution evidence and valid resource claims intact; it does not support an accuracy decision for that cell. Reassess the preserved prediction with the authorized reference and covariance if available—no solver rerun needed. Test a common wrong substitution as well as a one-sided substitution. Reserve “reject pairing only” for two assessments that are each valid for their *own* contract or cell.

**MINOR — make receipt introduction checkable as well as output introduction.** `git merge-base --is-ancestor O C` proves that `C` contains `O` in its history, not that `C` introduced the assessment. An unrelated later commit also satisfies it. At `C`, inspect the attempt-specific receipt and its binding to `O` and the output path; if claiming that `C` *introduced* the receipt, check its addition against its parents. No signature service or remote `.git` is needed. This is repository-order evidence, not a witness to blindness.

**What holds up.** The revised stream bindings prevent pricing the weighted answer with the dominant method’s timed output. Local `python3 -c` gives toy answers `9` and `8`, weighted charge `7`, and complete warm median `8`; two warm samples cannot satisfy the specified three-trial protocol. Those are fixture checks, not host measurements. The remote precautions match `tools/ilk-remote:75–79,120–138`: the host receives working-tree files without `.git`, and successful command exit does not establish successful artifact retrieval. The template, two receipts and linked fixtures are proportionate to the task; neither a framework nor a heavy run on gold would resolve the remaining reference-validity issue.

VERDICT: BLOCKING


===== LAST ATTACK ON B =====
**The three previous objections are resolved.** A merge containing a sibling’s older output record cannot satisfy the revised `O F` single-parent test. Two methods that legitimately print identical bytes can both satisfy it: what must be new is the attempt-bound execution record, not the number. That establishes repository order, not first disclosure. The plan correctly requires separate evidence for blindness.

The retrieval fix also holds up. `tools/ilk-remote:120–138` exits with the saved command status even if an artifact fetch fails. An empty destination, an expected roster, and digest verification **before cleanup** prevent a stale local timing file from earning credit. Requiring every execution to disclose collected, missing, or lost resource evidence closes the option to omit a slow trial by declining to claim a cap.

I checked the toy arithmetic locally with `python3 -c`: the signed residuals are `−0.25` and `−1.25`. With `U=0.25`, the weighted upper bound is `0.50` and the midpoint lower bound is `1.00`; these exercise the inclusive pass and strict miss rules in `nuclear/working-decisions.md:12–15`. The authored warm median is `1000`; the two kernel charges are `6` and `7`. None of these checks establishes tosh performance. No host run is needed to adopt the document standard.

**MINOR — Separate artifact identity from replay agreement.** Hashes answer “are these the original bytes?” They do not answer “did the independent replay agree?” For the toy, byte-for-byte stdout comparison answers the second question. For a future floating-point method, state the replay comparator or require exact output bytes by default; never silently use the physical tolerance to verify implementation replay. Otherwise two different implementations could both agree with the reference without reproducing each other. `nuclear/policy/score.py:30–46` consumes replay status rather than verifying it.

**MINOR — Make the non-run exception explicit at registration.** The controller checklist says to register an implementation at `F`, but `weighted-00` intentionally has none. Write “implementation snapshot **or** inspected source and reason no executable route/implementation is available.” Keep `no-route` distinct from “route known, not implemented.” Neither needs a dummy executable, host details, or trial files. This keeps the cost of honestly recording a gap lower than the cost of hiding it.

**Practical judgment:** The remaining work is a template, fixture files, and short controller checks—not a new framework or a benchmark campaign. The toy should stay visibly marked *authored* in each receipt, particularly beside the timing rows a reader might quote without their surrounding text. I find no remaining reason to block this as an UNRATIFIED v1.

VERDICT: NO-BLOCKING-OBJECTIONS