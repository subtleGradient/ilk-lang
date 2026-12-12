---
id: task-tick-loop-serving
level: low
status: done
blocked_by: ["task-tick-loop-indexed", "task-tick-loop-history-induction"]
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
- `b1977c2`, tosh, 75 draft laws through both gates. `parseDispatch` proves every first
  return reaches the dispatch for its actual verdict: pending → 149, serve → 191, 404 → 206,
  drop → 217. Its additional history conclusion is **conditional** on the packed entry
  word representing the preceding bytes. `headerAtSend` proves the actual send bytes at
  198 from `ready` plus the initial image payload at `0x400804`; for a live generation
  with no previous sends, `served` after this send is equivalent to x0 = 449, a serving
  verdict and no hangup. `ageTransition` checks words 302–306 from a waiting slot, x9 = 3
  and x12 pointing at it: the age advances once, all other ages are framed, and the fifth
  tick takes the close path. This is a local transfer, not yet the scan induction.
  [Ledger](../proto/ledger.json) text `39c69184a922362c02ad32f16923e0d97b54d9225ca984a92b9420e3dd799946`.
- Counterexamples to using open membership as a proxy for `served`: `transientService`
  checks the trace after a late byte and after a 46-of-47-byte send. In both the fd is
  still open and `served` is false. After the whole header send `served` is already true;
  promotion is a later store. These are checked trace examples, not machine reachability
  witnesses. No counterexample to the stable snapshot follows from them.
- `b4ecbeb`, tosh checked `freshAllocation` and `setupSurvives` (77 draft laws, subset and axiom
  gates; [ledger](../proto/ledger.json) text
  `3ce49769fd76dc8523259b602325a74c7f6e0bf95b45bd8bba1908f4c297d58c`). From every
  reachable word 253 the generation is live, with no bytes, sends, hangup or ticks, even
  on reuse or failed ADD. Nine instructions install a waiting slot with the right packed
  state and age, framing the other slots. Every close targets a current client. Setup
  descriptors stay open and never become clients. x20 survives, so if it initially holds
  `tm`, the read at 274 cannot be a client read. The renderer writes x20 internally;
  use its proved return ABI, **not** a static no-write assertion. No new trusted code,
  semantic assumptions, axiom admissions or ratification. On x86 tosh the native listing
  gate for the three AArch64 callees is skipped; the separate [ELF binding](../proto/tick.ilk/laws/loop_words.py)
  still checks the shipped words.

- `31e1b52`: the [history induction](task-tick-loop-history-induction.md#evidence)
  establishes `valid` at 284 from `serviceStart`, distinct setup descriptors and the
  executed prefix. `parserHistory`, `waitingFrontier` and `servingSnapshot` checked
  on cake. The last composes `countClock`, `pagesOf` and `countLive` to prove exact
  pre-clock membership and `tickCount`. This closes the snapshot gap. Full
  [trace refinement](task-tick-loop-trace.md) remains separate.
