---
id: task-ilk-mc-arm-spelling
level: low
status: done
blocked_by: []
---

# Listings are written in standard Arm

Every wave in [the syntax lab](../proto/notes/ilk-mc-golf/README.md) points the same way. Standard Arm (h2, h2s) was cheapest for both Haikus, and Qwen3.5-4B
solved 18 of 18 with it against 16 of 27 for the strict non-Arm spellings, today's included. Adopt it.

This is two model families, not the three [the parent task](task-ilk-mc-golf.md) asked for: LFM3-1.7B was too slow to rank anything. It is enough to act on,
because the change is cheap to undo: the words don't move, only their spelling.

- **One canonical spelling per word**, so a diff still shows only real changes: what `objdump` prints, with labels for targets, where that is one to one.
  Where an alias hides which encoding a word has (`mov` is six of them), keep the round trip exact, and say how.
- **Read leniently, store canonically:** accept spacing, `#` or not, and equivalent aliases that name one word. The tool rewrites to canonical. Anything
  ambiguous is an error with file:line, never a guess. Label numbers need not be in order while writing.
- **Errors teach:** say what was expected, and the nearest valid line. Weak models live or die by this.
- Words outside the table stay raw, as now. Keep the HTML, the annotations, the generators and the viewer, which shows the encoding on hover instead.
- Convert every listing, `hello.ilk` included, and its `svc` program if that is cheap. No word, cell hash, proof or label may change.

Done when all listings are converted with identical words, the round trip holds on every cell and a million random words, the lab's `add1`, `max` and `strlen` tasks
can be done with the real tool, the viewer works, and the design note says what changed and why.

## Evidence (2026-12-11)

**Done.** The rules are in [the design note](../proto/notes/ilk-mc-listing-design.md) §4, the reasons and costs in §13.

| criterion | result |
|---|---|
| listings converted, same words | all 11, `hello.ilk`'s `svc` program included. Words, code/data kinds and line numbers equal the old reader's. The rebuilt hello program is byte-identical to the published one |
| no hash, proof or label changed | nothing under `ilk/lean/` changed. `ilk status` prints the same text as before for mayaz, dllm and common (gold). On cake, `ilk check` ran 57 mayaz and common cells again: every hash and result is the same, so I did not commit the new dates. Both proofs were reused from the ledger |
| round trip | every cell, and 1,000,000 random words in 67 s (tosh) |
| the lab's `add1`, `max`, `strlen` | pass the lab's grader through `ilk fmt`'s reader and the repository's own table: [realtool.py](../proto/notes/ilk-mc-golf/realtool.py) |
| the viewer | headless Chromium on tosh: 722 words in 11 listings, 0 errors; hover, label jump, gutter and the offline fallback work. In node it reads 21,393 words as Python does |

Also checked:

- [`ascheck.py`](../ilk/mc/ascheck.py): 68,038 lines in every spelling, typed carelessly, are the same words to GNU `as` (gold); 20,570 to Apple clang (cake), which
  refuses 203 of them (`ldp` of one register twice). Of about 15,000 lines with a typing slip that still read, none is a different word to the assembler.
- `armcheck.py` (65 of 65 entries against Arm's XML) and `leancheck.py --lean` (45,662 words, 0 differences), on tosh.
- `test_mcgate.py`, `test_labels.py`, `test_ilk.py` on gold, and the lab's `mcgolf selftest`.
- The 18 listing mutants were translated, and each has the words it had. So the bounded runs and the proof mutants were **not** rerun.

**`ilk fmt FILE`** takes a hand-edited listing, writes the header and the canonical form, or reports every error with file:line and the nearest line that reads.
It takes 0.1 s on gold for all 11 listings. An author can start from `<ilk-mc>` and instructions, with any label names.

**Choices**

- One canonical text per word even where Arm ignores bits (`dup` from a register, a narrow mask in `and`): the text belongs to the word an assembler makes, the rest are
  `.inst`.
- Only `svc` was added to the table. It is for whole programs, and a cell that holds one is refused. `ldrb`, `csel`, `cbnz` and `sub` are not there, because no listing uses
  them; the error names a substitute. This has a price: `strlen` takes 26 words without them, and the lab's reference takes 7.

**Not measured:** a weak model working with `ilk fmt` itself. The lab measured its own checker, on nearly the same spellings.

**Cost:** the listings went from 9,124 to 12,876 o200k tokens (1.41 times); instructions, labels and data alone from 6,078 to 10,236 (1.68 times).

**For the user's push:** the viewer tag `mc-v1` does not exist yet. It must point at a commit that has this viewer, or the CDN fallback can't read the new listings.
