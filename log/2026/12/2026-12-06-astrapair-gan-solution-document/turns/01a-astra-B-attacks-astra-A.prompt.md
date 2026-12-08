You are side B (astra-B); the other side is astra-A.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
**Adopt `solution/v1` as a document format; keep the scoring rules UNRATIFIED.** The comparison key is the **frozen contract**, not the problem name. The evidence unit is one contract × method revision × attempt. Store `nuclear/solutions/v1/receipt.md` (blank template) and `nuclear/solutions/v1/examples/toy-centroid/` (one contract, two filled receipts and their fixtures). Use ordinary Markdown, Git objects and, for external bytes, a retrievable locator plus SHA-256. No database, receipt parser or new ledger.

### One contract, shared by reference

Require case ID/revision, system and domain cell, use, observable, permitted inputs, reference or sealed reference-selection procedure, observation-group IDs, accepted output form, comparison calculation and use tolerance. Specify units **and quantity definitions**: e.g., frequency versus angular frequency, final minus initial, isotope order, component versus centroid, included components, weights and normalization. “Hz” alone fixes none of those. Freeze conversions, uncertainty procedure, resource caps (or explicitly `uncapped`), charged phases, workload, host class and timing statistic/protocol. For sets, intervals or distributions, freeze their comparator rather than silently scoring a midpoint. A different observable, roster or comparator means a new contract revision.

### Blank receipt: six required rows

Each row takes facts or an immutable pointer to them. A Git pointer is a full commit plus repository path; an external digest without accessible bytes is not a replay package. Never use a blank to mean zero.

|Row|Required content; conditional detail|
|---|---|
|Identity and disposition|Format and policy revision, contract pointer, method/revision, unique attempt ID, predecessor if retry, route/run state, limitations. For `no-route`, cite the searched model revision/section and the missing mapping to the requested observable. Distinguish `not-run`, `run-error`, `no-reference` and `incomparable`; retain partial artifacts. No-route is neither a numerical miss nor zero cost.|
|Recipe|Model, hypotheses, derivation or algorithm; actual input roles, values/units and byte pointers; implementation, environment/lock, build flags, cwd and exact build/run/reduce/check commands, seeds and precision as applicable. For an execution, include actual executable/script digest, platform, CPU/device, OS, compiler/runtime, libraries and threads. For no execution, say so.|
|Ancestry and selection|Trace **both** inputs and reference through editions, adjustments and reductions to original observation IDs/groups. Include training/fit and held-out rosters, choice of method, parameters, reductions, stopping rule and threshold, who/what had target access and when. Mark unknown edges. Distinguish target adjustment, exposure and disclosure; exact cancellation needs a proof for this observable. Shared observations are one group, not independent wins. Blind status additionally requires an external witness of the frozen output before first disclosure.|
|Registration and artifacts|Freeze and output commits, run manifest, raw stdout/result or failure log, comparison/check evidence, all with immutable locators. Derivation and same-model cross-check each get a state and supporting pointer if claimed. ILK checker revision and ledger record/build identity if used: this checks implementation, **not agreement with nature**.|
|Accuracy facts|For a scalar, preserve full-precision prediction \(p\), reference \(r\), signed \(d=p-r\) in common units, uncertainty components, covariance/sensitivities or justified conservative bounds, and the reduction to margin \(U\). For direct scalar uncertainties, \(u_d^2=u_p^2+u_r^2-2\,\mathrm{cov}(p,r)\); use \(U=2u_d+\sum B_i\) without counting any contribution twice. Unknown correlation is not independence. Record missing uncertainty as unknown unless a justified bound replaces it. With valid registration/replay, pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), else unresolved. Broken integrity invalidates credit, not the raw output.|
|Delivery facts|Per cap: limit, units, measured quantity, statistic and state. Link the gas schedule and executed primitive counts **by type and phase** (including setup/tables), counts-to-total calculation and opaque/unmetered work. Link ordered raw **unmetered** cold and warm trials, units, timer boundaries, reset/warmup, repetition count, exit/timeout status and host conditions. No clock-to-gas conversion. Missing trials leave that cap unknown; incomparable hosts do not yield a speed ranking.|

### Verify order on the coordinator; verify bytes where consumed

1. Commit the contract, reference identity/selection, method, allowed files, commands and policy before comparison (`F`; methods may have separate freezes descending from the same contract). Derive a SHA-256 file manifest from committed blobs, not a dirty checkout. Pin external inputs separately.
2. Run only from an isolated copy of the declared files and dependencies. `tools/README.md` says rsync includes untracked changes, excludes `.git`, and preserves build products. On the host verify the manifest **before** use, clean-build or verify the pinned binary, and return the verified manifest, build identity, raw output and trials. Rehash fetched artifacts. A coordinator HEAD string in host stdout proves nothing about consumed bytes.
3. Commit output (`O`) before committing comparison/receipt (`C`); the receipt need not name its own commit. On the coordinator require distinct commits and `git merge-base --is-ancestor F O` and `git merge-base --is-ancestor O C` (substitute full IDs); resolve the named paths and verify digests and unchanged frozen recipe. Ancestry alone is insufficient. Preserve every failure; a bug fix gets a new freeze/attempt with prior exposure carried forward. Neither commit dates nor a rerun can establish blindness.

### Filled pair to ship (authored fixtures, not run reports)

`toy-centroid/contract.md`: cell `T/1`, two component coordinates \(x,x+4\) in toy ticks, weights \(3,1\); report their weighted centroid, not their separation. Allowed generator input `x.txt` is ASCII `8\n`; exact integer arithmetic. Authored oracle `ref.txt` is `9\n`, by the same generator specification, group `toy-G`; all methods and the illustrative \(\epsilon=1\) tick were selected with the fixture visible. No physical uncertainty or measurement. No gas cap; illustrative warm-median cap 10 ms, three unmetered warm trials after one cold invocation on the same host. No timings supplied.

* `weighted-01.md`: direct weighted sum. Fixture command `python3 -c 'x=int(open("x.txt").read()); print((3*x+(x+4))//4)'` from the example directory; division is exact here. Expected `weighted.out` = `9\n`; \(d=0,\ U=0\) for the exact fixture. Arithmetic lies inside the toy gate.
* `single-01.md`: dominant-component approximation to **the same centroid**, not a redefinition of the target. Command `python3 -c 'print(int(open("x.txt").read()))'`; expected `single.out` = `8\n`; \(d=-1\). Deliberately incomplete: no submitted error budget; \(U=\text{unknown}\), so equality of absolute residual and tolerance cannot certify it.

Both receipts reference the same committed fixture inputs/reference and their own expected-output bytes. Both say `fixture only; no host execution`, public lookup/selection exposure, no fitted parameter, no independent cross-check, no blind or empirical credit, gas/trials unavailable, timing cap unknown. Expected bytes are not captured stdout. Publish actual Git locators when the fixtures are committed; do not manufacture registration history.

**Cheapest acceptance test:** review this pair on paper, then replay the two commands in a clean fixture checkout and `cmp` against the committed outputs. Require another reader to recover the sign, the shared group, the unknown cap and the incomplete margin without asking the author. Reject v1 if a swapped input byte, post-output freeze, missing trial, or different centroid can silently earn the original credit.

New policy labels, tolerances, gas weights and statistics can be applied retrospectively **only** to preserved sufficient facts, tagged as rescoring, never retroactive preregistration. New primitives, hardware, trial protocols, missing covariance evidence or unrecorded components need new evidence and sometimes a new run; lost blindness needs a new undisclosed target. Report enumerated cells and gaps, not “solved.”

VERDICT: PROPOSAL