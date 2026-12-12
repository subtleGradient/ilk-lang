---
id: task-shatter-admission
level: low
status: done
blocked_by: ["task-shatter-record"]
---

# Reject invalid MEET histories before comparing openings

Review of `1aab784` predicts a rest longitudinal characteristic squared of `1 + 4α/3` in units of c². Verify against the actual stress tangent. Node speeds cannot certify causality. Keep the [historical runs](../proto/amtflow/MEET-RESULTS.md) diagnostic even if mesh checks agree.

Require recipe-bound histories, valid pre-break and final states including tied exits, signed local separation without compensating overlaps, and rejection of unresolved contact even with Python assertions disabled. Check the saved trigger against the selected work criterion and account for missing channels. Preserve rejected histories for diagnosis.

Done with a reproducible characteristic verdict and adversarial admission tests. Disable unsupported paths explicitly. A diagnostic pass cannot replace the [new law baseline](task-shatter-baseline.md).

**Closed as a rejection of historical MEET.** [Admission v1](../proto/amtflow/MEET-ADMISSION.md) (`109b5ec`): 11 optimized-Python regressions passed on cake. All 31 open steps of the reference history passed local signed separation; work timing and absent tied terminal states are excluded. Moving AMT channels remain unknown. The measured rest tangent `1.00972980346 c²` exceeds the causal limit. [Mesh dependence](../proto/amtflow/MEET-MESH-RESULTS.md) independently disqualifies the opening. Only the diagnostic checks carry forward.
