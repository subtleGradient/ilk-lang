---
id: task-ilk-mc-author-set
level: low
status: pending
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
