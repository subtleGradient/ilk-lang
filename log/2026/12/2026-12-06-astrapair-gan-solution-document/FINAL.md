# GAN result: What is the smallest replayable receipt for comparing two methods?

Sides: A = openai/gpt-6.2-astra, B = openai/gpt-6.2-astra (effort high). Rounds: 3; plans did not converge; final audit by astra-B: no blocking objections.

# V1 solution-document standard — UNRATIFIED

Use **one frozen contract per case revision and one Markdown receipt per method attempt**, including attempts that produce no number. Publish the two blank sections in `nuclear/solutions/v1/template.md` and the filled pair in `nuclear/solutions/v1/examples/toy-centroid/`. Store raw evidence once. A receipt points to `repository@full-commit:path` or a retrievable external artifact plus SHA-256; a branch name, digest without a locator, or pasted summary is insufficient. No new ledger is needed.

## Contract — fill once

| Required field | What to freeze before comparison |
|---|---|
| Question | Case ID/revision, intended use, system, enumerated domain cells and observable. Specify accepted output form, units and conversion constants, operand order and sign, selected components, and normalized centroid weights. Mark inapplicable conventions explicitly. |
| Inputs and reference | Allowed inputs, fit/holdout and selection rules. For each cell, name the authorized observation records, editions and reduction, or freeze a sealed selection procedure and append its single realized selection later. |
| Comparators | Use tolerance \(\epsilon\), uncertainty rule and decision predicate; for non-scalar answers, the native comparator. Separately freeze **replay** agreement: exact output bytes by default, otherwise the parser, fields, norm and limit. The use tolerance is not a replay tolerance. |
| Resources | Workload, charged phases and gas schedule revision; eligible hardware, timer and boundaries, cold reset, warm protocol, trial count, failure/timeout handling, statistic and each inclusive cap or `uncapped`. |

## Receipt — fill per attempt

| When required | Fields |
|---|---|
| **Always** | Format and working-policy revisions; exact contract pointer and cell; method/source revision, attempt ID, predecessor if retry, disposition, reason and limitations. Give separate states for derivation under hypotheses, independent same-model check, target adjustment, exposure/disclosure, registration, replay, accuracy, gas and wall time. Use `unknown` or `not applicable` with a reason, not a blank. |
| **Route or gap** | Name the model, assumptions and derivation or algorithm. For `no-route`, cite the source/revision inspected and the missing map to the observable. Distinguish `not-implemented`, `not-run`, `execution-failed`, `incompatible-output` and `no-reference`. None alone means a numerical miss or zero cost. No dummy run is required. |
| **For execution** | Immutable inputs, cwd, exact build/run/reduce/check commands, precision, flags, dependencies, threads and seed or determinism; actual executable/script identity, hardware/device, OS/runtime, exit and raw output or failure log. Link replay result. If citing ILK, give checker revision, ledger key and build identity: it tests implementation, not agreement with nature. |
| **For assessment** | Trace actual inputs **and** reference through editions, adjustments and reductions to observations, definitions, synthetic leaves or explicit unknowns. Identify shared observation groups, fit and holdout sets, and data seen when selecting case, model, parameters, reference, thresholds, stopping and reported attempts. Unknown ancestry is not target exclusion; cancellation requires proof. |
| **For every execution, even uncapped** | Link executed primitive counts by operation, precision and phase, including problem-specific setup/tables; report exclusions and opaque work rather than an invented exact total. Link ordered, unmetered cold/warm samples, units, conditions and status for every planned trial, including missing ones. Bind answer, counted run and each timed trial to the entry point, inputs, workload, actual build and resulting output; check agreement outside the timer. Never convert time to gas. |

**Authorize first, pair second.** Validate each assessment’s selected records, reduction and bytes against its cell’s authorized reference. Only then compare methods on the same contract snapshot **and path**, cell and realization. Keep unrounded \(p,r,d=p-r\), uncertainty components, sensitivities, covariance or justified conservative bounds. For scalars, \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\); unknown covariance is not zero. With \(U=2u_d+\sum B_i\) and no double counting, pass arithmetic if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. An unknown margin cannot certify a pass. Distinguish that arithmetic from registered accuracy credit, which requires intact registration and verified replay.

## Registration and replay checks

