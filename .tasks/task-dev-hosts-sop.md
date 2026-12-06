---
id: task-dev-hosts-sop
level: low
status: done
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
  root [`AGENTS.md`](../AGENTS.md) or a file it links. It should say which host is used
  for what, how to sync and clean up, which wrapper to use for heavy local
  jobs, how the user is warned, and the limits on concurrent model
  processes and GPU saturation on `gold`.

Done when the SOP is written and linked from [`AGENTS.md`](../AGENTS.md), the wrapper and
the warning mechanism exist and have been demonstrated on `gold` (a heavy
job raises a visible notice and the desktop stays usable), and the
remote-first flow has been shown end to end on `tosh` and `cake`: sync,
check, bring the ledger back, and clean up.

## Evidence (2026-12-06, lane `lane/dev-sop`)

- **SOP:** [tools/README.md](../tools/README.md), linked from [Where to run heavy work](../AGENTS.md#where-to-run-heavy-work).
- **`tools/ilk-remote`** turns the earlier lanes' rsync-to-scratch pattern into one command. Each run syncs the
  worktree to `~/ilk-lanes/<branch>` on the host, runs the command with `ilk` on PATH, fetches
  `proto/ledger.json`, and runs `ilk merge` on it. It also has `--rm`, `ls` and `clean`. An unreachable host exits
  75 (tried with `nosuchhost`).
  - tosh, `ilk check proto/mayaz.ilk --col colscale`: PASS c99 and vulkan @linux-x86_64; merged 34 records; 10 s.
    The first run also created the shared venv `~/ilk-lanes/.venv-ref`. `clean tosh` removed the lane dir.
  - cake, the same check with `--rm`: Nix built the lane's flake, then aarch64, c99 and metal @darwin-arm64 all
    PASSed; merged 39 records; the lane dir was removed; 45 s.
  - The merged ledgers were demo output and were not committed, to avoid ledger conflicts with the running lanes.
- **`tools/gold-slot`** keeps the interim `/tmp/claude-1000/gold-slot.sh` CLI and lock files. It adds:
  - a GPU slot (`GOLD_SLOT_GPU=1`) and an ETA in the notice (`GOLD_SLOT_ETA`);
  - a notice that stays up for the whole job, then is replaced by a "finished" notice, or a "stopped" one on a
    signal;
  - `ionice -c2 -n7`, and a transient `systemd-run --user --scope -p CPUWeight=20`. Only the user's cpu
    controller is delegated, so there is no IOWeight.
- **Demonstrated on gold** with separate lock files in the scratch dir, since other lanes held both real slots:
  - The job ran in a `run-*.scope` with `cpu.weight` 20, nice 10, and best-effort I/O priority 7.
  - quickshell, the Omarchy notifier, accepted the notice (`notify-send -p` returned id 7), and `-r` replaced it.
  - The exit code came through: rc 3.
  - During a 2-thread `yes` load, with the machine already at load 10, five 200 ms sleeps took 1041 ms in total.
- **Not verified:**
  - No screenshot of the notice: `grim` hung from the agent shell. The user can see it, but no image was captured.
  - The GPU-heavy path ran only the 6 to 15 s toy job. No GPU saturation test was run on gold, by design.
- **Status-bar widget:** proposed in `needs-attention-2026-12-06.md`, not installed.
