You are side A (astra-A); the other side is astra-B.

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

| Objection | Disposition |
|---|---|
| One frozen selection rule can yield two different targets. | **Conceded.** Compare residuals only after matching the contract snapshot **and path**, cell, and realized reference. Resolve a sealed selection once for the case, not once per attempt. |
| Valid count and timing files can price the wrong answer. | **Conceded.** Bind each stream to its method entry point, build, inputs, workload and output. Verify each output against the answer using the frozen replay comparator, outside the timed interval. A mismatch invalidates the affected cap claim, not the preserved answer. |

### V1 decision

Use `nuclear/solutions/v1/receipt.md` for the blank Markdown template. Beside it, `examples/toy-centroid/` contains `contract.md`, `weighted-01.md`, `dominant-01.md` and linked fixtures. **One contract per case revision; one receipt per method attempt, including gaps.** Store raw bytes once. Link by repository, full commit and path, or by retrievable locator and SHA-256. No registry or new scorer. The document format is v1; the interpretation in `nuclear/working-decisions.md` remains **UNRATIFIED**.

**Freeze in the contract:** case ID/revision, intended use, roster and cell definitions, observable, permitted inputs, accepted output form, units/conversions, sign and subtraction order, component selection and normalized centroid weights where applicable. Specify reference or sealed selection rule, accuracy comparator, use tolerance, uncertainty reduction, and a separate replay comparator for checking repeated computations. Freeze workload, charged phases, gas schedule, eligible platform, timers, trial/failure protocol and each cap or `uncapped`.

**Pairing rule:** both receipts must resolve to the same contract, cell and realized reference record: selected observation IDs/editions, reduction revision and resulting bytes. A matching rounded value is insufficient. For a sealed target, append the common realization after disclosure without editing the freeze. Allowed method-specific inputs can differ. If pairing fails, keep both receipts but publish no paired residual comparison.

### Blank receipt: fields and applicability

| Heading | Required content |
|---|---|
| **Identity and disposition — always** | Format and interpretation revisions; contract locator, cell, method revision, attempt ID, predecessor if retry; status, reason, limitations. For `no-route`, cite the searched revision/scope and missing map to the observable; for `not-run`, say why. Neither owes invented outputs or costs. |
| **Recipe — when a route is used** | Model, hypotheses, derivation or algorithm; pinned inputs, source and dependencies; exact build/run/reduce/check commands and cwd, precision, flags, threads, seed or deterministic status. For execution add actual executable/script identity, hardware/device, OS/runtime/libraries, exits, raw output or surviving failure logs. |
| **Ancestry — for comparison** | Trace input **and reference** values, units, source editions, reductions and adjustments to observation/group IDs. Identify fit and holdout rosters and data seen in selecting parameters, model, preprocessing, stopping, reference and tolerance. Record exposure and disclosure evidence. Unknown ancestry is not target exclusion; shared observations count once. |
| **Evidence states — always, with reasons for gaps** | Separate conditional derivation, independent same-model check, target adjustment, exposure, registration/replay, accuracy and each cap. Link checker evidence if used. An ILK ledger key, checker revision and build identity support a numerical implementation claim, not agreement with nature. |
| **Difference — when output and reference are comparable** | Retain full-precision \(p,r,d=p-r\) in contract units. Link uncertainty components, sensitivities and covariance or justified conservative bounds. For scalar estimates \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\); unknown correlation is not zero. Working margin \(U=2u_d+\sum B_i\), with no double counting. Pass arithmetic if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Unknown \(U\) cannot certify agreement. Use the frozen comparator for other output forms. No reference or incompatible conventions: no accuracy decision. |
| **Resources — for execution** | Link executed primitive counts by phase and precision, setup/tables, weights and totals; opaque uncounted work precludes an exact total. Link ordered **unmetered** cold/warm samples with units, boundaries, reset, conditions and every exit/timeout. For answer, counted run and each timed trial record attempt, entry point/build, input hashes, workload and result locator/digest. Check common method/workload and replay agreement; instrumented and uninstrumented binary hashes may differ. Missing trials are not zeros. No clock-to-gas conversion or cross-host speed claim. |

### Order and byte checks

1. On the coordinator freeze the common contract and register each attempt at its `F`, including implementation, recipe, pins and expected artifact roster. Generate the input manifest from committed blobs and pinned external bytes. On the host, stage only allowlisted files in a fresh directory, verify SHA-256 before consumption and clean-build or verify the pinned executable. `tools/ilk-remote:75–79` syncs working files without `.git` and can preserve builds.
2. Return a manifest binding attempt, full `F`, consumed bytes, builds and produced artifacts. Fetch into a fresh destination and independently verify roster, identities and hashes **before cleanup**: `tools/ilk-remote:120–138` returns the command status, not fetch success.
3. For registered credit require `git rev-list --parents -n1 O` to yield exactly `O F`. Introduce a fresh attempt-output path absent throughout `F`’s history; allow only declared artifacts in `git diff --name-status F O`. A distinct later receipt commit `C` must satisfy `git merge-base --is-ancestor O C`. Read output at `O`, not the branch tip. Preserve failures and violations without registered credit. This proves repository order, not ignorance: blindness needs external evidence binding output before disclosure.

