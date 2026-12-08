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
| A merge can make an old result reachable from the freeze. | **Conceded.** Require a fresh attempt record first introduced in a single-parent output commit directly on the freeze. Bind the record to the full freeze ID. This establishes repository order, not ignorance. |
| The approximation’s discrepancy is known exactly. | **Conceded.** Its −1 tick belongs in the residual, not the uncertainty. The incomplete fact is a missing warm trial. |
| Neither example exercises resource reduction. | **Fixed.** Supply authored count and trial vectors with hand-checkable reductions, separate from any claim about observed performance. |
| A successful remote exit can hide a failed fetch. | **Conceded.** `tools/ilk-remote:120–138` returns the command status. Verify the expected artifact roster in a fresh destination before cleanup. |
| Gap receipts appear to owe nonexistent measurements. | **Fixed.** Require identity and disposition for all attempts; other obligations depend on what was attempted and claimed. |

### V1 decision

Use `nuclear/solutions/v1/receipt.md` as the blank Markdown template. Ship `examples/toy-centroid/` beside it: one `contract.md`, two one-attempt receipts, and small raw fixtures. The comparison key is the immutable **case contract**, not its title. Reference bytes by repository, full commit and path, or by retrievable external locator and SHA-256. No new framework. The document format does not ratify the working rules.

**Freeze once per case:** case ID/revision, domain cell and roster, intended use, observable, allowed inputs, reference identity or sealed selection rule, accepted output form, comparator and use tolerance. Define quantity and conversion, sign/order, component selection, centroid weights and normalization. A frequency is not an angular frequency; an isotope difference is not its negative. Freeze uncertainty reduction, workload, charged phases, schedule, caps or `uncapped`, eligible host and trial protocol, including failure handling. Changing the question creates a new contract revision for both methods.

**Blank receipt — headings and applicability:**

| Heading | What to enter or link |
|---|---|
| Identity and disposition — always | Format/policy revision, contract pointer, method revision, unique attempt ID, predecessor if retry, status, reason and limitations. `no-route` requires search scope at the named revision and the missing mapping to the observable; `not-run` requires why. Neither owes executable, residual or cost. |
| Recipe — if attempted | Model, assumptions, derivation or algorithm; inputs and roles; build/run/reduce/check commands and cwd, precision, seed, environment pins, flags. For execution: actual script/binary digest, host/device, OS, runtime/libraries, threads, status and raw artifacts. A failed run owes exit/error and surviving evidence, not a fabricated result. |
| Ancestry — for comparison | Trace inputs **and** reference by source/edition, raw values, units, reductions and adjustments to observation/group IDs. Identify fit and holdout rosters, target-informed choices of model, parameters, reduction, stopping and threshold; record exposure and disclosure evidence. Unknown edges block target-exclusion credit. Count shared observations once. |
| Evidence — for each claim | Freeze/output pointers and integrity status; separate derivation, independent same-model check, target adjustment, exposure, numerical accuracy and cap states. If ILK is used, link checker revision, ledger record and build identity: implementation evidence, not comparison with nature. |
| Difference — for comparable output and reference | Preserve full-precision \(p,r,d=p-r\) in contract units. Record sensitivities and covariance, or justified bounds. For scalar inputs \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\). Working margin \(U=2u_d+\sum B_i\), without double counting. Unknown correlation is not zero. Pass arithmetic if \(\lvert d\rvert+U\le\epsilon\); miss if \(\lvert d\rvert-U>\epsilon\); otherwise unresolved. Unknown margin cannot certify agreement. For non-scalars use the frozen comparator. `no-reference` or incompatible conventions give no accuracy decision. |
| Resources — for execution | Link schedule, executed counts by primitive, precision and phase (including setup/tables), weighted sums and opaque work; no exact total across unknown work. Link ordered **unmetered** cold/warm trials with units, timer boundaries, reset/warmup, conditions and every exit/timeout. Report each cap separately. Missing evidence is unknown, not zero; no gas from clocks or speed ranking across incomparable hosts. |

**Registration and byte checks.** On the coordinator register attempt ID, common contract, recipe, dependency pins and expected artifact roster at `F`, before comparison. Build the input manifest from committed blobs and pinned external bytes. Since rsync sends working files but not `.git` and can preserve builds (`tools/ilk-remote:75–79`), execute from a fresh allowlisted directory, verify SHA-256 there before consumption, clean-build or verify the pinned executable. Return an attempt manifest naming the ID, full `F`, consumed hashes, executable and produced hashes. Fetch to a previously absent attempt destination; verify identity, roster and hashes independently of exit status before removing the remote lane. Failed retrieval means “raw evidence unavailable” for affected claims.

For registered execution require `git rev-list --parents -n1 O` to return exactly `O F`; the fresh attempt output path must be absent throughout `F`’s history and introduced at `O`. Permit only declared attempt artifacts in `git diff --name-status F O`. The later receipt commit `C` must be distinct and satisfy `git merge-base --is-ancestor O C`; read raw bytes **at `O`**, not at the merge tip. Identical numerical bytes in different attempts are fine. Integrity/order failure retains the result without registered credit. Blind credit additionally requires external evidence binding output before disclosure. Retries retain failures and exposure.

