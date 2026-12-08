---
id: task-nuclear-cards-models-manifest
level: low
status: done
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

## Evidence (2026-12-07)

- **Fix.** `nuclear/cards/data/models/raw/manifest.csv` is now tracked. It is 5.4 kB of fetch metadata: file, URL,
  UTC time, bytes, sha256 and gzip flag for 26 files. Every sha256 matches what `scripts/build.py` checks. The
  `.gitignore` there now anchors `/*.csv` to its own directory rather than adding `!raw/manifest.csv`. The
  `tools/ilk-remote` rsync `:- .gitignore` filter does not honour git's `!` re-includes, so with the first try
  the manifest was still left out of the cake sync and the build failed the same way.
- **Clean rebuild.** On cake (`tools/ilk-remote --lane closeout2 --no-merge cake -- … ilk-python -B
  nuclear/cards/build/build.py`), the run exited 0. The model CSVs were absent after the sync, so it regenerated
  them through `ensure_models`. It wrote `site/index.html`, `site/grid.js` and **25677 card pages**: 13370 ground
  states, 2290 states and 10017 other, with 896 dossiers. The same tree built on tosh gave the same counts and
  25722/25722 site files with identical sha256.
- **Diff against gold's local `site/`.** The local build dates from Dec 6 23:30 and predates the block-bond-v2 and
  dossier commits. Of 25584 files, 14824 are identical, 10760 differ and 137 card pages plus 1 note are new on
  cake. The sampled `nuc-1-1` diff contains only those later additions. The local `site/` is generated and
  gitignored and was not refreshed here.
- **Sync quirk, not fixed here.** For the same reason, the rsync also drops the committed `rms.csv` and
  `sources.csv`. The build regenerated `sources.csv` byte-identical to HEAD. `rms.csv` is not needed for the site.
  Lanes cleaned on both hosts.
