<!-- openai/gpt-6.2-astra#high · revise · ses_db2d18d65ffeQmywggBcrpRZc9 · 68 s -->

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
