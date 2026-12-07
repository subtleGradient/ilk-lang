---
id: task-nuclear-remote-detach
level: low
status: done
blocked_by: []
---

# `tools/ilk-remote`: detached runs that survive SSH drops

Three times on 2026-12-07 an SSH disconnect to tosh killed a long remote run, or lost its receipt
(the M04 rerun, the α-gas batch, and the heavy-anchor forecast shard). Workers have started writing
ad-hoc wrappers. Add this to the tool:

- **`--detach`:** start the command on the host under `setsid nohup` (or `systemd-run --user`
  where available) in the lane, writing stdout/stderr and the exit code to `.ilk-remote/<job>.{log,rc}`.
  Return a job ID right away.
- **`status HOST JOB`** and **`fetch HOST JOB [--fetch PATH ...]`:** report progress and exit
  code, then copy outputs back and merge the ledger, like a foreground run.
- Detached jobs must survive client disconnects, and the lane sync must never delete their outputs.
  Keep the existing foreground behaviour unchanged.
- Test on cake and tosh: kill the local SSH mid-run, then reconnect, check status and fetch.
- Update [tools/README.md](../tools/README.md) and the worker brief's Hosts bullet.

Done when tested on both hosts and documented.

## Evidence

2026-12-07. Code: `tools/ilk-remote`; docs: [Long runs](../tools/README.md#long-runs---detach) and the Hosts bullet in
[the worker brief](../nuclear/WORKER-BRIEF.md). Added `--detach`, `status`, `fetch`, plus `ps` and `kill` for orphans.

Tested on tosh (Linux, bash 5) and cake (macOS, bash 3.2), lane `detachtest` only, from a scratch clone:

- **Dropped connection.** An `ssh` shim held the launching session open; the local launcher and its `ssh` were then
  SIGKILLed. On both hosts the job kept running, `status` listed its PIDs, and it finished with its intended rc=3.
  `fetch` returned rc=3 and brought back all 25 output lines.
- **Guards.** Sync and `clean` into the lane gave 73 while the job ran; sync also gave 73 once it had ended but was
  unfetched. `fetch` on a running job gave 76. After `fetch`, a sync kept the job's untracked output and still removed
  a planted stale file.
- **Kill / died / orphans.** `kill` ended the whole process group; a SIGKILLed job reported `died` and `fetch` gave 70
  and listed its partial output. A SIGKILLed *foreground* launcher left an orphan that `ps HOST detachtest` found.
- **Ledger.** A job added a history entry to the lane's ledger; `fetch` ran `ilk merge` and the entry arrived in the
  scratch clone's ledger (tosh only; the function is shared with foreground runs).
- **Foreground.** Output and exit code pass through as before (rc=5 test; `--rm` run with the installed script).
- `clean --all` was tested only against a fake `HOME`, because a real one would delete other workers' lanes.
  Not tested: a host reboot, a real network outage (only a killed client), the detached "also running" line.

Differences from the task text: `systemd-run --user` is not used (tosh has `Linger=no`, so its units would end with
the last login). To protect outputs, a lane holds one unfetched job at a time, and files a job wrote are never
removed as stale. A later sync can still overwrite a changed file that also exists in the worktree.

The script was edited as a copy in the git dir and installed with one `mv` (2026-12-07 16:05:25); the original file
had not been written since 11:08:20.
