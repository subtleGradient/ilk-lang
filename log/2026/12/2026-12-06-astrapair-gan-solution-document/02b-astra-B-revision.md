<!-- openai/gpt-6.2-astra#high · revise · ses_db2cee8efffeZmoV3pfTfmTM5f · 57 s -->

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
