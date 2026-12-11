---
id: task-lawdd-abi-shapes-review
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-11"]
---

# Review the shared ABI shapes from another model family

[Abi.lean](../ilk/lean/IlkLean/A64/Abi.lean) holds the definitions every AArch64 cell's `law_aarch64` states about
the stack and the return (`events`, `respectsStack`, `holdsFrame`, `stackRoom`, `outsideStack`, `untagged`,
`returnsAapcs64`). They were written by one family (Claude Fable, lane/abi-gaps, 2026-12-11) and are trusted: a law
means what they mean, and a proof cannot show that a definition says the wrong thing. Like
[the AAPCS64 checklist](../ilk/lean/anchors/aapcs64.toml) they need a reader from a family that is not `anthropic`
in [ratify.toml](../ilk/lean/ratify.toml).

Read each definition against the checklist items its comment cites, and try to break it:

- `events`: is "SP before, SP after, the access" the right record? Is anything lost after a fault?
- `respectsStack`: a load is judged against SP before the instruction and a store against SP after it. Find an
  instruction form (pre-index, post-index, pair) for which that is the wrong side.
- `holdsFrame`: the first instruction of the stretch is exempt (`mid.drop 1`), so that a push may be the first
  access. Find a cell that satisfies both clauses and can still lose a stored value to a signal handler.
- `outsideStack`, `stackRoom`: are they what items 39–43 allow a callee to assume?
- `untagged`: is 2^56 the right bound on Linux and on Apple platforms?

Done when a review file by a non-`anthropic` family sits beside the checklist's, each definition is confirmed or
has a finding, and every finding is either fixed (and `bias` re-proved) or filed as a task.
