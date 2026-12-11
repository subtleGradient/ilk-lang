---
id: task-lawdd-colscale-tests
level: low
status: done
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

## Evidence (2026-12-11)

**Started 02:16:43 EST, at 422 generated tokens; ended 03:04:08, at about 44,011** (the session's first reading, taken after its first reply; session `ses_d9c09ed9dffe6xGB1ZSrp3KHIE`).

**Reached: `bounded`** for `common:colscale/aarch64@darwin-arm64`, cell hash `251696176af06b94`. Missing: `swept`, `golden`,
`footprint-proved`, `proved`. The domain was frozen in `7478727`, before this lane had the blind mutants, and hasn't changed since.

- **Run on cake:** 2,296,387 inputs, 20.7 billion products, 1,010 s with cake also running other lanes. Part H, the sizes past 2^31, took 909 s of it;
  everything else took 101 s. The domain is stated in [colscale_bounded.c](../proto/common.ilk/laws/colscale_bounded.c); the record is
  [colscale_bounded.result.json](../proto/common.ilk/laws/colscale_bounded.result.json).
- **Reference:** the product is computed in integers, not by the chip's own FMUL. It agrees with C's float product on every pool pair and
  2^26 drawn pairs, and with `\law` on 121 cases under ilk's checker.
- **Contract tested:** `R >= 1`, `L >= 1`. With `R = 0` or `L = 0` the cell still writes, and `\cap` doesn't say so;
  [the registers task](task-ilk-check-registers-and-empty-sizes.md) corrects it.
- **Stricter than the signature:** `r` and each row of `y` end at column `ceil16(L)`, though the signature allows `ld`. This is `\cap`'s
  "columns to ceil16(L)", applied to reads as well.
- **Not tested:** FPCR other than 0; `y` overlapping `r`; what columns `L` to `ceil16(L)` of `y` hold afterwards; FPSR flags. Every shape in
  parts A to D uses one draw of words.

### Planted faults (this harness's author's own; not the eight)

Predicted before the run; all held.

| fault | `\ev` | bounded |
|---|---|---|
| one row too many | caught | caught |
| last four columns use the wrong part of `r` | caught | caught |
| one column step too many when `L` is a multiple of 16 | caught | caught |
| column counter in x19 | **slips** | caught |
| FMULX for FMUL in columns 12 to 15 (differs only for zero times infinity) | **slips** | caught |
| row count compared in 32 bits | **slips** | caught, by part H only |

## Sealed mutants (orchestrator, 2026-12-11)

Eight mutants were written by Claude Opus 5.5 in an empty folder outside the repository. It saw only the routine in Arm assembly and
its contract, not the tests, the proof or this task. Same model family as everyone else here; no other was available.
`mutants.md` sha256: `cfa81376dfccd6d0039217ccf5526a18949b82d39a7beeb5a51b102ce008252f`. The text is added once the bounded domain is committed.

### The eight blind mutants

**The bounded run catches 8 of 8. `\ev` catches 7.** Predicted before the run; all held. So none is left for the proof to be the
only one to catch, which is the "stop" row of [retro 2](../proto/notes/lawdd-retro-2.md). [Retro 3](task-lawdd-retro-3.md) applies the rule.

"Gate" is `\ev` plus the calling-convention and empty-size checks of lane/check-registers, run with that lane's own code at `8d0f9f1`
(work in progress there). **It catches 8 of 8** in 9 small cases.

| # | mutant | `\ev` | gate | bounded | first caught in the bounded run by | damage with arrays as large as the signature allows |
|---|---|---|---|---|---|---|
| 1 | r-rewind-hoisted | caught: wrong value | caught | caught | guard page, R=2 L=1 ld=16 | wrong values; reads past `r` |
| 2 | row-gap-from-L | caught: wrong value | caught | caught | guard page, R=2 L=1 ld=16 | wrong values; writes past `y` |
| 3 | full-blocks-only | caught: wrong value | caught | caught | wrong value, R=1 L=17 ld=32 | wrong values |
| 4 | inclusive-bound | caught: write past `y` | caught | caught | guard page, R=1 L=16 ld=16 | writes past `y`; wrong values when `ld` = L |
| 5 | counter-in-bytes | caught: wrong value | caught | caught | wrong value, R=1 L=17 ld=32 | wrong values |
| 6 | ld4-for-four-registers | caught: wrong value | caught | caught | wrong value, R=1 L=2 ld=16 | wrong values |
| 7 | callee-saved-vectors | **slips** | caught: d8 to d15 changed | caught | register check, R=1 L=1 ld=16 | calling convention only |
| 8 | rows-counted-by-L | caught: write past `y` | caught | caught | guard page, R=1 L=2 ld=16 | writes past `y`; wrong values when L < R |

- **None is caught only because the contract tested is stricter than the signature.** The last column comes from
  [diag.c](../proto/notes/colscale-blind/diag.c), which gives `r` and every row of `y` all `ld` words and still finds each mutant at fault.
- **No hangs, and nothing from the costly parts:** part A caught all eight, at L of 17 or less and R of 2 or less.
- **The empty-size check played no part.** `colscale`'s corrected `\cap` rules out R = 0 and L = 0, so it adds no case here.
- **Provenance:** `mutants.md` matches the hash sealed in `5d1d75b`. The edits are in
  [colscale_blind.json](../proto/common.ilk/laws/colscale_blind.json), committed in `dacd8be` before any ran.
  [check_translation.py](../proto/notes/colscale-blind/check_translation.py) assembles the author's text and finds the same words and the same
  disassembly for all eight. Nothing was repaired, replaced or dropped.
- **Limits:** eight mutants, by the same model family as the cell and the tests. Their author knew the contract, and most of the mistakes
  are large. They say little about rare faults.
- **Rerun:** the real cell passed the same 2,296,387 inputs again, in 960 s. The record is from this run.
