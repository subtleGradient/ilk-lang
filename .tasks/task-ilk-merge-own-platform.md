---
id: task-ilk-merge-own-platform
level: low
status: done
blocked_by: []
---

# Make `ilk merge` take only the other machine's own evidence

`ilk merge PKG LEDGER` takes the other ledger's records for every platform except this host's. A machine whose
ledger started as a copy of another's still holds that copy's records. Merging it brings stale records back over
fresher ones.

On 2026-12-06, tosh's ledger had begun as a copy of the M1's, so it still held old `darwin-arm64` records. Merging
it replaced the M4's fresh records, which had been merged minutes earlier, and the M4's ledger had to be merged
again. Commit `ce69d76` records this.

Take a platform's records only from the ledger whose checker produced them, for example by keeping the newest
`checked` time per platform, or by the checking host's identity in the record. Report what was skipped.

Done when merging a stale copy leaves fresher records in place, the two-machine workflow in
[`proto/mayaz.ilk/bin/README.md`](../proto/mayaz.ilk/bin/README.md) still works, and the change ships with the next `ilk.py` edit that already
requires re-checking drivers, since any `ilk.py` edit changes every unit hash.

## Evidence (2026-12-06, `gold`, M1 Air, Linux aarch64)

- **Change.** `cmd_merge` takes another platform's records only when that ledger's newest `checked` time for the
  platform is later than ours. When it takes them, it still replaces them wholesale. It prints
  `skipped <platform>: theirs checked …, ours …` for every platform it leaves alone. It still never takes this
  host's platform. Bud measurements come over per entry, only when their `at` is newer. Toolchain pins and history
  are merged as before.
- **Tests** (`python3 proto/ilk/test_ilk.py`, class `Merge`). Here is `linux-aarch64` holding fresh
  `darwin-arm64` records. Merging a tosh ledger that began as an old copy keeps the M4 records and bud entries,
  takes tosh's `linux-x86_64` records and reports `skipped darwin-arm64`. A newer M4 ledger replaces its platform
  wholesale. Re-merging the same ledger is a no-op that reports the skip. A newer record for this host's own
  platform is never taken. Mutation check: with the old "always take" rule, the stale-copy and re-merge tests fail.
- **Docs.** The two-machine workflow in [`proto/mayaz.ilk/bin/README.md`](../proto/mayaz.ilk/bin/README.md) is unchanged in its commands. It now says
  merges are newest-wins per platform, can run in any order and are idempotent, and that the rule trusts the
  machines' clocks.
- **Ships with** the evidence-identity `ilk.py` change (same branch). Every unit is rechecked anyway: see
  `task-ilk-exclude-impl-docs-from-evidence-hash` for the per-host `check`, `build`, `merge` path. This lane did not
  run a real cross-machine merge.
