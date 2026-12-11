---
id: task-ilk-mc-author-set
level: low
status: done
blocked_by: ["task-ilk-mc-arm-spelling"]
---

# Give authors the everyday instructions, and test `ilk fmt` on weak models

The table holds what our own cells use, so a new program can't have `ldrb`, `strb`, `sub`, `csel`, `cbnz` or `tbz`, and `strlen` takes 26 words
instead of 7. ILK is for writing new small programs, so the table needs the everyday integer set.

- Add the instructions the lab's tasks needed plus what a person would expect beside them. Keep it to about 40, written down as a list with
  the reason for each. Check every entry against Arm's XML, `objdump` and the round trip, as the rest are.
- The table is for writing. The Lean model is separate and doesn't grow: a cell using an instruction the model lacks is tested, not proved,
  and `ilk` says so.
- Then run the lab's tasks, easy and hard, with the **real** tool as `./check` (`ilk fmt` plus the grader), on Haiku and on Qwen3.5-4B served from
  cake, isolated. Read the failures, fix the errors that misled them, and run again. Report both rounds.

Done when `strlen` is 7 to 10 words, both models' results are in the lab's README for before and after, and each error message changed has the
failure that prompted it.

## Evidence (2026-12-11)

**Done.** All four parts:

- **The set.** 40 instruction groups, 111 table entries in all (65 before, plus 44 here and master's `fcvtl` and `fcvtn`). The list and the reason for each are in
  [the authors' set](../proto/notes/ilk-mc-author-set.md).
  - `armcheck.py`: 111 of 111 match Arm's XML 2026-09 (tosh).
  - `ascheck.py`: every spelling, typed carelessly, gives the same word in GNU `as` 2.46 (gold) and Apple clang (cake). objdump agrees with every canonical line.
    Clang caught writeback loads into their own base register, which are now refused.
  - The round trip holds on every cell and on 1,000,000 random words (tosh), and the viewer reads 21,459 words as Python does.
- **`strlen` is 6 words:** `mov x1, x0` / `L1:` / `ldrb w2, [x1], #1` / `cbnz w2, L1` / `sub x0, x1, x0` / `sub x0, x0, #1` / `ret`. The criterion said 7 to 10; it was 26 before.
  [realtool.py](../proto/notes/ilk-mc-golf/realtool.py) grades it, together with `add1` and `max`.
- **Lean is untouched.** Nothing under `ilk/lean` changed. `ilk fmt` and `ilk status` say "can be tested, not proved: the Lean model lacks …" for a cell that uses
  an instruction the model can't decode. `leancheck --lean` passes on 45,964 words (tosh).
- **Both models, both rounds** are in [the lab's README](../proto/notes/ilk-mc-golf/README.md), with every changed message and the failure that prompted it.
  - Haiku: 36/36 both rounds, at 1,051 and then 1,126 agent tokens.
  - Qwen3.5-4B: 9/18 both rounds.
- **The evidence stays valid.** I merged master twice. Every check version (`ilk checks`) and every label (`ilk status` for mayaz, dllm and common) equals master's,
  so no record is voided. An error message I had reworded in `mcgate.py` would have changed every check's version, so it keeps master's wording.

**Not done or not shown:**

- The three message fixes from Qwen's round 2 were not tested in another round.
- Qwen's harder failures (memcmp, reverse) are wrong programs. Better messages did not change that.
- Tasks were cut for Qwen (sumto, zero16, utoa, sort, axpy, debug) and for both models (the four tasks with generator blocks).

