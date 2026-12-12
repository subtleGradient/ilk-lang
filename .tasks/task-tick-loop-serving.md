---
id: task-tick-loop-serving
level: low
status: in-progress
blocked_by: ["task-tick-loop-indexed"]
---

# Relate each live generation's slot to its request, age and sends

Continue the [state induction](task-tick-loop-state.md) from `liveBalance`, `generations`,
`snocHistory` and `countLive` in the [loop proof](../proto/tick.ilk/impl/aarch64/loop.ilk.lean).
Use [post-setup facts](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12),
including the actual response image bytes and distinct setup descriptors. `vacantStart` alone
does not constrain the contents of the header sent at 198 or the identities of the setup fds.

Prove the waiting generation's packed parser state represents the bytes read on that generation.
Connect the successful read payload to the parse BL and its verdict to the send/close branches.
Track age for waiting clients, including the tick-scan frontier and slot reinitialization on reuse.
Account for accepted-but-unenrolled fds, failed ADD, stale events, transient read/send outcomes
and closes. A whole first send precedes the mode-2 store; a later failed send or positive read
can invalidate `served` before the mode is cleared. Use stable snapshot boundaries.

Done when the subset and axiom gates check, with ledger evidence, the parser and age relations
and equality of `modeClients` at word 284 to the live clients satisfying
[`Tick.served`](../proto/tick.ilk/laws/_tick.ilk.lean) at the corresponding pre-clock snapshot.
Derive these facts from the run. Leave scheduling and latency separate.

## Evidence

- `861874b`, cake, 67 draft laws through the subset and axiom gates. `generationIO` derives
  the effects of a read, clock or send on the current generation, including the exact first
  header and whole-send condition. `parseTransfer` identifies the packed state and verdict
  on every first return at word 183 and frames every age and all other parser states.
  The call's entry state can still be any u32; the local theorem alone does not identify
  that word with the history. No change to the trusted base.
- `7a19bf3`, cake, 69 draft laws. `parseInput` derives the actual last read (same live
  generation, 4096-byte request, returned bytes equal the parser input) at every reachable
  word 183. `countClock` derives the successful clock immediately before word 284, equality
  of the live lists, and the one-tick age change with `served` and `got` unchanged. Both
  start at `vacantStart` with distinct setup fds; neither assumes the shape of the trace.
  The [route generator](../proto/tick.ilk/laws/loop_route.py) is outside the trusted base.
