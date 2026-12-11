---
id: task-ilk-merge-per-record
level: low
status: pending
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
