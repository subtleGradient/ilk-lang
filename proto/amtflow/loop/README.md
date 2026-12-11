# amtflow loop: the unattended control loop

This folder holds the driver of [PLAN.md](../PLAN.md) §4 on tosh and cake. It works through the queue of PLAN §3
in the order of [report/plan.py](../report/plan.py), runs each item with the single-run CLI
[run.py](../run.py), and after each cycle refreshes the report (build, gaps, verdicts). It calls no model. Nothing
runs on gold except the commands below, which only ssh.

## Check in, start, stop

```sh
proto/amtflow/loop/status.sh          # under 40 lines: runs done/failed/queued, hosts, rate, ETA, disk, verdicts, alerts
proto/amtflow/loop/launch.sh          # (re)start both drivers; idempotent. THE restart command (reboot, crash, deploy)
proto/amtflow/loop/launch.sh --plan   # rewrite the queue from PLAN first (claims, results and refinements kept)
ssh tom@tosh 'cd ~/amtflow-loop/current && python3 proto/amtflow/loop/loop.py stop'        # finish the current run, exit
ssh tom@tosh 'cd ~/amtflow-loop/current && python3 proto/amtflow/loop/loop.py stop --now'  # SIGTERM runs: they checkpoint
proto/amtflow/loop/deploy.sh [COMMIT] # put a commit's code on both hosts (~/amtflow-loop/current); stop, then launch
```

Each host runs `loopd.sh HOST`, started with `setsid` and detached, with a pid file at
`DATA/loop/loopd-HOST.pid`. It restarts the driver if the driver dies (at most 20 times an hour) and exits when the
driver finishes normally (STOP, deadline, empty queue). It survives the agent sessions ending and ssh dropping. It
does not survive a reboot, because tosh has `Linger=no` and no system setting was changed. After a reboot, run
`launch.sh`. Resumable runs continue from their checkpoints, and finished runs are not repeated. On cake the
wrapper holds `caffeinate -ims` while it lives; that is a process, not a setting. The deadline (10 h from the first
start, in `DATA/loop/deadline-HOST.json`) survives restarts.

## How it decides

- **Queue:** [report/plan.py](../report/plan.py) writes it; `loop.py plan` puts it in `DATA/loop/queue.json` on
  tosh. Until every Q0 gate is done, nothing else is claimed. The order (the orchestrator's, 2026-12-10, set from
  measured costs) is:
  1. the Q0 gates;
  2. full control sets for n, p and p_med at M0 Re 2000 R1 and M0 Re 500 R1. Each set is seeds 0–2 at N
     144/192/256 with chaos twins and mirrors, the step, box and precision ladder, and seeds 3–7 at 192;
  3. N 384 for both strata, on tosh only (n and p of Re 2000 at the hero tier: they are also the videos);
  4. seeds 3–7 at 256;
  5. the one-factor swaps;
  6. H1b's lobe set;
  7. M2b (144 and 192 only) and R2 (A1 and A2);
  8. everything else.

  M3 stays out until the solver worker confirms its energy balance. `X_tw` and `X_oval` (and their bundle
  references) are on hold until the bundle core's strand count is settled; `hold` is set on the item.

  **Where this departs from PLAN §3**, and why (order is not a PREREG matter):
  - Re 500 moves up from Q10 to the first block. It is a declared M0 value, it is cheaper to resolve, and so it is
    the likeliest stratum to converge tonight.
  - M2b is limited to 144 and 192, because its explicit viscosity makes it slow.
  - The hero runs move from cake to tosh at 384. 384 needs 11.4 GB and is 3.6 times slower on cake.
  - N 512 is dropped: it fits neither host (SOLVER.md).
  - The box control runs at N 256, because the 4-cell rule needs N ≥ 198 in the 6 fm box.
- **Hosts work the same order in two lanes:** tosh takes N 256 and 384 first, cake takes N 96–192 first (and at
  most 256). Each then falls back to the rest, in priority order.
- **One solver version per comparison:** `deploy.sh` writes `ACCEPT_COMMITS`, every commit since the solver's
  files last changed.
  - A result counts only if its commit is in that list. Otherwise the run is done again with the deployed solver,
    and the earlier copy is moved to `DATA/superseded/`.
  - A run is never resumed from a checkpoint made by another solver.
  - The report's `build.py` drops runs from other commits, and every `smoke_only` run.
  - Each run gets `loop.json` in its stream folder: host, commit, campaign hash.
  - New solver code is picked up only between runs. To switch, run `deploy.sh`, then `loop.py stop`, then
    `launch.sh`.
- **Claims:** a run is claimed by creating `claims/RUN.json` with `O_EXCL` on tosh. That is atomic, so two hosts
  never run the same item. cake claims through `ssh tom@tosh loop.py rpc claim`.
- **Fitting a host:** a host takes only items that fit its GPU memory (`gpu_mem_gb`), its disk headroom and the
  runner's capabilities (`run.py caps`).