**Filled synthetic pair.** Contract `T/1`: for `x.txt` = ASCII `8\n`, components \(a=x,\ b=x+4\) in ticks; report \((3a+b)/4\). Authored `ref.txt` = `9\n`, derived from the same specification, group `toy-G`. Both methods, reference and illustrative \(\epsilon=1\) tick selected openly; no observations, trained parameters or holdout. Fixture caps: source gas ≤7 including setup; median of exactly three successful warm samples ≤8 ms, same idle single-thread host, after one cold call. Time the method including setup, excluding input parsing and output serialization; fresh process for cold, same process for warms, no discarded trials.

| Receipt | `weighted-01.md` | `dominant-01.md` |
|---|---|---|
| Recipe from example directory (`python3 -c` body) | `x=float(open("x.txt").read()); b=x+4; print(int((3*x+b)/4))` | `x=float(open("x.txt").read()); print(int(x))` |
| Expected output and difference | `9\n`; \(d=0\) | `8\n`; \(d=-1\), dominant component approximates the same centroid |
| Authored source-count vector | Setup binary64 add ×1; kernel multiply ×1, add ×1, divide ×1: \(1+1+1+4=7\) | No charged data arithmetic: 0 |
| Authored trial vector, ordered ms, supplied entries `ok` | Cold 40; warm 6, 8, 14 → median 8 | Cold 30; warm 5, 7 → **insufficient trials** |

Expected bytes and reducer vectors are separate linked fixtures, **not stdout, observed costs or host runs**. Both differences are exact here (\(U=0\)); both satisfy the inclusive toy arithmetic predicate. Neither has registration, independent cross-check, execution or empirical credit. Actual platform and performance are unobserved. Publish real fixture locators upon commit.

**Acceptance:** replay recipes and `cmp` expected bytes; independently reduce count/trial files. Reject mixed-in cold samples, missing warm samples treated as complete, changed input hashes, and merge-imported output commits. Arithmetic here was checked by inspection; shell execution was denied.

Relabel preserved facts retrospectively: recompute thresholds, gas weights or trial statistics only where raw evidence suffices. Do not backdate registration. Missing covariance may need documentary evidence; changed hardware, unrecorded operations or new trial protocols need new runs. Lost blindness needs a new undisclosed target. Report enumerated cells, independent groups, precision, caps and gaps—not “solved.”

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING 1 — The comparison key works for a fixed reference file, but not for a sealed selection rule.** Two receipts can point to the same immutable contract, follow the same rule (“use the first eligible record released to the attempt”), and receive different records. Each receipt can pass every proposed hash and ancestry check. With the toy predictions `9` and `8`, separate reference draws of `9` and `8` give residuals `(0, 0)`; one common reference of `9` gives `(0, −1)`. The apparent tie comes from changing the reference, not the methods. The same problem arises if two receipts name the same multi-cell contract but different cells. The task requires the alternatives to answer the *same question* (`.tasks/task-nuclear-solution-standard.md:16–21`).

The small fix is a pairwise check, not a registry: require the same **contract snapshot and path, cell, and realized reference identity** before comparing residuals. Resolve a sealed selection once for the case; link the selected observation IDs, reduction revision, and resulting bytes from both receipts. Do not require method-specific inputs to be identical. Acceptance test: substitute a second valid realization in just one receipt. Both receipts must survive as individual records, but the paired comparison must be rejected—even if the two references round to the same value.

**BLOCKING 2 — Authentic resource files need not describe the computation that produced the answer.** The plan correctly separates counted execution from unmetered timing, but never requires their outputs to agree. For example, the counted entry point can compute the weighted centroid `9`, while the unmetered entry point returns the dominant component `8`. Both can consume the verified `x.txt`, exit successfully, and return exactly the registered roster of files with valid hashes. A reviewer can then inadvertently credit the weighted answer with the cheaper method’s timing. This matters even on one idle host: `working-decisions.md:44–51` calls for *executed* counts and *unmetered* trials, and `nuclear/policy/README.md:15–24` explicitly leaves auditing the supplied cap facts to the caller.

For cap credit, bind each stream to its entry point/build, input, workload and resulting output; check output agreement under the frozen replay comparator, outside the timed interval. Different instrumented and uninstrumented binary hashes are expected, not a failure. The negative test is to swap **only the timed result** between the two toy methods. The accuracy arithmetic on the preserved answer stays unchanged; the wall cap for that answer loses support. No real benchmark is needed to test this rule.

**What survived attack.** The fresh single-parent `O` directly on `F` rejects the earlier merge counterexample, and the plan no longer mistakes repository order for blindness. The fresh fetch destination and deferred cleanup address a real behavior of `tools/ilk-remote:120–138`: it returns the remote command status, not the fetch status. The incomplete toy receipt now lacks a genuinely necessary warm sample rather than charging a known bias twice. I checked the supplied arithmetic with local `python3 -c`: outputs `9` and `8`, weighted gas fixture `7`, complete warm median `8`. Those are fixture calculations, not host measurements.

Both repairs fit in the Markdown template and its acceptance examples. Neither requires gold, new infrastructure, a physical tolerance, or ratification of the working policy. They address the reviewer’s practical trust question: *did both methods face the same target, and was the work being priced the work that answered it?*

VERDICT: BLOCKING