---
id: task-lawdd-colscale-law
level: low
status: stale
blocked_by: ["task-lawdd-colscale-fmul"]
---

> Stale (2026-12-11): [retro 3](../proto/notes/lawdd-retro-3.md) applied the stop rule before this started. Reopen it if a proof has a named reason.

# Draft the exact law for `colscale`, and bind it to AArch64

Write `colscale.ilk.lean` and `colscale.aarch64.ilk.lean` in `proto/common.ilk/laws/`, following [gather's](../proto/dllm.ilk/laws/gather.ilk.lean).

- **Functional:** for `r < R` and `c < L`, the new word `y[r, c]` is the correctly rounded product of the **old** `y[r, c]` and `r[c]`. Equal
  bits, or both NaN. State the product in the law file itself; don't name the model's function.
- **Footprint:** reads `r` and `y`, writes `y`, both up to column `ceil16(L)`; no stack. The columns from `L` to `ceil16(L)` are rewritten
  too. Say what they hold.
- **Preconditions:** `y` and `r` apart, no wrapping. In `pre_aarch64`: `1 ≤ R`, `1 ≤ L`, and `ceil16(L) ≤ ld`. With `R = 0` or `L = 0` the cell
  still writes, which `\cap` doesn't say: add it there.
- **FPCR:** the bits FMUL depends on are 0 at entry, and FPCR is unchanged at return. This replaces the `a64-fpcr` assumption here.

**Say where the law and `\law` disagree.** `\law` multiplies in float64 with `rel 1.2e-7`. That allows an error of a whole unit in the last
place, and it can't be met where float32 overflows or goes subnormal. Cross-check against NumPy's **float32** product.

Record start and end times, and generated tokens: `opencode api GET /api/session/$OPENCODE_SESSION_ID`, `output` plus `reasoning`,
at the start and at the end. Done when both files type-check on tosh, the cross-check passes, and it catches at least these edits: truncation
instead of rounding, `r[r]` for `r[c]`, and the new `y` used as an input.
