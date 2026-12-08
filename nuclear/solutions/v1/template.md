# V1 solution document — UNRATIFIED

Copy **Contract** once per case revision and **Method receipt** once per attempt
(including attempts without a number). Keep raw evidence once; point to
`repository@full-commit:path` or a retrievable external artifact with SHA-256.
A branch, an unlocatable digest, and a pasted summary are insufficient. Replace
every blank; write `unknown` or `not applicable` with a reason when appropriate.
Pilot-driven changes and open questions: [pilot changes](pilot-changes.md).

## Contract

| Freeze before comparison | Value |
|---|---|
| Case ID/revision, intended use, system, enumerated cells | |
| Observable, output form, units, conversion constants, operand order/sign, selected components and normalized weights | |
| Allowed inputs, fit/holdout and selection rules | |
| Authorized observation record(s), edition and reduction per cell (or sealed procedure; append its single realization later) | |
| Use tolerance ε, uncertainty rule, decision predicate or native non-scalar comparator | |
| Replay comparator (exact output bytes by default; otherwise parser, fields, norm and limit) | |
| Workload, charged phases including setup/tables, gas schedule and inclusive cap or `uncapped` | |
| Eligible hardware, timer/boundaries and resolution, evaluations per timed batch (frozen; batch kernels near the tick), cold reset, warm protocol, trials, failure/timeout rule, statistic and inclusive cap or `uncapped` | |

## Method receipt

| Record for this attempt | Value |
|---|---|
| Format and working-policy revisions; exact contract snapshot **and path**, cell and realization | |
| Attempt ID, predecessor if retry, method/source revision, disposition, reason and limitations | |
| Model, assumptions, derivation/algorithm or inspected source/revision and missing map | |
| Derivation under hypotheses; independent same-model check, including certification of the selected root or state (e.g. eigenvalue index); target adjustment | |
| Exposure/disclosure; registration; replay; accuracy; gas; wall (state each separately) | |
| Actual input and selected reference records, editions, adjustments, reductions, provenance leaves and shared observation groups | |
| Fit/holdout; what was seen when selecting case, model, parameters, reference, thresholds, stopping and reported attempts | |
| Immutable inputs, cwd, exact build/run/reduce/check commands, precision/flags, dependencies, threads, seed/determinism | |
| Executable/script identity, actual hardware/device, OS/runtime, exit, raw output or failure log, independent replay result | |
| Operation counts by precision and phase, priced on the named schedule: a metered total, or the recorded subtotal plus a stated bound for unmetered work; exclusions and opaque work; gas decision | |
| Ordered unmetered cold/warm trials with units, conditions and disposition of **every** slot; wall decision | |
| Answer/count/trial bindings: entry point, consumed inputs, workload, build and resulting output; outside-timer agreement | |
| Unrounded prediction p, authorized reference r, d=p−r, uncertainty components/sensitivities/covariance or justified bounds, arithmetic vs registered credit | |
| Coverage: enumerated cells, independent groups counted once, precision, caps and gaps | |

### How to assess

- Distinguish `no-route`, `not-implemented`, `not-run`, `execution-failed`,
  `incompatible-output` and `no-reference`. None alone is a numerical miss
  or zero cost. No dummy run. Preserve broken evidence; withhold only the
  credit that depended on it. Record counts and trials even when uncapped.
  Never convert time to gas. For ILK cite checker revision, ledger key and
  build identity; it checks the implementation, not agreement with nature.
- Authorize each selected reference (record identity, edition, reduction **and
  bytes**) first; pair only authorized assessments sharing contract snapshot,
  path, cell and realization. Trace both sides to observations, definitions,
  synthetic leaves or explicit unknowns. Unknown ancestry is not target
  exclusion. Prove cancellation. For scalar residuals use
  `u_d² = u_p² + u_r² − 2 cov(p,r)`; unknown covariance is not zero.
  `U = 2u_d + ΣB_i`, without double counting. Pass if `|d|+U ≤ ε`;
  miss if `|d|−U > ε`; otherwise unresolved. Unknown margin cannot certify
  pass. Use tolerance is separate from replay tolerance.
- Append retrospective reassessments of preserved facts (reference,
  covariance, unit/sign conversion, thresholds, gas weights, trial statistics)
  without overwriting history. New inputs or implementation need a new
  attempt; unrecorded operations, new hardware or timer boundaries need new
  collection. No relabelling restores blindness or registration.

### Registration and replay

1. Freeze contract at `K`; `F` binds the unique attempt, implementation (or
   inspected-source gap), recipe, pins and expected artifact roster. Controller
   checks `git merge-base --is-ancestor "$K" "$F"`; read `K:contract-path`.
2. Derive a byte manifest from frozen blobs and pinned dependencies. In a
   fresh directory stage only allowlisted inputs/source, verify hashes before
   use and clean-build or verify the executable. `tools/ilk-remote` syncs
   working files without `.git` and can preserve builds. Return attempt ID,
   full `F`, consumed/build hashes, trial dispositions and artifact hashes.
   Fetch into empty attempt-specific paths and verify roster and bytes before
   cleanup: wrapper status does not prove complete fetch.
3. For registered execution `git rev-list --parents -n1 "$O"` must give
   exactly `O F`. Inspect `git diff --name-status "$F" "$O"`: only declared
   artifacts, including a new attempt record at a path unused in `F`'s
   history. Values need not be novel. At `R`, check `O` is a proper ancestor,
   receipt path absent from **every** parent of `R`, and `R:receipt-path`
   binds this attempt to `O`, output path and digest. For a non-run check
   receipt introduction after `F` without an `O`.
4. Hashes recover bytes; independently execute the recipe to test replay.
   Registered accuracy needs both intact registration and verified replay.
   Git order does not establish ignorance: blind credit needs external
   evidence binding output before first disclosure.
