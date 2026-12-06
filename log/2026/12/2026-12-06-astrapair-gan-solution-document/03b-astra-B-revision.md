<!-- openai/gpt-6.2-astra#high · revise · ses_db2cc861afferCDVpzY2oL7GLU · 59 s -->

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
