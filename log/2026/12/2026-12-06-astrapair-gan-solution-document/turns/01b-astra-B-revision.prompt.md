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
**Adopt a two-part v1: freeze the question once; issue a receipt even when a method cannot answer it.** Put the blank contract and receipt sections in `nuclear/solutions/v1/template.md` and the worked fixture in `nuclear/solutions/v1/examples/toy-centroid/`. A comparison is a list of receipt links under the same **contract blob**, not a third document that transcribes the numbers. Keep the scoring policy **UNRATIFIED**, separately versioned from the format. Do not close the blocked task on the strength of a proposal.

### Blank template: required versus conditional

| Section | Required contents |
|---|---|
| **Contract — question** | Case ID/revision; intended use; system, states, domain and enumerated cells; accepted output type and comparator. Specify canonical units, conversions and constants, sign and operand order, component versus centroid and its weights. For example, “D minus H, each an upper-minus-lower centroid in cycles/s” excludes both reversed isotope order and angular frequency. State explicitly when a convention is inapplicable. |
| **Contract — evidence and budgets** | Allowed input sources, forbidden target uses, fit/holdout and selection rule; reference kind, source/edition/locator or sealed acquisition rule, reduction, observation-group IDs. Freeze use tolerance, uncertainty rule, gas schedule and scope, wall cap, host class, workload, cold/warm protocol and deciding statistic. `uncapped` is distinct from `unknown`. |
| **Receipt — identity and route** | Format/policy revision, contract pointer, cell, method/revision, attempt ID, predecessor, registration and evidence pointers. State model, assumptions, algorithm or derivation, limitations, route status and reason. `no-route` requires the source revision inspected, missing mapping to the contracted output and what would supply it. Distinguish `not-run`, execution failure, no observation and incompatible observable. Keep partial output and failures; never substitute zero, a different line, or the rival method. |
| **Receipt — provenance** | Actual inputs and reductions, including conversions and fitted parameters. A short edge list suffices: `item ← parents [role, edition, evidence locator]`, ending at original observations, exact definitions, synthetic leaves or **unknown**. Trace the reference too. Include observations used to choose the method, constants, cases, cutoffs, thresholds and reported attempts—not just numeric inputs. Record overlap, adjustment, exposure and disclosure separately. A new edition is not necessarily a new observation; exact cancellation needs a proof, not “small effect.” |
| **Receipt — evidence and assessment** | Separate entries for derivation, independent same-model check, comparison with reference, and each resource cap. Cite proof/checker revision and evidence for credit; an ILK ledger entry supports only its implementation/build/platform check. Give each absent field a reason (`unknown`, `not collected`, or `not applicable`); absence of a route is not an accuracy miss. List missing cells and shared groups, not a tally of wins. |

**Conditional on execution:** record immutable input/output/log locators, exit status, cwd, exact build/run/check commands, precision, flags, seeds, dependencies, executable identity, OS/CPU or accelerator, threads and relevant environment. Use `full-commit:path` for Git bytes, otherwise a retrievable location plus SHA-256. Pin directory contents with a file manifest. A hash alone is not storage.

**Conditional on a scalar comparison:** retain unrounded prediction \(p\), reference \(r\), signed \(d=p-r\), and units. Link uncertainty components, sensitivities and joint covariance, or justified conservative bounds. For scalar standard uncertainties, \(u_d^2=u_p^2+u_r^2-2\,\mathrm{cov}(p,r)\); do not silently set covariance to zero. Under `nuclear/working-decisions.md`, \(U=2u_d+\sum b_i\), with disjoint absolute-bound contributions. With intact registration and verified replay: pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. Unknown margin is unresolved. For sets or distributions retain the output and frozen comparator, not a fabricated scalar residual.

