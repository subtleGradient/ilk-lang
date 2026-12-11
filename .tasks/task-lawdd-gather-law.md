---
id: task-lawdd-gather-law
level: low
status: pending
blocked_by: ["task-lawdd-aarch64-abi-gaps"]
---

# Draft the formal law for `gather`, and bind it to AArch64

Write `proto/dllm.ilk/laws/gather.ilk.lean` and `gather.aarch64.ilk.lean`, following
[bias's law](../proto/mayaz.ilk/laws/bias.ilk.lean). It waits for the [ABI lane](task-lawdd-aarch64-abi-gaps.md), which is
changing the shape of `law_aarch64` and moving its shared parts.

- **Functional:** for `r < R`, word `y[r, t]` is `x[r, cols t]` for `t < n` and `+0.0` for `n ≤ t < ldy`, bit for bit.
- **Footprint:** reads `cols[0:n]` and cells of `x`; writes only `y[0:R, 0:ldy]`; no stack.
- **Preconditions:** `0 ≤ cols t < ldx` from `\cap`. Add `n ≤ ldy`, no wrapping, and `y` apart from `x` and `cols`, and say that
  the drafter added them. `R = 0` and `n = 0` are allowed.

The vocabulary (`within`, `disjoint`, `inCells`, `returns`) is in Mayaz's law file. Share it only if the ABI lane gave it
a home; otherwise restate it and record the cost. Add a NumPy cross-check like `bias`'s.

Note the start and end time in Evidence. Done when both files type-check under `ilk prove` on tosh, the cross-check passes, and
a wrong stride (`ldx` for `ldy`) is caught by it.

## Note from the ABI lane (2026-12-11)

The shape of `law_aarch64` is settled in [bias's](../proto/mayaz.ilk/laws/bias.aarch64.ilk.lean), and its shared parts
are in [Abi.lean](../ilk/lean/IlkLean/A64/Abi.lean): `events`, `respectsStack`, `holdsFrame`, `stackRoom`,
`outsideStack`, `untagged`, `returnsAapcs64`. `gather` has no frame: use `stackRoom limit sp 0`, `outsideStack` for
`x`, `y` and `cols`, `respectsStack limit (events …)`, and leave `holdsFrame` out. `within`, `disjoint` and `inCells`
were not given a shared home (a law helper needs another family's review): restate the ones you need. Copy the four
`a64-…` assumption anchors from [bias.ratify/anchors.toml](../proto/mayaz.ilk/laws/bias.ratify/anchors.toml).

