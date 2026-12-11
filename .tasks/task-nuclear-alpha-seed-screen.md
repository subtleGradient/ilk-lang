---
id: task-nuclear-alpha-seed-screen
level: low
status: pending
blocked_by: []
---

# Screen α-centre starts by M05 energy before searching (only if that search resumes)

The α-shape lane is paused at the user's request; this does not reopen it. The [EMS seed test](../nuclear/anytime/emsseed.md)
used a no-model control that did well: score 128 ordinary v2 seeds at Euler order 10, keep the 16 lowest distinct ones,
and run the unchanged v3 start from each. On cake the scoring took 11 to 16 s.

| α | v3 starts as they are | screened starts |
|---:|---:|---:|
| 7 | 5/8 | 11/16 |
| 8 | 3/8 | 16/16 |
| 9 | 3/8 | 9/16 |

These are hits on the confirmed basin, from exposed cores, in separate runs. `lane/nuclear` has an unfinished driver
for a larger GPU screen (`nuclear/anytime/seedscreen.py` at `210e9d5`).

The v3 and v4 rules fix their starts, so this needs a new rule version, frozen before any forecast target. It must say
how confirmation across seed families works when the screen may keep mostly one family.

Done when the new rule is frozen and passes v4's validation on the exposed counts, with its hit rate and cost per hit
beside plain v4's.
