---
id: task-continuum-print-page
level: low
status: done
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

- **Command:** `python3 proto/clebsch/print/print.py` writes `proto/clebsch/print/out/index.html` (gitignored) from [`print.py`](../proto/clebsch/print/print.py) and [`page.html`](../proto/clebsch/print/page.html). About 0.1 s with current scores, under 1 s when it has to score. Standalone: data and script are inline, no URLs, and a `default-src 'none'` policy.
- **Holds:** the caveats; the sortable scoreboard with the reason for each podium miss; the progress line; measured B/A on Z × N with masked cells, beside a post-2020 plate (308 nuclides, 60 with no measured reference value); the A-axis binding curve (full and zoomed) with every plate; a residual map per plate in σ or keV on one scale; the 16 graveyard records.
- **Verified** with headless Chromium (`/usr/bin/chromium` on gold, `--disable-gpu`, a few seconds each, not run under `tools/gold-slot`): screenshots inspected; a script clicked the sort header, a legend entry, the keV switch and the in-fit switch with no exception (24 maps, 16 kill rows).
- **Adding a plate:** a synthetic plate of a new family in a temporary directory (`--plates DIR --out DIR`) scored and rendered with no code change. `page.html` names no plate or family; the favourite family comes from `score.py`.
- **Differs from the task text:** `print.py` runs a plate builder only when one of its plates is missing (or with `--rebuild`). Running them every time would rewrite tracked JSON (`compute_s`), dirty the tree and count as new inputs to score.
- **Caveats shown beyond those asked:** the `semf` podium pairing above; `compute_s` of published tables is conversion time, not model cost; DL counts fitted cells; post-2020 values are drawn but judge v0 does not score against them.
