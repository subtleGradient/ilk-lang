---
id: task-shatter-surface1d
level: low
status: done
blocked_by: []
---

# Strict numerics of an already open 1D free surface (instrument tests)

Part of [task-shatter-strict](task-shatter-strict.md) under [Tom's rule](../proto/amtflow/AGENTS.md). Instrument tests only: planted controls that decide nothing. No clamps, no artificial viscosity, no change to any law (where a control uses another P_c, it is a declared instrument parameter). A newly opening interface stays unresolved. Numerical fluxes are discretization: their losses are measured under refinement, with no physical shock claims.

Done when:
- [surface1d.py](../proto/amtflow/shatter/surface1d.py) checks pressure, conservation and convergence against analytic controls of an open surface;
- [flux2d.py](../proto/amtflow/shatter/flux2d.py) gives the 2D flux losses under refinement;
- the historical cavity/G1 code and `lrun` are audited and gated before any reuse ([SHATTER-STRICT.md](../proto/amtflow/SHATTER-STRICT.md) §7, §8).

## Evidence

2026-12-12 (cake; receipts `shatter/receipts/surface1d.json`, `surface1d-first.json`, `flux2d.json`; write-up [SHATTER-STRICT.md](../proto/amtflow/SHATTER-STRICT.md) §7–§9):
- **surface1d, all pass.** Strict, no artificial viscosity, no floors.
    - **Steady hollow vortices (K, S) and the co-rotating sheath:** second order in wall drift and near-wall pressure; at 1200 shells, about 2e-5 P_c.
    - **Law Q:** first order.
    - **Angular momentum:** exact. **Energy:** below 1e-8 of the kinetic energy.
    - **Rayleigh collapse of an open cylinder** (consistent start): extrapolated in N (order 2.00) and to P_c → 0, it meets the incompressible exact time to 1.8e-4.
    - **The Q-law release to vacuum** against the exact rarefaction: density order 0.88, vacuum front order 0.44.
    - **The K-law release:** stops unresolved, as it must: its exact solution creates mass at exactly P = 0.
- **C revised after its first full run,** which is kept: the outer radius varied with N, and the P_c correction is not linear.
- **flux2d:** the unbooked 2D losses fall with refinement (orders 1.3–2.1). At 512 cells: 1.8 % (M 0.1) and 4.1 % (M 0.3) with MC; 6.7 % and 10.5 % with minmod. No physical shock claim. M 0.6 leaves the law's domain at t ≈ 0.1 on every grid.
- **Cavity/G1 and lrun audit** (SHATTER-STRICT §7):
    - **No committed result used lrun.**
    - **`Line` regularizations:** it clips α_s² at 0, uses 1e-12 floors and offsets, labels a stop at 0.01 a₀ "closed", and never checks P ≥ 0.
    - **Scope:** CAVITY-RESULTS is quarantined, with a status note at its top; nothing is withdrawn.
    - **Gates:** lines.run, run_parallel and s1_jobs need `regularized=True`; sweepd needs `--regularized`.
- **Open:** a strict `Line`; a strict native `crun`; a law for opening interfaces (Tom).

