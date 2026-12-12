---
id: task-alt-director-cones
level: low
status: done
blocked_by: ["task-alt-prereg"]
---

# Check the characteristic speeds of the covariant director under load

Independently derive the principal symbol of [A4-6](../proto/amtflow/ALT-LEDGER.md) projected onto the two tangent modes. Start with the great-circle reduction in [REVIEW-ASTRA.md](../proto/amtflow/REVIEW-ASTRA.md). Check static constant-gradient and uniform time-rotating patches, propagation parallel and perpendicular to the gradient, and vacuum. Distinguish the tangent velocity Hessian, its scalar lower bound in [director.py](../proto/amtflow/alt/director.py), invertibility of the momentum solve, real characteristics and containment within c.

Done when a signed calculation gives both branches, the first forbidden load or a bound, and a scoped decision on the universal-speed claim. If disputed, predeclare a small `planted` packet check at two grids and steps on tosh/cake with analytic slopes and solver residuals. Record a contradiction or an unresolved check as such, never as a generic-run kill. Send the result to the orchestrator before spending more 3D time.

## Done (2026-12-12)

The review's calculation is confirmed. In-plane mode along a static load: v² = 1 + 2εf″/f′ (1.384 at ε 0.1). Rotating patch: the time coefficient vanishes at ε = −0.0844. Out-of-plane: v² = f′/(f′ + k₀²), tachyonic m² = f′k₀²/(f′ + k₀²). director.py at two grids and steps: 1.379/1.396 and 1.368 (standing waves); out-of-plane 0.646/0.662 with m² 0.67/0.83; solve residual ≤ 3e-6 (`alt/receipts/p4-cones.json`, `alt/cones.py`). Decision: the universal-c reading of A4-6 fails under any load. Within L = −F(X), a spatial cavitation wall forces superluminal characteristics. PROPOSED repairs with distance are in [ALT-RESULTS.md](../proto/amtflow/ALT-RESULTS.md). Sent to the orchestrator before any more 3D time.
