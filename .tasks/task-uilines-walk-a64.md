---
id: task-uilines-walk-a64
level: low
status: pending
blocked_by: ["task-uilines-research"]
---

# The UI-lines walker as an AArch64 cell

Write [walk.py](../proto/notes/jsx-for-machine-code/walk.py)'s walk as an ILK machine-code listing (the hello/tick
experiment rules; a package `proto/uilines.ilk` exempt like them, or a cell beside Flight's scanners). Input: a
byte buffer and its length; output: the node array `(parent, role, label span, attribute spans)` and an error code
with a byte offset. Share the newline/quote scanning with the Flight encoder's cells where it is the same work
([task-flight-a64](task-flight-a64.md)); say what sharing costs each proof.

Evidence: `conform` against `walk.py` on the reference apps, every indent answer in `runs/*/raw/` (models write
messy inputs; that is the point), and generated inputs (random trees printed by `ui.emit`, plus mutations: unclosed
quotes, tabs, deep nesting, 64 KiB labels). Then `bounded` over a stated domain, and the walk law (tree equals the
reference parser's) as a draft Lean statement.

Done when conform passes on renegade or cake and the cell reaches `bounded`, with the label ladder printed.
