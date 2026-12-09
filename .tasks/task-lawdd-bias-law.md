---
id: task-lawdd-bias-law
level: low
status: pending
blocked_by: ["task-ilk-multifile-design", "task-lawdd-lean-toolchain"]
---

# Draft the formal law for `bias` in `.ilk.lean`

Translate `bias`'s `\in`, `\law` and `\cap` from
[proto/mayaz.ilk/spec.ilk](../proto/mayaz.ilk/spec.ilk) and the NumPy
`mask_bias` reference (find it through `proto/mayaz.ilk/hooks.py`) into the
subset, at the path [the design](../proto/notes/ilk-multifile-design.md)
chose for human-owned laws. Write it for the human reader first. It should
be short and plain, with no proof machinery inside it.

- **Functional law:** for every `L`, `Lq`, `ld`, `pos` and `seg` that meet
  the preconditions, the `bg` and `bl` cells in columns `< Lq` equal
  `mask_bias`, as IEEE bit patterns (0 or −inf).
- **Footprint law:** reads only `pos[0:L]` and `seg[0:L]`; writes only
  `bg`/`bl` rows `< Lq`, columns `< Lq` (check `\cap` and say exactly which
  padding columns are written); the stack below SP is used within a stated
  bound and nothing else; no other memory is touched; returns to the caller
  with callee-saved registers and SP restored.
- **Preconditions** come from `\cap` (`Lq` a multiple of 4,
  `0 ≤ pos < 2^30`) plus whatever is implicit: `ld ≥ Lq`, `L ≤ Lq`,
  non-overlapping buffers, alignment. List anything you had to add that the
  spec doesn't say, so the intent holder can decide it.

Cross-check: evaluate the Lean law's reference function on the `\ev` random
cases and confirm it equals the NumPy reference bit for bit. Mark the file
UNRATIFIED. Done when the law type-checks under `ilk prove`, the
cross-check passes, and an item is added to
[needs-attention-2026-12-09](blocked-by-user/needs-attention-2026-12-09.md)
for [ratification](task-lawdd-bias-ratify.md).