1. On the controller, verify `git merge-base --is-ancestor "$K" "$F"`: `K` freezes the contract; `F` binds the unique attempt, implementation or inspected-source gap, recipe, pins and expected artifact roster. Resolve the contract at `K`, not at branch tip.
2. Derive a byte manifest from frozen blobs and pinned dependencies. On the host stage only allowlisted inputs and sources in a fresh directory, verify hashes before use, and clean-build or verify the executable. `tools/ilk-remote:75–79` syncs working files without `.git` and can preserve builds. Return the attempt ID, full `F`, consumed/build hashes, trial dispositions and artifact hashes. Fetch into empty attempt-specific paths and verify roster and bytes **before cleanup**; the wrapper returns command status, not fetch completeness (`tools/ilk-remote:120–138`).
3. For registered execution, `git rev-list --parents -n1 "$O"` must give exactly `O F`. Check `git diff --name-status "$F" "$O"`: only declared artifacts, including a newly added attempt record at a path unused in `F`’s history. Output *values* need not be novel. At receipt commit `R`, verify `O` is a proper ancestor, the receipt path is absent from every parent of `R`, and `R:receipt-path` binds the attempt to the correct `O`, output path and digest. For a non-run, check receipt introduction after `F` without an `O`.
4. Hashes recover original bytes; independent execution of the recipe tests replay agreement. Preserve broken or absent evidence without awarding the corresponding credit. Git order does not establish ignorance: blind credit requires external evidence binding the output before first disclosure.

## Filled synthetic pair

`toy-centroid/1`, cell `ab`: `in.txt` is ASCII `2 6\n` in toy ticks. Report the positive centroid \((a+3b)/4\), one decimal number and newline, no conversion. Authorized `ref.txt` is `5.25\n`, stipulated standard uncertainty `0.125`, group `toy-1`. Both leaves and their selection are openly authored; no physical observation, fit or holdout. Toy \(\epsilon=0.5\); exact stdout replay. Prediction uncertainty, covariance and extra bounds are stipulated zero, so \(U=0.25\).

Gas cap: 12 under the working binary64 schedule, no setup/table operations. Wall fixture protocol: one thread on tosh, inputs loaded, elapsed milliseconds around kernel only, first call in a fresh process then five warm calls; all six must succeed, warm median ≤1000 ms. **Mark each receipt and raw resource file `authored fixture — not a host run`.**

| Separate receipt | Replay from example directory | Expected output and arithmetic | Authored resource records |
|---|---|---|---|
| `weighted-01.md` | `python3 -c 'a,b=map(float,input().split());print((a+3*b)/4)' < in.txt` | `5.0\n`; \(d=-0.25\); upper edge `0.50`, inclusive | Multiply, add, divide: gas 6. Cold 1400; warm 800, 900, 1000, 1100, 1200; median 1000. |
| `midpoint-01.md` | `python3 -c 'a,b=map(float,input().split());print((a+b)/2)' < in.txt` | Equal-weight approximation: `4.0\n`; \(d=-1.25\); lower edge `1.00 > 0.50` | Add, divide: gas 5. Cold 1100; warm 700, 800, 900, 1000, **missing**. Wall decision unknown. |

Link method-specific expected stdout, counts and trial files; compare replay stdout with `cmp`. The missing trial does not erase the midpoint residual. Neither fixture earns empirical, registered, independent-check or measured-performance credit.

**Acceptance and relabelling.** Substitute an unauthorized same-byte reference in one receipt, then both: deny each affected accuracy claim, not its independently supported costs. Swap a timed output: deny that timing claim. Append retrospective reassessments from preserved facts—authorized reference and covariance, unit/sign conversion, thresholds, gas weights or trial statistics—without overwriting history. Changed solver inputs or implementation need a new attempt; unrecorded operations, new hardware or changed timer boundaries need new collection. No relabelling restores blindness or preregistration. Report enumerated cells, independent groups counted once, precision, caps and gaps.

## Open disagreements

Require a direct child for execution evidence, but allow a later descendant for assessment: verified receipt introduction and output binding suffice without forcing unrelated review work into an artificial commit order. No domain-wide minimum group count is adopted; the receipt standard records coverage rather than deciding it.

VERDICT: SYNTHESIS