**Conditional on resource evidence:** link distinct executed primitive counts by precision and phase (including setup/table construction), weights, charged total and exclusions. Opaque work makes an exact total unknown. Link *all* ordered unmetered trials with units, cold definition, warmup, timed boundaries, failures/timeouts and aggregation; bind both metered and timed builds to the same workload and check their outputs. Evaluate caps separately. Neither theoretical counts nor another host's median are measured delivery.

### Registration and byte check

1. On the controller commit the contract and method registration **before comparison** (`F`, possibly one shared commit). Include implementation, data identities, replay recipe, selection decisions and resource protocol. Commit the raw output or its immutable digest/locator in `O`; add the comparison receipt in `R`. Resolve `R` as the commit introducing the receipt—no self-hash.
2. Check strict ancestry for `F→O→R` using distinct full IDs and `git merge-base --is-ancestor` on each edge; inspect the named blobs with `git show "$F:$path"`. Verify that the contract, method and consumed inputs actually match those registered. A later merge containing both branches, or an earlier date string, does not establish the required order.
3. `tools/README.md` says rsync includes dirty files, skips `.git`, and retains build products. Send an allowlisted clean export and controller-generated SHA-256 manifest from the registered blobs; check the manifest on the host **before use**, in an isolated fresh build directory, with no undeclared imports. Record dependencies, built executable hash, executed command and checksums of produced artifacts there; fetch and rehash on the controller. No host `git rev-parse`. Digest mismatch breaks replay; missing evidence is unknown. Neither ancestry nor matching bytes proves blindness: require independent evidence binding the output to a time before first disclosure.

### Filled synthetic example (fixture specification, not run evidence)

`contract.md`: `toy-centroid/1`, one artificial two-component system, no extrapolation. `in.txt` contains `2 6\n` in toy frequency units, weights 1:3, positive frequencies, scalar weighted centroid. `ref.txt` contains `5.25\n`, a separately stipulated synthetic comparator, group `toy-g`, stipulated standard uncertainty `0.125`. Inputs exact; no fit, no real observation, entire fixture visible during design. Toy-only \(\epsilon=0.5\); gas cap 12 under the working schedule; wall cap 1 s for median of five warm evaluations after one separately retained cold evaluation. One thread, identical workload on one designated host for any future timed comparison.

Separate fixture receipts, paths relative to this example:

| Receipt | Recipe from example directory; expected stdout artifact | Comparison facts |
|---|---|---|
| `weighted-01.md` | `python3 -c 'a,b=map(float,input().split()); print((a+3*b)/4)' < in.txt` → `expected/weighted.txt` | Exact weighted rule here: `5.0`, \(d=-0.25\). |
| `midpoint-01.md` | `python3 -c 'a,b=map(float,input().split()); print((a+b)/2)' < in.txt` → `expected/midpoint.txt` | Equal-weight approximation **to the same target**: `4.0`, \(d=-1.25\). |
| `weighted-00.md` | Deliberately incomplete registration of weighted method: `not-run`; executable output, comparison and trials absent. | No residual, no cap result; `weighted-01` does not erase this entry. |

The expected artifacts are authored test vectors, not captured stdout. For both numeric vectors prediction arithmetic is deterministic; covariance and extra bounds are zero by fixture construction, hence \(U=0.25\). The first exercises the inclusive boundary; the second exercises strict miss. No measured time, executed count, host, witnessed freeze or physical accuracy credit for either. I could not execute Python in this read-only turn.

**Cheapest acceptance test:** materialize these tiny files first, then in a clean checkout pipe each command to `diff` against its expected artifact. Recompute normalized decisions with `nuclear/policy/score.py`; test unknown margin and a reversed ancestry edge, mutate one input byte, and omit a timing trial. Reject v1 if any mutation still earns the affected credit, if the incomplete receipt disappears, or if deciding the comparison requires asking its author.

