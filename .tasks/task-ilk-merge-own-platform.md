---
id: task-ilk-merge-own-platform
level: low
status: pending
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
`proto/mayaz.ilk/bin/README.md` still works, and the change ships with the next `ilk.py` edit that already
requires re-checking drivers, since any `ilk.py` edit changes every unit hash.
