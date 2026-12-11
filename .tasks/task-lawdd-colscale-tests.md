---
id: task-lawdd-colscale-tests
level: low
status: pending
blocked_by: []
---

# Test `colscale/aarch64` as hard as we can before proving it, with mutants from someone who can't see the tests

This decides whether the proof was worth having, so do it before the proof starts.

- **Bounded run**, with [bounded.py](../ilk/bounded/bounded.py): every `R` and `L` up to stated sizes, strides at and past `ceil16(L)`, arrays
  against unmapped pages on both sides, values from an edge pool and at random. Compare bit for bit with the correctly rounded
  product; two NaNs count as equal. Record `bounded`.
- **Eight blind mutants.** Ask a fresh agent for eight plausible mistakes in this cell. Give it only the listing and column `colscale`
  in [spec.ilk](../proto/common.ilk/spec.ilk): not the tests, the proof or this task. Use another model family if one is available. If not,
  say so. Commit its eight before running any of them, and don't replace one because it is caught.
- **Table:** for each mutant, does `\ev` catch it, and does the bounded run?

Record start and end times, and generated tokens: `opencode api GET /api/session/$OPENCODE_SESSION_ID`, `output` plus `reasoning`,
at the start and at the end. Done when `bounded` is recorded on cake and the table is in Evidence. Don't change the bounded domain after
seeing the mutants.

## Sealed mutants (orchestrator, 2026-12-11)

Eight mutants were written by Claude Opus 5.5 in an empty folder outside the repository. It saw only the routine in Arm assembly and
its contract, not the tests, the proof or this task. Same model family as everyone else here; no other was available.
`mutants.md` sha256: `cfa81376dfccd6d0039217ccf5526a18949b82d39a7beeb5a51b102ce008252f`. The text is added once the bounded domain is committed.
