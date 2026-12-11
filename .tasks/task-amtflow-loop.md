---
id: task-amtflow-loop
level: low
status: done
blocked_by: ["task-amtflow-amt-terms", "task-amtflow-fallback-report"]
---

# The control loop on tosh and cake

An unattended driver (systemd on tosh, launchd or nohup on cake) that runs the experiment queue, refines resolution and parameters within PREREG's rules, replaces synthetic products with real ones, updates the gap tracker, and aborts a path the moment it deviates from his calculated results (the tripwire idea), logging the receipt. It must run all night without an AI agent in the loop.

Done when a short dry run completes a full cycle on both hosts.

## Evidence (2026-12-10, sonnet-5.5 subagent)

- [proto/amtflow/loop/](../proto/amtflow/loop/README.md) holds `loop.py` (driver, state, claims, cycle, status), `loopd.sh` (`setsid` wrapper with a pid file that restarts the driver; `caffeinate` on cake), `deploy.sh`, `launch.sh` (the one restart command), `status.sh`, `campaign*.json` and `runner_stub.py`. The queue is [report/plan.py](../proto/amtflow/report/plan.py): 488 items in the orchestrator's order, all parsed by `run.py --check-ids`.
- Stub tests (`test_hosts.sh`, tosh and cake): ALL PASS. Three drivers race for one queue (tosh, tosh2, cake): 19/19 runs, none run twice. Also passed:
  - a crash resumes from its checkpoint;
  - an abort keeps its receipt, is published as excluded and is not retried;
  - a blow-up is retried once at half the step;
  - a driver killed with -9 is restarted by `loopd.sh` and re-attaches to its live runner;
  - a cake-only run is honoured;
  - cake's streams are shipped to tosh with sha256 verification, and its summaries reach tosh;
  - a simulated full disk stops claims and raises an ALERT.

  GPU-lock gating was tested on gold with the stub: nothing is claimed while the lock is held.
- Real dry cycle with run.py from the deployed code (`a65189b`, solver `63b5ab5`), on tosh and cake: 6/6 runs done, CPU float64 and GPU N 96, each run once, every result stamped with its commit, cake's streams shipped and verified, and the cycle rebuilt the report. A first dry run found a bug (results recorded over ssh carried no commit and were claimed again); it is fixed in `4a16eed`.
- Live since 20:37 EST on both hosts. The wrappers are session leaders with parent pid 1 (tosh `loopd` 1057846, cake `loopd` 9423 after the A-005 redeploy at 20:45). The four Q0 gates passed. Earlier Q1 runs at a 0.25 τ0 core cadence are smoke: they are not adopted, are re-run, and their old copies are moved to `~/amtflow-data/superseded/`.
