---
id: task-amtflow-campaign
level: medium
status: pending
blocked_by: ["task-amtflow-plan", "task-amtflow-fallback-report", "task-amtflow-loop", "task-amtflow-overnight", "task-amtflow-handoff", "task-amtflow-mirror", "task-amtflow-no-fudge"]
---

# Campaign: the plan, the report shape, the loop and the night's run

Done when the preregistered experiments have run, the report shape is filled with real data where it exists (SYNTHETIC where it does not, labelled), and the handoff lets the next session make any visualization without re-running anything.

## Status (2026-12-11 06:40 EST)

Blockers done: plan, fallback-report, loop, overnight, handoff. Not done: the preregistered set has not all run (226 queued; N 384 and the 6 fm box control in progress). Every verdict cell is undecided, grade D, with its reason ([verdicts](../proto/amtflow/report/night-2026-12-11/verdicts.md)). The loop continues.

## Ruling: the t = 0 mirror miss in tracker quantities (2026-12-11, orchestrator)

In M0r2000.R1.A1 at N 192, the mirror check misses its 1e-3 limit at t = 0 for `Gc` and `dmin` only. Both are measured along the tracked core line; every field quantity checked (Z, w999, s999) agrees with its mirror.

- The frozen PREREG §7.4 says every scalar must agree, so **the stratum's verdict cells stay `instrument_check_failed`.** It is not amended away after the results were seen.
- The queue keeps spending on the stratum, because the fields are sound.
- Suspected cause, not shown: the core-line tracker places its line differently in a knot and its mirror image. Next step: find the cause, fix the tracker, re-track the stored runs where the stored fields allow it, and judge new seeds under a new dated preregistration. The existing seeds stay exploratory.
