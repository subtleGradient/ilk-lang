---
id: task-lawdd-bias-law
level: low
status: done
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

## Evidence (2026-12-09)

- **Law:** [proto/mayaz.ilk/laws/bias.ilk.lean](../proto/mayaz.ilk/laws/bias.ilk.lean), `-- status: UNRATIFIED`.
  It contains no tactics and no `by`, only `def`/`abbrev`. It has the reference (`sees`, `near`, `maskBias` →
  `BitVec 32`), `pre`, the law shapes `functional`, `footprint`, `returns` with a marked HOOK for the AArch64
  model, and one closed law, `worked_example`, a 4×4 example of the reference.
- **`ilk prove`, as it actually behaves:** it treats only parameterless `def NAME : Prop` as laws, and it needs a
  proof file for each law. It reads the status line only to report it. An UNRATIFIED law is still checked, and the
  run is labelled `[UNRATIFIED]`. The parameterized shapes therefore can't be laws yet. So
  [impl/aarch64/bias.ilk.lean](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean) is a **placeholder that proves
  nothing about the cell**: it proves `worked_example` by `⟨rfl, rfl⟩`, which the kernel checks by evaluation.
  `tools/ilk-remote tosh -- python3 ilk/ilk.py prove proto/mayaz.ilk --col bias` →
  `PASS bias/aarch64 0.52s laws: worked_example [UNRATIFIED]`, `1/1 passed`.
- **Cross-check:** `proto/mayaz.ilk/laws/bias_xcheck.py` (since moved into
  [bias.ratify/xcheck.py](../proto/mayaz.ilk/laws/bias.ratify/xcheck.py)), run on tosh with
  `tools/ilk-remote tosh -- ilk-python proto/mayaz.ilk/laws/bias_xcheck.py`. It covers 6 `\ev` cases (drawn as
  `run_cell` draws them: seed 1000, all 6 values of `L`) plus 30 edge and seeded cases, 139,136 cells in all.
  The only bit patterns seen are `0x0` and `0xff800000`. **ALL EQUAL** to NumPy `mask_bias`.
- **Mutation check:** with `win` changed to 63 and one example cell flipped, `ilk prove` failed (0/1) and the
  cross-check reported 8 differing masks. The law file was then restored.
- `ilk align proto/mayaz.ilk`: aligned.
- **Choices and added preconditions** are listed in
  [needs-attention-2026-12-09](blocked-by-user/needs-attention-2026-12-09.md) for
  [ratification](task-lawdd-bias-ratify.md).
