---
id: task-lawdd-prove-quiet-warnings
level: low
status: pending
blocked_by: []
---

# `ilk prove`: on a failure, show the errors before the warnings

Found by [task-lawdd-gather-proof](task-lawdd-gather-proof.md), 2026-12-11. Every block of a proof passes the same long rule
list to `simp only`, as [the README](../ilk/lean/IlkLean/A64/README.md) says to. When a proof fails, `ilk prove` prints Lean's
whole output, and Lean's `linter.unusedSimpArgs` warns once for each rule a block did not need, with the full list repeated as
a hint: about a dozen lines per unused rule. The first 120 lines of `gather`'s first failed run were the warnings of one
block, and its one error had to be searched for.

Print errors first, then a count of the warnings by kind, and the warnings themselves only on request. Don't turn the linter
off in the proof: `set_option` is outside the subset, and should stay there. [prove.py](../ilk/prove.py) is part of every
proof record's identity, so the change voids the records: re-run `ilk prove` on both packages afterwards.

Done when a failing proof's output starts with its errors, and `ilk/test_ilk.py` has a case for it.
