---
id: task-ilk-near-instant-law-checks
level: low
status: pending
blocked_by: []
---

# Find a near-instant way to check Mayaz laws

Use the `coronagraph` skill to brainstorm ways to get useful feedback on
[`spec.ilk`](../proto/mayaz.ilk/spec.ilk) almost immediately. Start by
reproducing the reported ~16-minute `ilk check` and timing build/setup,
random cases, the exhaustive `expneg` and `gelu` sweeps, and the golden,
poisoned-arena, and ordered-pair checks. Measure fresh runs, unchanged reruns,
and checks after a one-column edit separately.

Mask the obvious approaches before brainstorming, then compare the resulting
candidates with basic profiling fixes. Consider precise evidence reuse,
parallel or vectorized checks, and replacing a sweep with a proof or a
certified error bound if it covers the same domain and tolerance. Look into
the local [Bend checkout](../repos/bend/) and run `bend guide`. Investigate
what Bend and BendTT can establish about the floating-point laws, what would
tie that result to the actual native CPU/GPU implementation, and which
runtime properties still require executing the binary.

Done when a short report gives the measured breakdown, Coronagraph ideas,
and a timed prototype of the most promising approach. Aim for sub-second
feedback on common edits and report the fresh full-check time separately.
For each candidate, state which evidence is recomputed, reused, proved, or
still pending. Demonstrate that a deliberate violation of the covered law
is caught and that changing relevant inputs invalidates reused evidence.
Keep partial feedback distinct from the evidence required for `ilk build`.
