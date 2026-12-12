---
id: task-tick-loop-trace
level: low
status: done
blocked_by: ["task-tick-loop-state"]
---

# Refine tick's completed prefixes to the trace law

Use the [reachable data invariant](task-tick-loop-state.md) to prove `follows 43000 exact` for every
post-setup prefix, deriving `kernelOk` via `prefixSafety`. Check attendance and the wake budget, timer errors,
the owed chunks and counts, all first responses, and close reasons before the next wait. Derive
[Wire](../proto/tick.ilk/laws/loop.ilk.lean) per fd generation. Keep delivery, scheduling and latency separate.

Done when Lean checks the composed statement without trace-correctness premises and rejects an altered
count and a skipped send. Refresh the ledger and record actual labels.

## Evidence (2026-12-12, from `2e5d7c1`)

- [exactLoop](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) quantifies over every finite
  `prefixRun` from `traceStart` at word 137, starting with the timer and listeners watched.
  The [composition](../proto/tick.ilk/laws/loop_exact.lean) concludes `kernelOk`,
  `follows 43000 exact`, `∀ f, Wire ls ep tm tr f` and `AtMostN 43000` together.
  `prefixSafety` supplies `kernelOk` through `generationWire`. No trace correctness
  predicate is an input.
- `1fa7554`, `4fd68f2`, `8d29be7`: exact pre-clock count to rendered bytes, scan
  discharge, first responses and [wire prefixes](../proto/tick.ilk/laws/loop_wire.lean).
  `7c18c28`, `64ee540`: timer and accept sequencing, ordinary and overflow close
  reasons, and reduction to the remaining wake checks.
- `e9bf706`: [wake accounting](../proto/tick.ilk/laws/loop_wake.lean) follows the event buffer
  through all 187 words. A still-unattended client cannot take a stale-event skip:
  it is live, below high water, with nonzero mode. Closing it already counts as
  attendance. The x16 accept loop spends at most 64 attempts per distinct listener;
  the tick scan reserves two calls per fd. See the [bounds and assumptions](../proto/tick.ilk/README.md#from-the-count-to-the-wire).
- Counterexamples to stronger invariants remain checked: `transientService` separates
  an open fd from a serving one after a short chunk or late byte, and `ex_late_byte`
  rules out using the final verdict to judge an earlier header. `Wire` uses the
  verdict before the first send. A successful accept can briefly bring the open
  count to 43,001; the extra fd must be closed next.
- `changedCountOrSkipped` checks that the correct prefix satisfies `follows` and that
  two extensions pass `kernelOk` but fail `follows`: sending count 2 instead of 1,
  and waiting while a chunk is owed. A prefix ending before the attempt is legal.
- Cake rejected both [machine mutants](../proto/tick.ilk/laws/loop_mutant.py) with
  regenerated decode: word 288 `b8697b62` → `b87f7b62` loads the first event word
  instead of the count (`fixedAccess_proof`, `renderArgs_proof`, `sweep288`);
  word 298 `54000140` → `54ffff20` skips the send (`line298`, `sweep298`).
- [Setup and Linux assumptions](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12)
  include distinct setup fds below 43064, the actual response literals, bounded fresh
  accepts, distinct watched reports, result writes and successful clock queries.
  There is no proof here of setup, scheduling, eventual syscall return, peer receipt
  or latency. No trusted-base, axiom or proof-limit change.
- Cake: `align proto/tick.ilk` aligned. `prove proto/tick.ilk --col loop` checked
  88 draft laws in 108.88 s including subset and axiom gates; `exactLoop_proof`
  depends on `propext` and `Quot.sound`. Merged `tick:loop/aarch64@proof` into the
  [ledger](../proto/ledger.json). `ilk status` reports `lean pass`, law `draft`,
  no loop or whole-server rung. The three pure cells remain `proved (draft law)`.
  The [whole-server task](task-tick-prove-loop.md) tracks the nonreturning label gate.
