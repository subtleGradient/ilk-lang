<!-- openai/gpt-6.2-astra#high · revise · ses_db2cee8c2ffettRFI0YlKyMnST · 56 s -->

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
