---
id: task-cavity-rung0a
level: low
status: done
blocked_by: ["task-cavity-plan"]
---

# Rung 0a: a hollow line vortex in an ideal fluid, against Kelvin and Rayleigh

A float64 1D radial solver with a free wall (swirl, shear stress, wall radius), plus linear modes m ≤ 3. Run on cake or tosh, not gold. Checks, per [CAVITY-PLAN.md](../proto/amtflow/CAVITY-PLAN.md) §3: radius a = Γ/(2πU_wall) to 1 %; Kelvin's frequencies (U/a)(m ± √m) to 2 %; a spinless void collapses in 0.915 R₀√(ρ/P) to 2 %; energy and circulation conserved to 1e-6 over 100 τ₀.

Done when all four pass with receipts, or the failing one is explained. These set the tolerances the preregistration freezes.

## Evidence

2026-12-11: [rung0a.py](../proto/amtflow/cavity/rung0a.py), receipt `proto/amtflow/cavity/receipts/rung0a.json`, on tosh and cake. Kelvin's radius to 0.5 %, bending modes exact, Rayleigh 0.9147, μ_s = 0 conserved below 1e-6 over 100 τ₀. Also against the exact solution for a free wall in a Maxwell medium (2e-4) and a smooth core against shear waves (1.2e-3).
