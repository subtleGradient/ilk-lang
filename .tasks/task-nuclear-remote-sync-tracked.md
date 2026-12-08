---
id: task-nuclear-remote-sync-tracked
level: low
status: done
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

## Evidence

2026-12-07. `tools/ilk-remote` now builds the transfer list with `git ls-files -z -co --exclude-standard`
(dropping `.git`, `.venv*` and tracked files deleted in the worktree) and sends it with
`rsync --from0 --files-from`. rsync `--delete` is gone. Before the transfer, the script lists the lane on the host,
and `git check-ignore` runs locally on every host file that is not in the list. Files that git would not ignore are
removed from that lane only, along with any parent directories that become empty. Ignored host files
(`proto/build/`, `__pycache__`, run outputs) stay.

Before the fix, cake's `~/ilk-lanes/lane-nuclear/nuclear/cards/data/models/` had only `README.md raw scripts`,
with no `rms.csv` or `sources.csv` (both are re-included with `!` in that directory's `.gitignore`).
Test lane `--lane synctest`, run on both cake (macOS, openrsync on the host) and tosh (Linux). Results were the
same on both hosts:
- `rms.csv` and `sources.csv` (tracked, matched by an ignore rule) arrived.
- An untracked, non-ignored `tools/synctest-scratch.txt` arrived.
- An ignored untracked `tools/__pycache__/x.pyc` did not arrive, and neither did `tools/.venv-synctest/x`.
- After `tools/synctest-dir/gone.txt` was deleted locally, the next sync removed the file and its empty
  directory. It also removed `tools/remote-junk.txt`, which was planted on the host and is not ignored.
  The script printed "removing 2 stale file(s)".
- The planted `proto/build/marker` and `tools/__pycache__/remote.pyc` (ignored) survived, as did the lane's
  `proto/.venv-ref` symlink.
The synctest lane was cleaned on both hosts. Other lanes were not touched.
