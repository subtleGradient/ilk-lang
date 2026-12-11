---
id: task-shatter-record
level: low
status: pending
blocked_by: ["task-shatter-collider-plan"]
---

# Recording profile and the replayable check

The record set, tiers and cadences of [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §3 as one module every runner uses (1D, planar, axisymmetric, 3D), on amtstream as it is. The check before `end`: determinism recorded, checkpoint round trip (`exact`, `close` or `no`), `amtstream verify`, a decoded first and last frame. Promotion from survey to keeper by re-running from the first checkpoint. Storage accounting against the caps, with the thinning order.

Done when a 1D run and a planar run each carry a `replay_check` event, a deliberately broken run is marked `no`, and the measured sizes are set against the budget table.
