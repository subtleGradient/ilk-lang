---
id: task-nuclear-remote-sync-tracked
level: low
status: pending
blocked_by: []
---

# Make `tools/ilk-remote` sync every tracked file, even if `.gitignore` would exclude it

Found during the cards close-out (`345d541`). `tools/ilk-remote` rsyncs with `.gitignore`
exclusions, but rsync ignores git's `!` negations and git's "tracked files are never ignored"
rule. Committed inputs such as `nuclear/cards/data/models/rms.csv` and `sources.csv` never reach
cake or tosh, so a remote run can silently use regenerated or missing inputs. Fix: build the
transfer list from `git ls-files -co --exclude-standard` (tracked plus untracked-not-ignored), or
an equivalent. Keep the existing behaviour for venvs and `.git`.

Done when a remote `ls` of a lane shows those tracked files, a test proves that a tracked file
matched by an ignore rule arrives, and [tools/README.md](../tools/README.md) says so.
