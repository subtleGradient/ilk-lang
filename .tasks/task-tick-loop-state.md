---
id: task-tick-loop-state
level: low
status: in-progress
blocked_by: ["task-tick-prove-cells"]
---

# Prove tick's reachable data invariant and boundary progress

Start at word 137 under the [setup precondition](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12).
Use [prefixRun](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) and the checked block results. Prove the
mapped ranges of every load/store and kernel buffer (including immutable image literals), and discharge each
embedded call's preconditions and return existence with the actual cell proofs. Include the LDR X access.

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
