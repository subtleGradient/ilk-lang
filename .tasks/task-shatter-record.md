---
id: task-shatter-record
level: low
status: done
blocked_by: ["task-shatter-collider-plan"]
---

# Recipes and the determinism check

Use [compact MEET](../proto/amtflow/MEET-RESULTS.md) as the reference. Record a hashed recipe, seed block, source/build identity, units, time, independent tensor components and only irreducible material, topology or restart state. Justify each field by what cannot be reconstructed; static data once per mesh epoch. Unknown channels stay absent. Compute tensor matrices, stress, events, geometry, scores and movies on demand. This supersedes redundant T0/T1 payloads in [the earlier plan](../proto/amtflow/COLLIDER-PLAN.md).

Done with a schema and replay test on both hosts, measured bytes, an intentionally broken replay detected, and event and conservation comparisons under frozen exact/close tolerances. Include a split and recontact checkpoint test before promotion.

## Evidence — 2026-12-12

[RECORD3 schema, measurements and replay](../proto/amtflow/RECORD3.md):
exact within each one-thread CPU build (cake and tosh), including all
17 compact MEET frames and a 30-step post-split restart. Recipe plus
epoch: 3,863,219 bytes on cake, 3,863,369 on tosh. Face checkpoints
reopened after prescribed recontact; erasing the seams failed both
comparators and the continuation. MEET state hashes differ across builds.
Pre-release replay starts from the recipe. No dynamic contact-law claim.
