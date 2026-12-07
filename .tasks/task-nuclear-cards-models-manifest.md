---
id: task-nuclear-cards-models-manifest
level: low
status: pending
blocked_by: []
---

# Commit the model-table raw manifest so a clean tree can rebuild the card site

`nuclear/cards/data/models/.gitignore` ignores `*.csv`, which also matches
`raw/manifest.csv`. That file holds the sha256 pins that `scripts/build.py`
reads at line 35. It exists only in the gold worktree and was never committed.
Found 2026-12-07 during the cards closeout: on cake (`tools/ilk-remote --lane closeout`),
`ilk-python -B nuclear/cards/build/build.py` built the derived and measured layers. It then failed in
`ensure_models` with `FileNotFoundError: …/data/models/raw/manifest.csv`, so no `site/` was produced.

Done when the manifest is tracked, for example with `!raw/manifest.csv` in that `.gitignore`. A clean sync must
also run `python3 -B nuclear/cards/build/build.py` to completion on tosh or cake and regenerate `site/index.html`,
`site/grid.js` and the card pages. Record the card-page count and the host in Evidence.
