# Needs attention — 2026-12-11

Blocker ID: `task-needs-attention-2026-12-11`

- [ ] `task-lawdd-aapcs64-checklist`, `task-lawdd-ratify-redteam-xfamily`: an agent from a model family other than Claude is needed.
  OpenAI returned "usage limit reached" on 2026-12-09, 12-10 and 12-11, and opencode's free models refuse the
  isolated runs. Any one of these unblocks both: the OpenAI limit resets or is raised, or another provider (Gemini,
  Grok, ...) is connected to OpenCode. Say "retry the outside reviews" when one is ready. The checklist review has its
  brief in the task file.

  Also waiting for the same reviewer, not blocking anything today: `ilk/lean/IlkLean/A64/Float.lean` (35 lines, each beside the Arm
  pseudocode it stands for; every float proof will rest on it) and `Abi.lean` (`task-lawdd-abi-shapes-review`).

- [ ] `task-ilk-gold-recheck` (a time, not a decision): say when gold can be busy for a while. Every gold record is out of date, its published binaries
  still hold the old `softmax`, and the `agx` version of the new `softmax` has never run. It would use the CPU and GPU through `tools/gold-slot`.
- [ ] Optional, the listing viewer for files opened outside a checkout: push the repo and a tag `mc-v1` on a commit at or after `a94057a`.

- [ ] `task-tick-baseline` / `task-tick-renegade`: kernel tuning that needs root. Nothing is blocked; every number so far was measured without it and says so.
  Each result will be re-run once these are in (say "retick tuned"). Exact commands, with how to undo them:

  On **renegade** (`ssh renegade.local`; defaults seen 2026-12-11: governor `ondemand`, `tcp_mem` 46848 62466 93696 pages = 366 MB for ALL tcp
  sockets, `somaxconn` 4096, hard `nofile` 524288, which is enough, so file limits need nothing):
  ```sh
  for c in /sys/devices/system/cpu/cpu[0-3]/cpufreq/scaling_governor; do echo performance | sudo tee $c; done   # undo: echo ondemand
  sudo sysctl -w net.ipv4.tcp_mem='300000 400000 500000'      # ~2 GB of the 4 GB; undo: sysctl -w net.ipv4.tcp_mem='46848 62466 93696'
  sudo sysctl -w net.core.somaxconn=65535 net.ipv4.tcp_max_syn_backlog=65535   # undo: 4096 and 2048 (check the old values first: sysctl net.ipv4.tcp_max_syn_backlog)
  ```
  **Update (task-tick-renegade, 2026-12-11 evening):** all of the renegade side, plus what the speed work found (the NIC's
  1000-packet queue overflows when several loops send; all receive work lands on cpu0), is one script with `undo`:
  copy `proto/tick.ilk/baseline/tune-renegade.sh` to renegade and run `sudo ./tune-renegade.sh apply` (it prints the
  state; `sudo ./tune-renegade.sh undo` restores the defaults). Then say "retick tuned": the rerun is
  `proto/tick.ilk/baseline/retick-tuned.sh` from tosh.

  On **tosh** (extra source addresses on the link, so one generator can open more than ~17 000 connects per destination port;
  without them the generator instead uses several server ports, which is what ran). Only needed past ~130 000 clients on 8 ports:
  ```sh
  for i in $(seq 101 108); do sudo ip addr add 10.42.0.$i/24 dev enp0s31f6; done     # undo: sudo ip addr del 10.42.0.$i/24 dev enp0s31f6
  ```
  then `SRC_ARGS="-S 10.42.0.101,8" proto/tick.ilk/baseline/ramp-remote.sh ...`.
  Also done on tosh without root: `~/.ssh/known_hosts` gained renegade's host key (`10.42.0.184`) so tosh can ssh there.

- [ ] `task-flight-a64`: **cake is offline** (tailnet: last seen about 22:00 on 2026-12-11; ssh times out). The flight cells' `ilk check`, their bounded
  runs and the cake column of the speed table wait for it; everything else ran (conform under qemu on tosh and natively on renegade, speed on
  renegade). Say "cake is up" and the lane runs `tools/ilk-remote cake -- ilk check proto/flight.ilk`, then writes the bounded harnesses and runs them.
- [ ] `task-flight-remote-demo` (queued, not started): which "tailcat" did you mean? Read as **Tailscale** (the tailnet the hosts share) unless you
  say otherwise. The task file has the plan; it waits on promises/async iterables in the encoder and on the WebAssembly build.
