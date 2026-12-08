<!-- openai/gpt-6.2-astra#high · revise · ses_db2cc864affe30TF7V2HBHXBJu · 53 s -->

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
