---
id: task-cavity-rung0b
level: low
status: done
blocked_by: ["task-cavity-rung0a", "task-cavity-prereg"]
---

# Rung 0b (day one): does a hollow line vortex persist in his medium?

The rung-0a solver with his Maxwell stress outside, his wall (zero traction, zero static pressure), and every declared reading of [CAVITY-PLAN.md](../proto/amtflow/CAVITY-PLAN.md) §2 (interior, amplitude and wall speed, the three laws for how α_s enters the moduli), at a = r_t and a = r_c, to 100 τ₀. Controls: bonded wall (must decay like M3e), μ_s = 0 (must recover Kelvin), Γ × 0.5 and × 2, no circulation.

Done when each reading is classed persists, slowly dying or fails by the frozen criteria, with the limiting cases checked against their known answers, and go/no-go G1 is written down.

## Evidence

2026-12-11: Classes for all 231 readings with controls, driven walls and continuations to 2000 τ₀: [CAVITY-RESULTS.md](../proto/amtflow/CAVITY-RESULTS.md); receipts `proto/amtflow/cavity/receipts/0b-*.jsonl`. G1 is written there: no HIS-only reading persists; only Γ = h/M with a yielded sheath (HIS-R), rule-dependent.
