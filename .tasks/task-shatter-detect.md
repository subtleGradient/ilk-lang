---
id: task-shatter-detect
level: low
status: in-progress
blocked_by: ["task-shatter-collider-plan", "task-shatter-zoo"]
---

# The structure detector

Find and measure what the medium made: voids, shattered regions, vortex lines and tubes, with the per-structure measurements and the birth, death, merger, split and collision events of [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §3. Its known-answer tests are `planted` runs (a hollow vortex, a ring, a trefoil, a figure-eight knot, a linked pair): each must be classified as what it is, and an empty or random field as nothing.

Require a 3D empty-volume witness and enclosure independent of section, threshold and periodic winding. Track the same component through time; reject replacements and label ambiguous splits, mergers and censoring. Separate background rotation, generated circulation, mechanical spin and charge current. Compute diagnostics on demand.

Done when known answers, random fields, adversarial replacements and two independent trackers give quantified false positives, misses and uncertainty under spatial, cadence and detector refinement. Never infer charge from helicity.
