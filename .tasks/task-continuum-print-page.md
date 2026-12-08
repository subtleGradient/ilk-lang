---
id: task-continuum-print-page
level: low
status: pending
blocked_by: ["task-continuum-print-score", "task-continuum-graveyard"]
---

# The First print page

`proto/clebsch/print/print.py` runs the plate builders and the scorer, then writes `out/index.html`. The page is static, self-contained and has no network dependencies. It holds:
1. the Z × N heatmap of measured B/A, with a post-2020 overlay and the masked (unmeasured) cells shown as such;
2. a small multiple per plate, coloured by residual in σ, sharing one colour scale;
3. the A-projection binding curve with every plate overlaid (the A-axis continuum plate visible as a short line);
4. the scoreboard table, sortable;
5. the graveyard;
6. the progress line from `history.jsonl`.

Labels are honest: say that judge v0 has no anti-memorization gate yet, and that only ink N2 is printed.

## Evidence
