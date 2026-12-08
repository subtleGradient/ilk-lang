---
id: task-nuclear-ilk-shared-pool
level: low
status: done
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

## Evidence

- Results and speed receipt: [ilk-shared-pool](../nuclear/theory/results/ilk-shared-pool.md). Code: `07f6c56`, then the commit
  holding this section (m04core's thread cap and the receipt).
- cake and tosh: every `common:vexp`, `common:parfor`, `m05core:*` and `m04core:*` record passes; old and new kernels
  bit-identical; a full M04 run's 165 matrices identical. `ilk align` passes on all seven packages.
- Speed on cake: M05 N = 48 nine cores 8.3 s before and after. Full M04 33.2 s before, 33.1 s with the persistent pool
  alone, 26.9 s with m04core's thread cap lowered as well (tosh 69.2 → 57.7 s).
- Outside this task's paths: one-condition fix in `ilk/ilk.py`. Follow-ups listed under "What changed for users" and
  "`ilk` and other packages" in the results.
