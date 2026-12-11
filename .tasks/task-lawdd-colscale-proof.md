---
id: task-lawdd-colscale-proof
level: low
status: stale
blocked_by: ["task-lawdd-colscale-fmul", "task-lawdd-colscale-tests", "task-lawdd-colscale-law"]
---

> Stale (2026-12-11): [retro 3](../proto/notes/lawdd-retro-3.md) applied the stop rule before this started. Reopen it if a proof has a named reason.

# Prove `colscale/aarch64` for every input, and record what it cost

Follow [the `gather` proof](../proto/dllm.ilk/impl/aarch64/gather.ilk.lean). New here: each step loads and stores 64 bytes, and `y` is both input
and output, so the invariant must say that every word not yet written still holds its entry value.

**Keep the product opaque.** The proof should never unfold it, except once to show that the law's definition is the model's. If you need a
fact about rounding, stop: something is wrong with the law or the plan.

Predicted: 650 lines in 8 blocks, 12 new library lemmas beyond one per encoding, 30 minutes to the first `lean-ok`. The limits are in
[retro 2](../proto/notes/lawdd-retro-2.md). If one is crossed, record it and stop to think before going on. Anything another cell could use
goes in the library and counts as new.

For each of the eight blind mutants, repair the proof as far as an honest author could, and say **where it fails and why**. A proof that stops
because a word changed, or because the model lacks an instruction, is a weak rejection: label it so, and don't count it as caught.

Record start and end times, and generated tokens: `opencode api GET /api/session/$OPENCODE_SESSION_ID`, `output` plus `reasoning`,
at the start and at the end. Done when `ilk prove` passes under the gate on cake and tosh, the axioms are `propext` and `Quot.sound`, and Evidence has
every number in retro 2's table.
