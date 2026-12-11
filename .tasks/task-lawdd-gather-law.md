---
id: task-lawdd-gather-law
level: low
status: done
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

## Evidence (2026-12-11)

**Started 01:27:41, ended 01:34:57 (EST).** No token count was recorded.

| step | time |
|---|---|
| read the tasks, notes, `bias`'s files and the tools; generate the cell's Lean words on gold | 01:27:41 to 01:28:30 |
| write both law files; they type-check on tosh on the first try | to 01:30:25 |
| anchors, scope, cross-check and its mutants (one broken run, one mutant reworded) | to 01:33:00 |
| test suites on tosh, then this text | to the end |

**Reached: `draft`.** Done as this task defines it, and nothing more: no proof exists, and the law is not cross-checked in the
ladder's sense (that needs G1 and G3 of [the procedure](../ilk/lean/RATIFY.md)).

- **Law:** [gather.ilk.lean](../proto/dllm.ilk/laws/gather.ilk.lean) (89 lines) and
  [gather.aarch64.ilk.lean](../proto/dllm.ilk/laws/gather.aarch64.ilk.lean) (58), against 212 and 90 for `bias`.
- **Words:** [DllmGatherAarch64.lean](../ilk/lean/IlkLean/A64/Cell/DllmGatherAarch64.lean), 24 words, sha256 `0cd16063d2fc586a`.
- **Type-check:** `ilk prove proto/dllm.ilk --col gather` on tosh exits 1, on purpose. It refuses a law without a proof, so
  [the placeholder](../proto/dllm.ilk/impl/aarch64/gather.ilk.lean) proves only `worked_example`, and the only thing
  reported missing is `law_aarch64_proof`. Output: `earns: nothing (the proof did not check)`. `#print axioms law_aarch64`:
  `propext`, `Quot.sound`. The failing record is not committed.
- **Cross-check:** [xcheck.py](../proto/dllm.ilk/laws/gather.ratify/xcheck.py), tosh: 1,124 shapes with 181,068 words of `y`,
  equal to spec.ilk's `\law` run by NumPy on float32, NaN payloads included. With one bit of `y` changed, `functional` fails
  all 6,889 times. `pre` holds on every shape, and answers 16 hand-written calls at its edges as expected.
- **Wrong stride:** `ldx` for `ldy` is caught (456 differences). So are the 7 other edits of the law in `--mutants`.
- **Not covered by the cross-check:** `footprint`, and the binding in `law_aarch64` (registers, the rows of `x`). Nothing has tested
  those yet. A wrong one should make the proof fail, unless the cell is wrong in the same way.
- **`ilk ratify`**, tosh: `draft`. G1 fails only on the AAPCS64 checklist's missing outside review, as for `bias`. The other
  gates have no artifacts. Its record is not committed: gold reads it as stale.
- Tests, tosh: `test_labels` 27, `test_ratify` 43 (1 skipped), `test_ilk` 108 (2 skipped), `test_mcgate` 11 (6 skipped), all OK.

### Preconditions

From `\cap`: `0 ≤ cols t < ldx`. **Added by the drafter:**

| where | condition | why |
|---|---|---|
| `pre` | `n ≤ ldy` | else the rows of `y` overlap |
| `pre` | no buffer passes 2^64 | addresses are natural numbers in the law |
| `pre` | `y` apart from `x` and from `cols` | else writing `y` changes an input |
| `law_aarch64` | entry at the first word, return address outside the cell | `Returns` stops when the PC first equals `x30` |
| `law_aarch64` | `stackRoom limit sp 0`; three `outsideStack` | the stack rule; a caller's buffer is not below SP |
| `law_aarch64` | three `untagged` | the model has no tags |

Left out because nothing needs them: alignment (the model allows unaligned words, and so does the cell), `ldx > 0`, SP mod 16.
There is no `pre_aarch64`. An empty buffer still has to meet the address conditions, which costs a caller nothing real.

**Reads of `x`:** the law allows any cell of `x[0:R, 0:ldx]`, not only the chosen ones, because `\cap` says `reads x`.

### Reuse

- **From Abi.lean, unchanged:** `stackRoom`, `outsideStack`, `untagged`, `returnsAapcs64`, `respectsStack`, `events`. `returns` did not
  have to be written again.
- **Restated:** `within` and `disjoint`, two lines of Lean and two anchor lines. `inCells` was not needed: `y` is written whole.
- **Copied:** the four `a64-…` anchors, with this cell's numbers, and the shape of `law_aarch64`.
- **Rewritten:** the cross-check (245 lines, `bias`'s has 296). Only the decidability instance carried over. `bias`'s names its
  column and its argument types in the code. This is the part worth sharing if a third cell comes.
