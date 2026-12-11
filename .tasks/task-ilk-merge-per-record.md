---
id: task-ilk-merge-per-record
level: low
status: done
blocked_by: []
---

# `ilk merge` should choose per record, not per package

`ilk merge` compares check times for a whole package on a platform and takes or skips the block. On 2026-12-11 that nearly replaced good `mayaz`
records with a lane's stale ones, and earlier it skipped a host's new record because another in the block was newer. Git conflicts in
`proto/ledger.json` happen on almost every lane merge, and were resolved by hand five times in two days, once wrongly.

- Choose per record: a record valid for the files here beats a stale one; between two valid ones, keep the newer, and carry over a `bounded` or
  `speed` entry that still holds. Never drop a valid record for a stale one. Say what was taken and why.
- Make git use it: a merge driver for `proto/ledger.json`, so a lane merge can't leave conflict markers in it. Say how a fresh checkout gets it.

Done when tests cover each rule, and merging the ledgers of `1f181e3` into `aa66459` keeps every label of both that holds for the merged files.

## Evidence (2026-12-11, lane `lane/merge-records`)

- **Rule**, written once in [ilk/ledgermerge.py](../ilk/ledgermerge.py). `ilk merge` and the git driver both use
  it, one record key at a time. A key only one side has is kept; with a git base, a deletion counts only where the
  other side left the record as it was. Two records with the same identity are valid or stale together, and the
  newer is kept: a cell's `hash` and `checks`, or a proof's or ratify record's `inputs`. Any other pair is judged
  against the files without running anything. A cell hash is recomputed as `ilk status` does it, with the record's
  own os and arch (machine, link flags), its toolchain pin and its device `driver`. Its `checks` are compared with
  today's versions. Proofs use `labels.proof_inputs`, and ratify records use ratify's manifest. A current record
  beats one whose hash holds with fewer current checks, which beats a stale one. Ties go to the newer, then to ours.
  The kept cell record takes the best `bounded` and `speed` entries of the two that still hold. A record that can't
  be judged (no pin, a device record without a driver, an unknown key form, an unreadable input) keeps ours, is
  reported as NOT TAKEN, and makes the merge exit 1. The old "this host's platform is never replaced" rule is gone:
  in a git merge both sides hold gold's records, so per-record validity decides instead.
- **Faithfulness check.** The judge recomputed every cell record in today's `proto/ledger.json` for its own
  platform, read-only, on gold. It reproduced the recorded hash for 113/128 darwin-arm64 and 102/127 linux-x86_64
  records. The others, and all 144 linux-aarch64 records, are stale under today's files and checks; `ilk status`
  agrees for linux-aarch64 (spot-checked).
- **Git.** `.gitattributes` maps `proto/ledger.json` to `merge=ilk-ledger`. `.githooks/post-checkout` and
  `pre-commit` run `tools/ilk-ledger-merge --install`, so the existing one-time `core.hooksPath .githooks` setup
  also installs the driver. During a merge, git's worktree still holds HEAD, so the driver builds the merged tree
  itself. It finds theirs in git's `GITHEAD_<sha>` (checked: `git merge` sets it, `git rebase` doesn't), runs
  `git merge-tree --write-tree`, extracts the tree (0.5 s for ilk/ and proto/), and judges there with that tree's
  ilk code. Without a merged tree (a rebase, a cherry-pick, or a conflict in another file), a record only one side
  changed since the base is taken from that side. A record both sides changed keeps ours, the driver reports it,
  and git leaves the file conflicted with theirs in stage 3. With no driver installed, git's text merge leaves
  conflict markers as before, so no record is lost silently.
- **ilk-remote** runs `ilk merge proto LEDGER`. On exit 1, it keeps the fetched ledger and prints its path; the
  fetch counts as incomplete.
- **Check versions unchanged.** `ilk checks` printed the same output before and after the change (rand
  7389c4957e22, empty e2e425af8122, exh 63601f39f3d6, golden b50ffb5bf366, pairs 822969f034e6, bounded
  81a84a38471e).
- **Tests.** [ilk/test_ledgermerge.py](../ilk/test_ledgermerge.py) has 17 tests, covering each rule: one-sided
  keys and base deletions, equal records, same identity with no files, a valid record beating a newer stale one, the
  newer of two valid records, a changed check ranking below a current one, a cell that no longer exists counting as
  stale, hashes depending on the record's platform (equal to `ilk.cell_hash` here), bounded and speed entries carried
  only while they hold, the no-files base rule and its conflict, unjudged records keeping ours with exit 1, the other
  ledger sections, the `ilk merge` report, and two real git repos (a `git merge` judged in the merged tree, and a
  rebase that conflicts with theirs left in stage 3). The old per-platform `Merge` tests were removed from
  test_ilk.py, which now imports these. `python3 ilk/test_ilk.py`: 145 tests OK (25 skipped, as before), on gold.
- **Replay** (`tools/ledger-merge-replay aa66459 1f181e3`, on gold, 5 s). A real `git merge` in a throwaway worktree
  used the driver and judged in the merged tree. It finished with no conflict and took 18 records from theirs, all
  with the same cell and checks and newer on theirs (the six float cells' aarch64, c99 and metal records on
  darwin-arm64). For every record of both sides, `--compare` recomputed the label against the merged files: 402
  keys, every label of either side that holds is kept (184 built, 163 sampled, 28 swept, 15 golden, 9 bounded). The
  same comparison on the hand-made merge `2a91f06` finds 6 labels lost: the `bounded` rung of the six cells on
  darwin-arm64, which `90e8a5b` re-ran. Merging `1f181e3` into today's ledger takes no record and restores 6 lane
  history entries that the hand merge dropped. That run was a demo, and its output was not committed.
- **Not covered.** The driver path was tried with this repo's ledgers and the test repos. It hasn't yet run in a
  real lane merge, and the ilk-remote exit-1 path hasn't run against a host. Records judged by proof or ratify
  inputs are covered by the same-identity test and the code path, with no judged test fixture, because that needs a
  Lean law.