### Filled synthetic pair

Both receipts point to `T/1`, cell `x8`, and the same `ref.txt` (`9\n`), authored from the toy specification, group `toy-G`. Input `x.txt` is ASCII `8\n`. Components \(a=x,\ b=x+4\) in ticks; return signed centroid \((3a+b)/4\) as an integer line. Replay requires identical bytes. Illustrative \(\epsilon=1\) tick. Inputs, methods, reference and threshold are openly selected; no observations, fit or holdout.

Toy caps: source gas ≤7 including setup; median of exactly three successful warm calls ≤8 ms after one cold call. Eligible protocol: same idle single-thread host, fresh process for cold, same process for warms; include setup, exclude parsing, serialization and result checking; no discarded trials. **All resource records below are authored reducer fixtures, not timings or counts from a host.**

| Receipt | `weighted-01.md` | `dominant-01.md` |
|---|---|---|
| Replay (`python3 -c` body, example cwd) | `x=float(open("x.txt").read()); b=x+4; print(int((3*x+b)/4))` | `x=float(open("x.txt").read()); print(int(x))` |
| Expected answer; counted and timed fixture outputs | All `9\n`; \(d=0\) | All supplied outputs `8\n`; \(d=-1\), the known dominant-component approximation error |
| Binary64 count fixture | Setup: one add. Kernel: multiply, add, divide. Gas \(1+1+1+4=7\). | No charged data arithmetic; gas 0. |
| Ordered `ok` trial fixtures, ms | Cold 40; warm 6, 8, 14 → median 8 | Cold 30; warm 5, 7 → **incomplete**, no wall-cap decision |

Keep expected answer, counts and trial records in linked fixture files with method/workload and output bindings. Both exact fixture differences have \(U=0\) and satisfy the toy predicate; neither earns registration, independent-check, empirical or measured-performance credit. I checked the two outputs, weighted sum and complete median with `python3 -c`, not a benchmark.

**Acceptance and relabelling:** replay and `cmp` expected bytes. Substitute a different reference identity of equal value: reject pairing only. Swap only the timed output: deny wall-cap support for that answer. Reject missing warms as complete, changed input hashes and merge-imported registration. Recompute labels, thresholds, weights or statistics retrospectively where preserved facts suffice; cite the new rule, never backdate it. Missing covariance may need documentary evidence; unrecorded operations, different hardware or a new timing protocol require new trials. Lost blindness requires a new undisclosed target. Report enumerated cells, independent groups, precision, caps and gaps—not “solved.”

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING — “Reject pairing only” is the wrong result for a substituted reference.** The revision fixes agreement *between* receipts, but its acceptance test conflates two checks: **did this attempt use the reference authorized by the contract**, and **did the two attempts use the same reference**? In `T/1`, the contract fixes `ref.txt`. Substituting a different record containing `9\n` preserves the numerical subtraction, not the attempt’s accuracy assessment against the frozen reference. Substituting that record in *both* receipts is the sharper test: the pairwise identity check now succeeds, although neither assessment used the authorized record.

This matters even at exactly equal reference values, not just equal rounded values. For a synthetic stress test, take \(p=r\), \(u_p=u_r=1\), no absolute bounds and \(\epsilon=1\). If the reference shares the prediction’s entire uncertain contribution, covariance 1 gives \(U=0\). An independent reference of exactly the same value and uncertainty has covariance 0 and gives \(U=2\sqrt2\), changing the decision from pass arithmetic to unresolved. I checked the margins with `python3 -c`. The distinction follows directly from `nuclear/working-decisions.md:10–24`: uncertainty belongs to the **difference**, and shared observations matter.

The repair needs one sentence and one negative test, not another manifest. **Validate each assessment against the contract’s fixed reference or its single authorized realization before comparing assessments.** A wrong reference leaves the raw prediction, execution evidence and valid resource claims intact; it does not support an accuracy decision for that cell. Reassess the preserved prediction with the authorized reference and covariance if available—no solver rerun needed. Test a common wrong substitution as well as a one-sided substitution. Reserve “reject pairing only” for two assessments that are each valid for their *own* contract or cell.

**MINOR — make receipt introduction checkable as well as output introduction.** `git merge-base --is-ancestor O C` proves that `C` contains `O` in its history, not that `C` introduced the assessment. An unrelated later commit also satisfies it. At `C`, inspect the attempt-specific receipt and its binding to `O` and the output path; if claiming that `C` *introduced* the receipt, check its addition against its parents. No signature service or remote `.git` is needed. This is repository-order evidence, not a witness to blindness.

**What holds up.** The revised stream bindings prevent pricing the weighted answer with the dominant method’s timed output. Local `python3 -c` gives toy answers `9` and `8`, weighted charge `7`, and complete warm median `8`; two warm samples cannot satisfy the specified three-trial protocol. Those are fixture checks, not host measurements. The remote precautions match `tools/ilk-remote:75–79,120–138`: the host receives working-tree files without `.git`, and successful command exit does not establish successful artifact retrieval. The template, two receipts and linked fixtures are proportionate to the task; neither a framework nor a heavy run on gold would resolve the remaining reference-validity issue.

VERDICT: BLOCKING