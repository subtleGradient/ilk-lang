---
id: task-ilk-mc-golf
level: medium
status: pending
blocked_by: ["task-ilk-mc-golf-lab", "task-ilk-mc-arm-spelling"]
---

# Find the least unfit listing syntax for the cheapest models

The user (2026-12-09): the listing syntax and its DOM, custom elements and
structure may change in any way that makes edits easy, fast and
low-effort, with very tight feedback loops. That goes not just for strong
agents but for **much weaker, cheaper, faster models**. Token-golf it: each
concept should fit in as few tokens as possible, ideally one. Run competing
hypotheses concurrently, and keep iterating toward the least unfit shape.

Hard constraint: every variant is exactly 1:1 with the machine words (round
trip on the corpus), so the binary never depends on which syntax is used.
Generators (`<ilk-gen>`, see [the hello
experiment](../proto/notes/ilk-mc-hello.md)) are allowed. They keep the
expanded words in the file, so they are not macros.

Done when a syntax wins on the measured success-per-token frontier across
at least three cheap model families, its spec replaces the current one in
[the listing design](../proto/notes/ilk-mc-listing-design.md), the table
and the tools follow, and the losing hypotheses and their numbers are kept
in the lab's results.
