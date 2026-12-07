---
id: task-nuclear-calibration
level: medium
status: done
blocked_by: ["task-nuclear-define-solved", "task-nuclear-solution-standard", "task-nuclear-ilk-gas", "task-nuclear-pilot-atom", "task-nuclear-pilot-nucleus", "task-nuclear-pilot-transfer", "task-nuclear-calibration-dbd-gas", "task-nuclear-calibration-format-record"]
---

# Calibrate the method on individual known problems

Run the atomic pilot and review its receipt before starting the nuclear pilot.
Use the second case to test which parts of the contract and metering are reusable.

Done when both receipts can be reproduced from pinned inputs with an
independent reference, uncertainty or tolerance, comparable gas and time, and
a portable implementation checked on available hardware. Record what the pilots
changed about the format before scaling up.

## Evidence (2026-12-07, closed)

Every blocker is done. The criteria are judged against the reproduction re-verified in the close-out check at
`311cb26` (kept below) and against these commits:

- **Reproduction from pinned inputs, independent reference, tolerance, portable code on available hardware.**
  These held at `311cb26`, re-verified then on cake:
  - Atomic H-A6 gave bit-identical outputs and binary hashes. Its reference is Parthey 2011 A6 with a 1 GHz use
    target.
  - Deuteron T reproduced E = −2.2245699993653494 MeV, matrix sha `be59b281…`, and `grade-T.json`. Its reference
    is CODATA 2022 with a 1 keV grade.
- **Comparable gas and time.** Done in `460a15a`. The [T gas note](../nuclear/cases/D-Bd-cal-v1/runs/v2/gas-T.md)
  prices T on the same W0/v1-UNRATIFIED schedule as the atomic receipts. Atomic C, F and U are exactly 12,
  14,905,262 and 4 against a 5e7 cap. T records 1,330,747 and is bounded at ≤ 63,784,748 per evaluation, within
  its 1e8 cap. Both pilots have recorded cold and warm times. **Caveat:** T's figure is a source-derived ceiling,
  not a meter (`cap_certified` stays null). C (AV18) is not comparable: its counts are partial and its
  eigenvalue is uncertified. It remains unresolved by registration.
- **Format record before scale-up.** Done in `9230dfa`. [Pilot changes](../nuclear/solutions/v1/pilot-changes.md)
  lists 11 lessons: 3 adopted as one-phrase template edits, 3 already covered and 5 proposed. All are UNRATIFIED.
- **Related.** `345d541` tracks the cards model manifest
  (`task-nuclear-cards-models-manifest`); it is not a calibration criterion.

## Close-out check at 311cb26 (pending at the time; kept for history)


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
