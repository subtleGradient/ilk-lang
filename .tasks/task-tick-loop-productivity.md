---
id: task-tick-loop-productivity
level: low
status: in-progress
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

- [trapBound](../proto/tick.ilk/laws/loop_bound.lean) checks every `ready` prefix,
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