Relabel retrospectively from preserved facts: change coverage wording, rescore margins/caps, reweight recorded primitives or recompute a statistic supported by the trials. Keep original contract and labels. Changed inputs, code, unrecorded operations, new host or missing trials require new execution for that evidence. A threshold chosen afterward cannot become preregistered; rerunning an exposed target cannot make it blind.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING — The resource acceptance test has no positive control.** Both toy methods have unknown delivery before any mutation. “Omit a timing trial” therefore cannot distinguish a reviewer who checks all five trials from one who never looks at them. Worse, `nuclear/policy/score.py:76–84,126–136` accepts a supplied `used` and `cap`; it does not inspect trials, verify workload identity, or suppress delivery credit when replay is broken. That is intentional: `nuclear/policy/README.md:3–4,24` puts the audit on the caller. Keep the scorer. Give the reviewer one **authored test vector**, explicitly not host evidence: one designated cold row and five ordered warm rows, with units and status. With fixture integrity stipulated, the reviewer should recover the expected median and normalized cap decision. Delete one warm row while leaving the claimed median untouched: now the wall decision must be unknown, while the arithmetic and gas facts are unchanged. Neither version earns measured delivery credit. This tests the receipt at negligible cost without inventing a run.

**BLOCKING — The registration procedure needs a branch for the very attempt the example preserves.** Step 2 requires distinct `F→O→R` for validation, but `weighted-00` was not run: there are no produced bytes for `O`. The field table permits absence; the validation procedure does not say which check to skip. Two reviewers could respectively discard that receipt as invalid or manufacture an empty output to make it validate. `.tasks/task-nuclear-define-solved.md:36–44` expressly accepts documented gaps. For `not-run` or `no-route`, validate the contract and method/source pointers and the disposition evidence; mark output order, executable identity, residual and measured caps inapplicable. A failed execution *does* retain its failure log. For `fixture-only`, validate the authored blobs as fixtures, not as registered executions. Test that all three receipts remain discoverable, but that only an actual execution can earn execution credit.

**BLOCKING — A shared contract blob need not identify a shared reference.** Consider two freezes containing byte-identical `contract.md` that names `ref.txt` at a relative path. One tree contains `5.25\n`, the other `5.00\n`. Both hosts can pass their manifests and both attempts can pass strict ancestry checks **within their own histories**, yet the weighted method now has two different residuals. This is not a hypothetical hash collision; Git file bytes do not bind sibling files. The example uses exactly this relative-path layout. Make the comparison key one immutable **contract snapshot**: e.g. `(contract commit, path)`, with contract-relative dependencies resolved at that commit and external ones pinned by digest. Separate method freezes can descend from that snapshot. For a sealed reference-selection rule, bind the eventual common realization before treating the two residuals as comparable. Acceptance test: change only the reference bytes in the second tree and refuse the paired comparison even if each standalone recipe replays. No new registry is needed.

**MINOR — Make relabelling depend on what changed, not whether some “code” changed.** Replacing checker code to fix a sign in reporting need not rerun either method if the original operands, units and order survive; changing the sign *inside the method* generally does. Likewise a later covariance publication may permit reassessment from preserved sensitivities with no new solver run. Retain the original receipt, record the revision and new evidence, and call the new assessment retrospective. A bug-fixed attempt against an exposed reference inherits exposure (`nuclear/working-decisions.md:17–24`).

**What holds up.** The weighted and midpoint methods target the same quantity. By inspection their signed errors are −0.25 and −1.25; with the stipulated margin 0.25, the first touches the inclusive toy boundary and the second clears the strict miss boundary. These are arithmetic checks, not observed outcomes. The proposed ancestry of *selection* as well as numerical inputs, separate same-model and empirical evidence, and controller/host byte checks are worth keeping. The rsync concern is real (`tools/README.md:28–36`); no heavy job on gold is needed to resolve any objection. The trust issue is whether a reader can distinguish a green **test of the rule** from a green **method result**. A small fixture with an explicit negative control does more for that than another framework. Shell execution was denied in this turn; I inspected the policy source rather than claiming a Python or host run.

VERDICT: BLOCKING