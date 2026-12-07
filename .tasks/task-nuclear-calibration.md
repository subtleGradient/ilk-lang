---
id: task-nuclear-calibration
level: medium
status: pending
blocked_by: ["task-nuclear-define-solved", "task-nuclear-solution-standard", "task-nuclear-ilk-gas", "task-nuclear-pilot-atom", "task-nuclear-pilot-nucleus", "task-nuclear-pilot-transfer", "task-nuclear-calibration-dbd-gas", "task-nuclear-calibration-format-record"]
---

# Calibrate the method on individual known problems

Run the atomic pilot and review its receipt before starting the nuclear pilot.
Use the second case to test which parts of the contract and metering are reusable.

Done when both receipts can be reproduced from pinned inputs with an
independent reference, uncertainty or tolerance, comparable gas and time, and
a portable implementation checked on available hardware. Record what the pilots
changed about the format before scaling up.

## Status (2026-12-07 closeout check: left pending)

**Held, re-verified.** Both pilots reproduce from pinned inputs. Each has an independent reference and a tolerance.
Portable implementations ran on cake in a fresh lane (`tools/ilk-remote --lane closeout --no-merge cake`, script
re-running the frozen workers; lane cleaned afterwards):

- **Atomic H-A6-replay-v1.** `worker.py cake closeout 567bc39… <src 3f94fa83…> <runner c763d76e…>` produced plain
  and meter binary hashes identical to the v1a cake record. All 9 method×trial outputs were bit-identical:
  C `0x1.185b2a07e1956p+51`, F `0x1.185b29fc6408ep+51`, U `0x1.18824081c9fd8p+51`. Reference: Parthey 2011 A6,
  1 GHz use target. Gas is 12 per evaluation, with tosh timing in the receipt. Cake scalar timing still has the
  known zero-tick limit.
- **Nuclear D-Bd-cal-v1 T.** `replay.sh T 5d5bd68e… runs/v2/5d5bd68e…` (lane copy) gave complete=true,
  identity_ok=true and no gaps. E = −2.2245699993653494 MeV (`-0x1.1cbeb5b177ecep+1`), with the same matrix sha
  be59b281…. The independent interval check gave sign bound. Forward evaluation took about 50 ms. That
  reproduces the recorded receipt (45.04 ms median cake).
  - Locally, `python3 -B nuclear/cases/D-Bd-cal-v1/grade.py nuclear/cases/D-Bd-cal-v1/runs/v2 T` reproduced
    `grade-T.json` exactly: pass, residual +3.60 eV against CODATA 2022 2224.56640(38) keV with a 1 keV grade.
  - C (AV18, needs the Fortran fetch) was not re-run. Its recorded status is unresolved.

**Missing:**

1. **Comparable gas for the nuclear receipt.** The receipt states "Gas total and cap compliance unknown", and
   neither method has full primitive counts. → `task-nuclear-calibration-dbd-gas`.
2. **A record of what the pilots changed about the format.** The lessons sit only in individual receipts and task
   Evidence. The v1 template is unchanged since `972f312`. → `task-nuclear-calibration-format-record`.
