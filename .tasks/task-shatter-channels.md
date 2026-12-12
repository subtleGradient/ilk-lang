---
id: task-shatter-channels
level: low
status: in-progress
blocked_by: ["task-opening-traction", "task-opening-kinematic"]
---

# Close the AMT state and force equations

From pinned TeX and Lean, map independent fields to q, transverse slip, Clebsch wedge, force, energy and momentum flux including moving faces. Specify rest frame, projection, units, gauge and domain. [Channel audit](../proto/amtflow/OPENING-KINEMATIC.md) and [traction conflict](../proto/amtflow/OPENING-TRACTION.md) identify missing links. Do not infer slip from lab velocity, the wedge from ordinary curl, or replace unknown channels by zero.

Done with a source/assumption ledger, executable forward and reconstruction checks including boosts and the singular limit, and either a closed coupling or a named obstruction plus the smallest separately versioned proposal to test. A tensor reader alone is insufficient.

## Evidence

2026-12-12 · **Audit complete; coupling obstructed.** [Derivations, six pinned
sources and replay command](../proto/amtflow/AMT-CHANNELS.md) at upstream
`02617fb634d5f106eee3da2daedf8ab296c72378`. [Forward and balance code](../proto/amtflow/shatter/amt_channels.py)
and [eight exact checks](../proto/amtflow/shatter/amt_channels_check.py)
passed on tosh, one thread, lane `amt-channels`. Passing includes reproducing
the following counterexamples:

* **C1:** PP's first-order transverse signs disagree with its matrix and
  exterior derivative. The second-order wave speed misses the conflict.
* **C2:** Even with those signs corrected, fixed-frame flat conservation
  freezes q for solenoidal slip. A smooth packet has nonzero energy and
  normal momentum residuals. **PROPOSED AC-W1** restores the tested wave
  balances but fails the causal energy-current test.
* **C3:** Neither boundary extension matches a free-face trace as q falls
  to zero. No transition, contact or material feedback is established.

**Dependency hold:** this node stays `in-progress` because it is the sole
blocker of [baseline](task-shatter-baseline.md). Keep baseline and
[physical probes](task-shatter-probes.md) blocked until a separate repair
node takes over or a versioned material coupling passes the
[channel requirements](../proto/amtflow/AMT-CHANNELS.md#reproduction-and-gate).
Require a [fresh freeze](task-shatter-freeze.md) before discovery.