- **Same host for controls:** a control (chaos twin, mirror, p_med, swap) runs on the machine of its partner, since
  two GPUs round differently by about as much as the chaos perturbation. Hero runs and the float64 control go only
  to cake.
- **GPU lock:** the driver takes the host's GPU lock, the same flock as the solver worker's `bench/gpulock.py`,
  before it claims. A claim never sits waiting behind another GPU user. The runner inherits the lock for the whole
  run.
- **Hand-started work:** a `run.py ID` process, or a `bench/block LIST` process writing to the same data folder,
  owns its ids. The loop holds them as `external:HOST` claims and leaves them alone. When the block lets go of an
  id, the loop adopts the finished run only if all of these hold:
  - it is not `smoke_only`;
  - its core lines are at PREREG's 0.05 τ₀ cadence;
  - it was made by an accepted commit.

  Anything else is run again, and the old copy is kept aside.
- **Outcomes:**

  | exit | meaning | what the loop does |
  |---|---|---|
  | 0 | done | records the run done |
  | 3 | aborted | keeps the receipt; never retries; adds it to `excluded.json` automatically |
  | 4 | blow-up | retries once at half the step, then aborts |
  | 5 | not supported here | releases the run to other hosts |
  | 75 | interrupted (SIGTERM) | resumes on the next start |
  | anything else | crash | retries once from the checkpoint, then marks it failed |

  If the driver is killed while its runner lives, the restarted driver re-attaches to the runner instead of
  starting another.
- **Never acts on outcomes:**
  - The only additions to the queue are PLAN §4's refinement rules: seeds up to 8 or 16 when an effect sits between
    1.5 and 6 floors; the next grid when a ladder metric is not converged; seeds when a lifetime is near a class
    boundary.
  - The rules read floors, convergence flags and class boundaries, never the direction of an effect.
  - Every item is checked against `campaign.json` `grids`, and the campaign hash goes into every spec.
  - PLAN §4 also asks for the next horizon (no event by T1) and for a refine-tier re-run (cause unclassified).
    run.py has no run-id variant for those yet, so they are listed in `DATA/loop/deferred.json`, not queued.
- **Invalid strata:** a stratum gets `invalid/STRATUM.json` when its mirror check fails, or when its negative
  control (p_med vs n) fails and its scaled-box `p_med` run (A-005) is in and does not match n. No new runs are claimed for it, and its runs so far are kept.
- **Each cycle** (tosh, every 15 min and when idle):
  1. summarize tosh's runs (cake pushes its summaries, and its finished streams, sha256-verified, after each run);
  2. assemble `DATA/report/` from the summaries over the SYNTHETIC fallback;
  3. run the gap tracker;
  4. apply refinement and invalid strata;
  5. write one line to `DATA/loop/status.log` and `status.json`, with `ALERT` set for a stale heartbeat, three
     aborts in a row, a failed gate, an invalid stratum, or disk above 90 % of cap.
- **Disk:** caps are PLAN §7's: tosh 400 GB, cake 40 GB under `~/amtflow-data`. A host stops claiming when it
  passes 95 % of its cap or would cross its reserve.

The live report is on tosh in `~/amtflow-data/report/`. To commit it, bring it to gold with
`rsync -a tom@tosh:amtflow-data/report/ proto/amtflow/report/`; it is under 20 MB.

## Runner contract (what run.py implements)

```
RUNNER caps                       -> JSON list: level:M1 ... reading:R2 amp:A2
RUNNER run --spec SPEC.json --root STREAMS --ckpt CKPT_DIR --status STATUS.json --receipts DIR [--resume]
exit 0 done · 2 spec refused · 3 aborted (receipt) · 4 blow-up · 5 unsupported here · 75 SIGTERM, checkpointed
STATUS.json: {run, state, t_tau0, horizon_tau0, step, heartbeat, receipt, message, exit}
```

The spec is the queue item plus `campaign_sha256`, `prereg_sha256`, `attempt` and `step_halved`. Its keys are
`run`, `ic`, `build_id`, `stratum`, `N`, `seed`, `variant`, `control`, `pair_with`, `stage`, `tier`,
`horizon_tau0`, `cfl`, `box_fm`, `precision`, `device` and `amendments`. [runner_stub.py](runner_stub.py)
implements the same contract without physics, and every record it writes is SYNTHETIC.

## Tests

| command | what | where |
|---|---|---|
| `proto/amtflow/loop/test_hosts.sh` | stub runner: drivers tosh and tosh2 on tosh and cake race for one queue; a crash resumes; an abort keeps its receipt; a blow-up retries at half step; a driver killed with -9 is restarted and re-attaches; a cake-only run; streams shipped; then a simulated full disk | tosh, cake (~2 min) |
| `campaign.dry.json` with `dry_queue.py` | the real run.py on both hosts, float64 on CPU at N 96 for 0.5 τ0, a full cycle into `~/amtflow-data-dry/report` | tosh, cake |

Test data goes to `~/amtflow-data-test*` and `~/amtflow-data-dry`, never to `~/amtflow-data`.
