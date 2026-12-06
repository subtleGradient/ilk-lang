---
id: task-dev-hosts-sop
level: low
status: pending
blocked_by: []
---

# Build on remote hosts; warn before saturating the local machine

On 2026-12-06 the agents' GPU work ran `gold`'s GPU (the M1 Air the user is
sitting at) at about 100%. The desktop turned laggy enough that a user who
didn't know why might reboot mid-check. `gold` is also the machine that the
lanes' CPU checks, model loads, and builds share; it has 16 GB of unified
memory.

Find the least unfit ways to:

- **Do development, builds, and heavy checks on `cake` (M4, macOS, Nix)
  and `tosh` (i7-7700K + GTX 1080, 32 GB) over SSH by default,** and come
  to `gold` only for the final, gold-specific work once the basics pass
  elsewhere: the agx and aarch64_amx/Linux evidence, `build` for gold's
  folders, and demos meant for this desk. Cover syncing a worktree to a
  host (rsync, git bundle, or push to a bare repo on the host),
  per-lane scratch directories and their cleanup, bringing ledgers back
  with `ilk merge`, and what to do when a host is offline or busy.
  Remember that evidence counts only on the platform that produced it.
- **Warn the user before and while `gold` is saturated.** Compare options
  such as:
  - a desktop notification (`notify-send` / the Omarchy notifier) when a
    GPU- or CPU-heavy job starts and ends, naming the job and its expected
    duration;
  - a status-bar indicator (an Omarchy shell widget, see the
    `omarchy-make-plugin` skill) that shows agent load;
  - a wrapper like `/tmp/claude-1000/gold-slot.sh` that does this
    automatically and also caps concurrency;
  - `nice`/`ionice`, cgroup or `systemd-run --user` limits, and GPU
    throttles such as smaller dispatches or yielding between command
    buffers, so the desktop stays responsive;
  - quiet hours, or asking first before running heavy jobs while the user
    is active.

  Prefer whatever is least intrusive and least likely to be ignored, and
  don't change system configuration without asking.
- **Define a default SOP** and put it where every agent reads it, in the
  root `AGENTS.md` or a file it links. It should say which host is used
  for what, how to sync and clean up, which wrapper to use for heavy local
  jobs, how the user is warned, and the limits on concurrent model
  processes and GPU saturation on `gold`.

Done when the SOP is written and linked from `AGENTS.md`, the wrapper and
the warning mechanism exist and have been demonstrated on `gold` (a heavy
job raises a visible notice and the desktop stays usable), and the
remote-first flow has been shown end to end on `tosh` and `cake`: sync,
check, bring the ledger back, and clean up.
