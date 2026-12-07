---
id: task-nuclear-ilk-shared-pool
level: low
status: in-progress
blocked_by: []
---

# Share M05's exp and thread pool via common.ilk; make the pool's threads persistent

Proposed by the M04 kernel worker ([m04-fast-kernel](../nuclear/theory/results/m04-fast-kernel.md)).
`proto/m05core.ilk` and `proto/m04core.ilk` both use M05's `exp` and thread pool: m04 includes
m05's, as it should, but the code belongs in the shared home. Move them into `proto/common.ilk`
(they name no model), point both packages at it with `@uses`, and make the pool's threads
persistent instead of re-spawning them per call.

**Fidelity:** all `m05core:*` and `m04core:*` ledger records still pass on cake and tosh,
bit-identical to before. Follow the AGENTS.md conventions, and run `ilk align` on common.ilk and
both consumers.

**Speed:** re-time the N = 48 nine-core M05 run and the full M04 run on cake.

Done when the records pass and the speed receipt is committed.
