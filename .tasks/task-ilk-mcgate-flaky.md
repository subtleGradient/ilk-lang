---
id: task-ilk-mcgate-flaky
level: low
status: done
blocked_by: []
---

# `ilk/test_mcgate.py` sometimes fails on gold

Seen 2026-12-11 by the checker-hash lane: one failure in six runs, and one in two with the older tool, so it predates that change. No log was
kept. The last "flaky" test here was a real bug (`task-ilk-flaky-tosh`), so treat it as one. Capture the failing output first.

Done when the cause is named with the captured failure, and 20 runs in a row pass.

## Evidence

2026-12-11, gold (aarch64 Linux), each run through `tools/gold-slot`, one at a time.

- **Cause.** The test put its temporary packages in `proto/build` only when that folder already existed, and fell
  back to `/tmp` otherwise. `ListingOnly.test_lean_words_file` calls `a64cell.extract`, whose `repo_path` refuses a file
  outside the repository. `proto/build` is gitignored, so a fresh worktree (every new lane) lacks it, and the test run
  itself creates it (`ilk.cpu_probe` writes `proto/build/probe/aarch64_amx`). So the first run in a fresh worktree, or
  after `proto/build` was removed, failed; later runs passed. Not a race, not concurrency.
- **Captured failure** (first run in this fresh worktree):

  ```
  ERROR: test_lean_words_file (__main__.ListingOnly.test_lean_words_file)
    File "ilk/test_mcgate.py", line 140, in test_lean_words_file
      fx = a64cell.extract(str(self.pkg), "bias", "aarch64")
    File "ilk/a64cell.py", line 347, in extract
      lines = [(repo_path(src), n) for n in lst.lines]
    File "ilk/a64cell.py", line 286, in repo_path
      die(f"{f} is outside the repository {REPO}")
  a64cell: /tmp/ilk-mcgate-cmn917he/fx/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm is outside the repository /home/tom/Work/tries/2026-12-05-assembly-code-wt/mcgate-flaky
  SystemExit: 2
  Ran 11 tests in 30.225s
  FAILED (errors=1)
  ```

  Reproduced on demand: with `proto/build` present the next run gave `OK`; after `rm -rf proto/build`, `FAILED (errors=1)` again.
- **Fix.** `ilk/test_mcgate.py` only: a new `scratch()` creates `proto/build` if it is missing and returns it. All four
  temporary-directory sites (`ListingOnly.setUpClass`, `Gate.drift`, `Gate.test_build_refuses`,
  `Gate.test_prove_refuses`) use it. `ilk/ilk.py` is unchanged.
- **20 in a row.** 20 consecutive runs, all `OK`, with `proto/build` removed before every odd-numbered run, so 10
  runs started from the fresh-worktree state.
