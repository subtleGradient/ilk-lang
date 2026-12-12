---
id: task-tick-loop-productivity
level: low
status: done
blocked_by: ["task-tick-loop-trace"]
---

# Exclude silent divergence between tick syscalls

Starting at any reachable cut of [postSetupLoop](../proto/tick.ilk/laws/loop.aarch64.ilk.lean),
bound consecutive internal transitions to the next trap. Check a decreasing measure
over the actual successors, including batch and tick cursors and embedded calls.
Use the wake budget to bound the path to the next wait under normal syscall returns.
The existing finite extensions do not exclude a silent spin.

Done when Lean checks the bound and a reachable self-branch mutant is rejected.
Keep scheduling, readiness and elapsed time out of the instruction bound.

## Evidence (from `d494ec4`)

- `987ec95`: [trapBound](../proto/tick.ilk/laws/loop_bound.lean) checks every `ready` prefix,
  including arbitrary initial fd and watch lists. `loopFuel` is at most 2,000,000
  and strictly decreases on every internal transition. Every silent suffix of
  length `k` satisfies `k + final fuel ≤ initial fuel`. A constructive induction
  using `pureNext` reaches a trap, including the zero-step case at a trap.
- [Per-word proofs](../proto/tick.ilk/laws/loop_rank.py) use the decoded successors
  and the existing grid. At 154 the batch cursor is below x22 ≤ 64; at 295 the
  scan cursor is below x25 ≤ 43064. Their increments spend 64 and 40 units
  respectively before the PC offset resets. A BL counts as one transition;
  [post-setup progress](../proto/tick.ilk/laws/loop_progress.lean) already
  establishes an actual first return. No bound on instructions within the BL.
- Cake rejected the regenerated [self-branch](../proto/tick.ilk/laws/loop_mutant.py)
  at 137 (`aa1303e0` → `14000000`) in exactly `descent137` and `waitArgs_proof`.
  The first loop word is reachable at step zero from the existing `traceStart`
  witness. Replacing it preserves the entry conditions and repeats the same state.
- [nextWaitBound](../proto/tick.ilk/laws/loop_productive.lean) checks the whole
  successor tree at each `traceStart` cut and again after every wait reply.
  The [wake proof](../proto/tick.ilk/laws/loop_exact.lean) now exposes the queue
  invariant. `wakeReady` proves every other trap is a non-wait with `sinceWait`
  strictly below 100000, including calls exempt from the public wake test.
  The combined rank drops even if a return reloads all internal fuel.
- [Scope and assumptions](../proto/tick.ilk/README.md#progress-to-the-next-wait):
  200,002,100,000 loop transitions to the wait trap, conditional on continued
  execution and normal modeled returns. No claim of readiness, latency or
  eventual delivery. Setup and whole-program labeling remain separate.
- Cake aligned the package and checked 93 then 94 draft laws through the subset
  and axiom gates (125.64 s and 126.49 s). Both new proofs use `propext` and
  `Quot.sound`. The final self-branch rerun failed at the same two obligations.
  Refreshed the [ledger](../proto/ledger.json); no trusted-base, gate, proof-limit
  or label change.
