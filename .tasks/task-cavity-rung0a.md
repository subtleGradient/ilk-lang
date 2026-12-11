---
id: task-cavity-rung0a
level: low
status: pending
blocked_by: ["task-cavity-plan"]
---

# Rung 0a: a hollow line vortex in an ideal fluid, against Kelvin and Rayleigh

A float64 1D radial solver with a free wall (swirl, shear stress, wall radius), plus linear modes m ≤ 3. Run on cake or tosh, not gold. Checks, per [CAVITY-PLAN.md](../proto/amtflow/CAVITY-PLAN.md) §3: radius a = Γ/(2πU_wall) to 1 %; Kelvin's frequencies (U/a)(m ± √m) to 2 %; a spinless void collapses in 0.915 R₀√(ρ/P) to 2 %; energy and circulation conserved to 1e-6 over 100 τ₀.

Done when all four pass with receipts, or the failing one is explained. These set the tolerances the preregistration freezes.
