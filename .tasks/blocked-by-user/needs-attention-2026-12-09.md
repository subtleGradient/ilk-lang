# Needs attention — 2026-12-09

Blocker ID: `task-needs-attention-2026-12-09`

- [x] ~~`task-lawdd-bias-ratify`: Read and ratify (or amend) the formal law for
  `mayaz:bias/aarch64` once `task-lawdd-bias-law` has drafted it. The agent will
  add the file path and the list of preconditions it had to add here.~~
  **Superseded (2026-12-09):** the user does not sign laws. [The ratification procedure](../task-lawdd-ratify-sop.md) ratifies them,
  and the preconditions below are the assumption-only clauses its gates must bear on. Nothing here needs the user.

  **Law:** [proto/mayaz.ilk/laws/bias.ilk.lean](../../proto/mayaz.ilk/laws/bias.ilk.lean) (status UNRATIFIED).
  What it claims:
  1. `maskBias` is `mask_bias` as IEEE bit patterns (`0x00000000` or `0xFF800000`); [bias.ratify/xcheck.py](../../proto/mayaz.ilk/laws/bias.ratify/xcheck.py)
     shows they agree bit for bit on the `\ev` cases and 30 edge cases.
  2. Functional: every cell in rows and columns `< Lq` of `bg` and `bl` equals `maskBias` (padding columns
     `L ..< Lq` included); columns `Lq ..< ld` are not written.
  3. Footprint and return: reads only `pos[0:L]`, `seg[0:L]` and `8·Lq` bytes of stack below SP; writes only
     those cells and that scratch; returns with SP, `x18`–`x30` and `d8`–`d15` unchanged.

  Preconditions the spec doesn't state, which I added (only `Lq % 4 = 0` and `0 ≤ pos < 2^30` come from `\cap`):
  - `4 ≤ Lq`: both loops in `bias.s` test at the bottom, so `Lq = 0` stores into the caller's stack and `bg`/`bl`.
  - `L ≤ Lq`: NumPy `mask_bias` raises for `L > Lq`, and the cell would silently drop the extra tokens.
  - `Lq ≤ ld`: rows of `bg`/`bl` would otherwise overlap, and later rows would overwrite earlier cells.
  - `pos` bound applies only to real tokens `i < L`: padding gets position 0 by definition.
  - `bg`, `bl`, `pos`, `seg` 4-byte aligned: the alignment C guarantees for these element types. The cell would also
    work unaligned on normal memory, so you can drop this if you want the stronger law.
  - `sp % 16 = 0` at entry: AAPCS64; the cell's SP-relative accesses depend on it.
  - The stack scratch `[sp − 8·Lq, sp)` is usable. It grows with `Lq` (4.5 KiB at `Lq = 576`). Whether that memory is
    mapped and writable is the machine model's job (the HOOK).
  - No region wraps past 2^64, and `8·Lq ≤ sp`.
  - `bg` and `bl` (each the full signature size, `Lq·ld` floats), the inputs and the scratch are pairwise disjoint.
    `pos` and `seg` may overlap each other, since both are only read.

  Also for you: the laws are written as parameterized shapes (`functional`, `footprint`, `returns`) with a marked
  HOOK for the AArch64 model. The only closed law `ilk prove` checks today is `worked_example`, a 4×4 example
  of the reference. So [impl/aarch64/bias.ilk.lean](../../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean) is a placeholder that proves nothing about the cell. Separately,
  `\cap`'s `pre (t8103)` still names the retired tier.
