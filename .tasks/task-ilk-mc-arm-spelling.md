---
id: task-ilk-mc-arm-spelling
level: low
status: pending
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
