---
id: task-tick-loop-state
level: low
status: done
blocked_by: ["task-tick-prove-cells", "task-tick-loop-indexed", "task-tick-loop-serving"]
---

# Prove tick's reachable data invariant and boundary progress

Start at word 137 under the [setup precondition](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12).
Use [prefixRun](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) and the checked block results. Prove the
mapped ranges of every load/store and kernel buffer (including immutable image literals), and discharge each
embedded call's preconditions and return existence with the actual cell proofs. Include the LDR X access.
The remaining indexed accesses and literal preservation are split into
[task-tick-loop-indexed](task-tick-loop-indexed.md).

Relate x24, x25, parser state, slot modes, ages and live fd generations to the trace at block boundaries.
Handle the transient accepted fd, failed ADD, stale events and fd reuse. Show the table count equals the
serving snapshot before each tick, and `AtMostN 43000` for every prefix. Do not assume any of these invariants.

Done when the subset and axiom gates check the induction and progress on the shipped ELF, with ledger evidence.

## Evidence (2026-12-12, from `03014f6`)

- [Proof driver](../ilk/prove.py): `-- @calls` in the tier law links same-tier leaf sources. Their code,
  laws and proofs enter the generated text hash; Lean rechecks them and audits the caller transitively.
  The driver hash changes all ten proof identities. Six native check versions match `03014f6`.
- [Loop binding](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) and [proofs](../proto/tick.ilk/impl/aarch64/loop.ilk.lean):
  `parseProgress`, `countProgress`, `renderProgress` on cake, subset and axiom gates. BL sites 183, 284 and 289
  fetch the expected words and enter 327, 441 and 400. Given local ABI arguments, literal contents and SP above
  the arena, prove a first return exists, and via `returns_unique` every first return has mapped reads and writes,
  the cell's functional result and frame, PC+4, restored SP and x19–28. No return hypothesis for existence.
  `prefixBases` proves x26/x27 preserved by induction over `prefixRun` even without the local ABI hypotheses.
  `secondsAccess` checks the eight bytes of word 286 and exhibits its step. No new ISA or Linux semantics.
  The loader/stack separation is explicit in the [preconditions](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12).
- `kernelBuffers` on cake: from entry PC and x27 alone, every `prefixRun` ending at any of the twelve
  traps supplies mapped buffers, including null optional pointers and both image sends. `trailInv` checks
  both branch successors and reconstructs the actual argument run before each trap. This checks raw registers
  even if `request` would classify a call as `other`; proving valid contents is separate. The
  [ELF check](../proto/tick.ilk/laws/loop_words.py) now pins the image end via the 594-word count.
- `fixedAccess` on cake: every reachable flags load (233), ADD data store (246) and count load (288)
  steps with the exact four-byte access at arena+1176, +1240 and +1024 respectively, each byte in bounds.
- [Slow-client mutation](../proto/tick.ilk/laws/loop_mutant.py) on tosh after adding trap proofs: the
  original checked; replacing word 318 with `b L5` and regenerating the decode failed in exactly
  `chunkPath_proof` and `closeTickArgs_proof`.
- `prefixWater`, `prefixSP`, `reachableAllocation`, `reachableCount` on cake, subset and axiom gates:
  the actual unsigned guard bounds x0 at 244, x14 after ADD at 253 (either result) and x25 at every
  prefix by 43064. The allocation block runs and all its writes fit the selected 16-byte slot.
  SP is preserved through loop instructions, returned syscalls and embedded bodies. From entry PC, initial
  x25, x26, x27 and SP alone, every reachable BL at 284 has a first return; every such return counts
  mode-2 slots in `[0,x25)` with mapped accesses. No Linux fd-limit premise needed for the x25 bound.
  This is `lean-ok` against draft laws, no loop rung. Open here: x24/live generations (including ADD
   failure, transient accepts and stale events), modes, parser state, ages, serving snapshot and `AtMostN`.

## Evidence from `5d30462`

- `e78071f` on cake: `generations` and `modeTransitions` in the
  [loop binding](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) checked through the subset and axiom
  gates. For distinct initial descriptors and `kernelOk`, clients are duplicate-free and membership
  is exactly `isConn`. Reaccepting a released number resets its connection history. Even an error
  close erases the number. The mode-store lemmas handle install, promotion and release; kernel
  replies and the three checked cell footprints preserve every mode word. These lemmas alone do
  not establish reachability.
- `8c2b75d`, cake: `liveBalance` inducts over [all loop words](../proto/tick.ilk/impl/aarch64/loop.ilk.lean)
  and every `take` of the returned trace. `vacantStart` adds x24 = 0 and zero mode words below
  43064 to `ready`. Start with distinct `ls ++ [ep,tm]`; arbitrary watches. No live-set, mode,
  high-water, x24, cap or `kernelOk` premise. x24 ≤ 43000 and `AtMostN 43000` hold. The
  [entry-PC table](../proto/tick.ilk/README.md#open-clients-and-occupied-slots) lists all temporary
  discrepancies. The real mode tests reject free slots; membership is re-established for the
  current generation even on a reused event number. ADD success is unnecessary for allocation.
- `bf01ada`, `excessClose` at every reachable trap over cap: x24 = 43000, word 268 closes the extra fd,
  its mode is zero. `countLive` at 284 proves x25 covers every live fd. The first return exists
  and every such return counts mode-2 entries among `clients`, bounded by x24. Cake checked all
  65 draft laws through both gates (`lean-ok`, no loop rung); [ledger](../proto/ledger.json)
  text `60d97499e953adaefda0def3e57350cb564539e983b2b945cd206981ba421865`.
  No trusted-base changes.
- [Mutation replay](../proto/tick.ilk/laws/loop_mutant.py) on cake: original `lean-ok`, regenerated
  word 261 `91000718` → `91000b18` (x24 += 2) rejected in `allocSlot_proof` and `census261`.
  The skipped close, inverted fd guard and displaced ADD store still fail in exactly the
  [indexed task's obligations](task-tick-loop-indexed.md). The generator requests an argument
  proof only when the successor needs it, avoiding a spurious extra field for the skipped close.
- `31e1b52`, cake: the [history induction](task-tick-loop-history-induction.md#evidence)
  supplies the [per-generation parser, age and serving invariant](task-tick-loop-serving.md).
  Under `serviceStart` and distinct setup descriptors, `servingSnapshot` composes
  `countLive` with the pre-clock list equality for exact `tickCount`. The next step
  is [trace refinement](task-tick-loop-trace.md).
