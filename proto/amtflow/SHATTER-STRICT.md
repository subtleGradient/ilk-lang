# The shatter solvers under the no-fudge rule

2026-12-12, UNRATIFIED. This is the audit receipt of the shatter lane: planar2d, core1d and the native `crun`. It is my part of [task-amtflow-no-fudge](../../.tasks/task-amtflow-no-fudge.md), whose policy and cross-lane graph are Tom's. The rule: [AGENTS.md](AGENTS.md). Lane task: [task-shatter-strict](../../.tasks/task-shatter-strict.md).

## 1. What changed

- **Every solver run now chooses its path.** `planar2d.Run(..., strict=)`, `core1d.Run(..., strict=)` and `ensemble2d.make(..., strict=)`. Run's `strict=` has no default.
    - **`strict=True`:** no regularization of any kind. The state must stay inside the law's domain. The first stage, face or quantity that leaves it stops the run with `Unresolved` (what, quantity and value, cell, stage, t, step, grid), and the state at the start of that step is kept untouched.
    - **`strict=False`:** the historical regularized path, bit for bit, for replay. Diagnostic only.
- **Historical replay is preserved.** One sha256 over regularized runs of both solvers, covering the density floor, the cut-off with tension, the G6 clamp, artificial viscosity and a blow-up, is `7b6a970b4b91ad9b` both for the code at `21f9129` and for this code with `strict=False` (`strictcheck.py hash`, on cake).
- **Gates:**
    - **[razors2d.py](shatter/razors2d.py) `run`** (E1/E3) refuses: strict E1/E3 have no frozen marks (they need an amendment SA-3 with fresh seeds). `--regularized` replays the historical path into `receipts/e13diag-*.jsonl`, labelled diagnostic.
    - **[sweep1d.py](shatter/sweep1d.py) and [s1native.py](shatter/s1native.py) `run`/`confirm`** (S1) refuse except with `--regularized`. `table` and `compare` still read the historical receipts.
    - **The full register,** with the 2D/1D check scripts, the native `lrun`/`crun` library gates and the check that the current 3D runner reaches none of them: [STRICT-GATES.md](STRICT-GATES.md), checked by [strict_gate.py](shatter/strict_gate.py).
- **Paused** (stopped by PID, not relaunched, receipts kept in place on the hosts):

| Job | Host | Receipt (lines, sha256/16) |
|---|---|---|
| SA-2 E1/E3, seed 1 (unread) | cake | `~/ilk-lanes/amtflow-cavity/proto/amtflow/shatter/receipts/e13-0.jsonl` (16, `2e22217db70fe9a3`); log `e13-sa2.log` |
| S1 confirmation (`s1native.py confirm`) | tosh | `~/ilk-lanes/lane-continuum/proto/amtflow/shatter/receipts/s1n-confirm.jsonl` (206 of 644, `95217b5b5be0dc1a`) |
| timestep diagnostic, regularized version | cake | `~/ilk-lanes/amtflow-diag/dt2d.log` (16 lines, `acc6b809120f9655`) |

## 2. Inventory: every regularization in the shatter path, and what strict does

| Where | What | Kind | Strict |
|---|---|---|---|
| planar2d `Run._floor`, `prim`, `rhs`, `state_fields` | density floor 1e-6, mass booked as `floor_mass` | artificial floor | none. ρ must stay above the cut-off; else stop |
| planar2d `rhs` | reconstructed face density clamped to the floor | clamp | faces at or below the cut-off are counted; any → stop. (MC- and minmod-limited faces lie between neighbouring cells, so the clamp never acts on valid cells) |
| core1d `pressure`, `sound2`, `energy`; planar2d `hll` via `pt`, `st` | P = max(law, 0), c² = 0 and e constant below the cut-off density | model branch of **ours** (a pressure-free medium below the cut-off): his texts bound ΔP ≤ P_c (NG l.636) but give no law below it | never evaluated: reaching the cut-off in the medium stops |
| planar2d `cut = broken` (`pt`, `st`, `et`) | tension: P < 0 on the same law in unbroken medium | extension of the law outside ΔP ≤ P_c | unused (strict forces the cut-off path, which stops first) |
| planar2d `state_fields` | a cell at P ≤ 0 forced to count as broken | rule of ours | unreachable |
| core1d, planar2d `pressure` | log(max(ρ, 1e-300)) | denominator/argument clamp | ρ above the cut-off is checked first, and below 1e-300 stops (representability) |
| core1d `rhs`, `dt`; Law(cq = 1, cl = 0.1) | artificial viscosity q = c_q ρΔv² + c_l ρ c\|Δv\| in compression; power booked as `lostq` | invented dissipation | refused: a strict Run requires Law(cq = 0, cl = 0) |
| core1d `dt` | CFL denominator + 1e-12 | offset | exact branch: no signal speed → no CFL bound |
| planar2d `step` | dt = CFL dx / max(s_max, 1e-300) | offset | exact branch, as above |
| core1d, planar2d `coefficients` | α_s = √clip(α_s², 0, 1) | cap at 1 (compression) and floor at 0 | α_s² exactly. Where a law needs α_s (T, Q, H14, I, N) and α_s² < 0 → stop. No cap: in compression α_s > 1 (his σ = −P_c√(1 − ΔP/P_c) is defined there) |
| core1d, planar2d law T; core1d H14 | t_r α_s with α_s ≥ 1e-12; t_r/α_s with α_s ≥ 1e-12 | floor | exact limits: t_r = 0 relaxes at once (exp(−∞) = 0); t_r = ∞ not at all. Broken faces under T forget their strain anyway, so t_r = 0 there is the same reset |
| planar2d `rhs` stress | det(C)^(−1/3) with det ≤ 0 replaced by 1 | nonfinite substitution | det ≤ 0 → stop |
| core1d `faces_state` (load vort) | vorticity denominator max(·, 1e-300) | offset | shells must stay ordered, else stop, so the denominator is positive |
| core1d `Run(start="vortex")` | start density max(·, 1e-12) | floor | none: a start at or below the cut-off is refused |
| core1d `Es0`; planar2d `look` | book normalisers max(·, 1e-300); a still start's 1e-6 × outer work | offsets in a measurement | swirl energy, else \|E₀\|; books None if E₀ = 0 |
| ensemble2d `_rho_of_P` (G6) | P clamped at 1e-12 P_c; density at 1e-9 | clamp of a start | a pulse asking for P ≤ 0 is refused |
| planar2d `Run.run` | loop stops 1e-12 t short of a sampling time | silently skipped clock | exact: a step cut to a sampling time lands on it; times compared exactly |
| core1d, planar2d `last = −1e300` | "never broken" sentinel | bookkeeping, every comparison equals that with −∞ | kept (replay identity); not a physical value |
| planar2d `structures` | handedness 0 if \|Γ\| < 1e-12 | measurement threshold | exact sign |
| native `crun` (amtline.ilk `_core.h`, `_crun.h`) | the same as core1d: artificial viscosity, start floor 1e-12, 1e-300 clamps, 1e-12 on α_s and in dt; and a stop at r_wall < 0.01 a₀ that S1 reads as a death | as above; the last one reports a stop as a physical disappearance | **not made strict**: it needs a spec.ilk change on every tier and a native re-check. Gated: S1 refuses new runs |

**Not regularizations but flagged for the policy owner:**
- **The 2D scheme's own numerical dissipation** (HLL fluxes, MC/minmod limiting) is a consistent discretization: it vanishes under refinement and is not a term in the equations. But it is dissipation, and it carries the shock loss that a barotropic medium cannot book. Strict 2D keeps it. Whether it counts as "invented dissipation" is Tom's call. 1D strict has none: without artificial viscosity it has no shock treatment, and shell crossing stops the run.
- **The pressure cut-off and the 2D "void" set** are a closure of ours (SHATTER-PLAN §5, "the cheapest faithful void"), not a law of his.

## 3. Tests of the strict paths

[strictcheck.py](shatter/strictcheck.py) `full`, on cake: all pass (`receipts/strictcheck.json`).
- **Equality:** strict equals the regularized path bit for bit where no regularization acts (a sound wave, 164 steps). Strict sampling ends exactly at t = 1.
- **Explicit stops**, with the last valid state kept and untouched:
    - a rarefaction to P = 0 stops at stage 1 (ρ = 0.564 against the cut-off 0.607), and the kept state is inside the domain;
    - a planted void (density 1e-6) is refused at the start;
    - a G6 pulse asking for P ≤ 0 is refused, with no clamp, while dP = −0.3 is made unclamped;
    - α_s² < 0 in unbroken medium under law T stops;
    - det C ≤ 0 stops;
    - a step that cannot advance t in float64 stops;
    - artificial viscosity is refused.
- **Exact limits:**
    - law T at α_s² = 0 exactly gives t_r = 0, and the strain relaxes at once (C = 1);
    - law Q in compression uses α_s² = 1.365, where the regularized path caps it at 1 (μ 0.00996 against 0.00730).
- **1D strict:**
    - **the irrotational vortex at its Bernoulli wall:** steady for 5 turns (radius within 5e-5);
    - **the co-rotating sheath** with its wall at c: steady for 5 turns (within 1e-4);
    - **his defaults (A) at Γ × 2** with no artificial viscosity: run 5 turns without a stop;
    - **an irrotational wall forced to c:** stops at t = 0.025, where the cell next to the wall falls below the cut-off;
    - **an empty cavity's collapse (Rayleigh, K law):** stops at its first step. The free surface sits exactly on the domain's edge (P = 0), and the first cell undershoots to ρ = 0.559.

## 4. Time step against grid, strict (Binyamin's variable step)

Binyamin, relayed by Tom on 2026-12-12:

> Suggestion,  use a variable iteration time that scales it's interval all the way down to t_p if needed.
> That way you won't hit infinities
> If you’re not do g that already

This tests sensitivity to step size, not evolution at Planck resolution. The diagnostic stop below t_P is not a physical minimum or a prescription for continuing through cavitation.

[dt2d.py](shatter/dt2d.py), receipt `receipts/dt2d.json`.
- **Cases:** retired seed 0, base A, 128 cells.
- **Configurations:** CFL step, dt/2, dt/4, 2N, minmod, sampling cadence halved, and an error-controlled variable step (step doubling) at rtol 1e-3 and 1e-4.
- **No minimum step:** a step that cannot advance the clock or falls below t_P stops the run (none did). A step budget of 40× only stops a run.

| Case | Result |
|---|---|
| G1, M 0.3, to t = 10 (smooth; nothing breaks) | stays in the domain. Kinetic energy 0.111157 (base); **time** refinement moves it by 7.6e-5 (dt/2) and 1.1e-4 (dt/4); **space** (2N) by −9.5e-3; the limiter by −5.4e-2. The variable step agrees with dt/4 to 3e-6 (rtol 1e-4). Space error ≈ 90× time error |
| G4, M 1.2 | leaves the domain (P ≤ 0) at the opening interface, x ≈ L/2. Last valid time 0.145431 (base), 0.145431 (dt/2), 0.145432 (dt/4), 0.145434 (2N), 0.145432 (minmod): **converged** in step and grid; the variable steps stop within one of their own steps (0.1421, 0.1467) |
| G4, M 0.6 (the lowest opening M) | leaves the domain at the same place, t = 0.515622–0.515623 across step and grid |

**Smallest accepted step:** 1.15e16 t_P, for the variable step at rtol 1e-4. No run stalled.

**What it means:**
- **G1 was more sensitive to the grid and limiter than the timestep.** These differences are not absolute error estimates.
- **Both G4 probes reached the domain boundary reproducibly under the tested refinements.** The last valid step brackets the approach; this does not establish physical void formation or exclude a shared spatial discretization bias.
- **A smaller step would not supply the missing law** (AGENTS.md).

## 5. What is now diagnostic only

- **SA-1 and SA-2 E1/E3:** all runs, including the unread partial receipt. All used the density floor and the pressure cut-off. Fresh-seed amendments would be needed before any strict E1/E3.
- **S1:** all 994 runs, the 206 confirmations, and the planted wrong size. They used artificial viscosity (c_q = 1, c_l = 0.1) and the floors. The native receipts also count a wall below 0.01 a₀ as a death.
- **The 2D checks:**
    - check2d, floor2d, audit2d and probe2d are regularized;
    - their planted voids cannot even start in strict mode (a planted void is outside the domain).
- **Not affected:**
    - the selection null ([SHATTER-NULL.md](SHATTER-NULL.md)), which has no solver;
    - [wallbalance.py](shatter/wallbalance.py) parts A and B (analytic and start-state checks);
    - wallbalance part C, now rerun on the strict 1D path.
- **Not audited here:** the cavity code (`cavity/`, rung 0 and G1 of [CAVITY-RESULTS.md](CAVITY-RESULTS.md)) is outside this lane's solvers. It is listed for the cross-lane graph.

## 6. Missing physics, for Tom

I checked these against the TeX before escalating:
- **What happens when the medium reaches P = 0.** His texts give:
    - the **inception** condition (α_s → 0, P_static → 0; CM l.200);
    - the **static** free-boundary problem with a traction-free, tangential wall (NG l.630–655);
    - the **collapse** of an already empty sphere with P_in = 0 (CM l.217);
    - the bound ΔP ≤ P_c (NG l.636).

    They give **no evolution law for a newly opening interface** and none for the medium at or below the cut-off density. Every strict 2D run that opens anything stops there, at a converged time and place (§4): G4 at M 0.6 and 1.2. Until such a law exists, E1's "breaks" can be asked (breaking is his law), but E3's "a void outlives" cannot.
- **A free-surface treatment that keeps P ≥ 0 at the surface.** This is numerics, ours to build, not his physics: a sharp interface (Ṙ = u_r), a level set or ghost fluid, or a positivity-preserving surface cell. Without it the strict 1D Rayleigh collapse stops at once, because the surface sits exactly on the domain's edge.
- **Shocks.** A barotropic medium needs Rankine–Hugoniot jumps with an admissibility (dissipation) condition. That is standard, but not in his texts. The 1D strict path has no shock treatment, and whether 2D upwinding may supply it is the policy question in §2.
- **The native `crun` strict path:** spec.ilk, all tiers, and a re-check on tosh and cake. Until then S1 stays gated.

## 7. The historical cavity code (rung 0, G1, attacks 1–3) and `lrun`, audited before reuse

**Code:** [cavity/radial.py](cavity/radial.py) `Line`, an incompressible medium outside a free wall, in numpy. Rung 0a, 0b and 0w, the attacks, the smooth control and the sheath check all use it, and those produced [CAVITY-RESULTS.md](CAVITY-RESULTS.md).

**`lrun` is its native twin** ([amtline.ilk](../amtline.ilk/spec.ilk), [lines.py](../amtline/lines.py)). No committed result depends on it:
- the rung 0b receipts carry no tier;
- spec.ilk says nothing in the shatter sweeps uses it;
- its cell records FAIL at case 29;
- [fast/rung0b_native.py](fast/rung0b_native.py) only compared it with the numpy receipts.

**Regularizations in `Line`, and in `lrun`, which mirrors it:**

| What | Where | What it touches |
|---|---|---|
| α_s = √clip(1 − u_φ²/v_s² − u_r²/c², 0, ·): **α_s² < 0 read as 0** (our D9; the docstring says "0 where negative") | `alpha` | every law that uses α_s (T, Y, S, Q, I, N). Law K does not. At a wall swirling at exactly v_s, α_s² = 0 there, and the clip acts wherever the swirl exceeds it |
| t_r·max(α_s, 1e-12) under law T | `relax` | gives float64's exact limit (exp(−h/(1e-12 t_r)) = 0 for any h above 1e-10 t_r), but at α_s = 0 only because of the clip above |
| +1e-12 on the shear-wave speed, max(·, 1e-12) under a root, 1e9 for "no bound" | `dt` | the step only. A check with an 8× smaller bound exists ([cavity/dt_check.py](cavity/dt_check.py)); its output was printed, not kept as a receipt |
| a stop at a < 0.01 a₀ **labelled "the cavity closed"** (`lrun`: dead code 1) | `run` | reports a stop as a physical disappearance |
| no check that the medium's pressure stays ≥ 0 (ΔP ≤ P_c): the model is incompressible and tracks only the wall | everywhere | unknown whether any run asked for tension in the medium |
| "makes energy" stops (laws S and Q, made void by CA-2) | `run` | a label "void", not a physical claim: kept |

**Scope of the historical results** (none withdrawn; all quarantined from new physical conclusions until re-run on a strict `Line`):
- **G1's kills at v_s** are half-lives of the wall's swirl, measured while the wall is open and before any stop. Rows under law K do not touch the clip. Rows under the other laws do, at the wall itself.
- **The survivors** (Γ = h/M under T, N, Y) lean on the clip by name (D9), and were already marked undecided.
- **Closures** ("the medium's tension closes the cavity in about 6 τ₀", "with the third face rule the cavity closes") are stops at 0.01 a₀. The reading is "the wall reached 1 % of its radius; continuation unresolved", not "closed".
- **No pressure positivity was ever checked.**

**What a strict `Line` needs:** no clip (stop where a law needs α_s and α_s² < 0), exact limits, steps without offsets, an unresolved stop instead of "closed", and a check that P ≥ 0 in the medium. It is not built.

**Gates:**
- [lines.py](../amtline/lines.py): `run`, `run_parallel` and `s1_jobs` refuse unless called with `regularized=True`, a labelled diagnostic. The instrument and replay tools now pass it explicitly.
- [fast/sweepd.py](fast/sweepd.py): `deal` and `run` refuse without `--regularized`.

## 8. An already open 1D free surface, strict (instrument tests)

[surface1d.py](shatter/surface1d.py), receipt `shatter/receipts/surface1d.json` (cake): all pass.

**Setup:**
- **Strict core1d** with Law(cq = 0, cl = 0), no floors, no clamps, an ideal stress-free medium. No law is changed. The P_c in C is a declared instrument parameter.
- **The wall** is his free surface: the first face, pushed only by the first cell's pressure.
- **Conservation:** mass is exact by construction (Lagrangian shells). Angular momentum is exact in every run (0 error). Energy is shown against the kinetic energy at stake.

| Control | Analytic answer | Finest grid | Order |
|---|---|---|---|
| A, irrotational hollow vortex, K | P(r) Bernoulli (= radial balance), wall at rest | at 1200 shells: wall drift 1.2e-5, P near the wall 3.0e-5 P_c, P extrapolated to the surface 1.8e-4 P_c (→ 0), energy 3e-13 of the kinetic | 2.0 (drift and P) |
| A, constant sound speed (S) | same | drift 2.0e-5, P 2.1e-5 P_c, energy 0 | 2.0 |
| A, Q (zero density at the surface) | same | drift 4.9e-3, P near the wall 3.3e-5 P_c, energy 5e-9 | drift 0.95, P → 1.65 |
| B, co-rotating sheath, wall swirl c (K) | P(r) from radial balance | drift 1.9e-5, P 2.4e-5 P_c, energy 4e-14 | 2.0 |
| C, Rayleigh collapse of an open cylinder from a consistent start (K, P_c = 0.02 to 0.0025) | incompressible exact t(R₀/2) | t/t_inc after extrapolation in N (order 2.00 at each P_c): 1.0073, 1.0043, 1.0024, 1.0013. Extrapolated to P_c → 0: **1.00018** (quadratic) and 1.00019 (linear, two smallest). Energy 3–7e-11 of the kinetic | 2.0 in N |
| C at his P_c = ½ | no closed form | t(R₀/2) = 1.34401, 1.34323, 1.34302, 1.34297 | 2.0 |
| D, Q law: release into the open cavity | centred rarefaction to vacuum: ρ = ((2 − ξ)/3)², front at 2c₀ | density L1 over the fan 2.3e-4; front speed 1.874 (exact 2); energy 2.5e-5 of the kinetic | density 0.88, front 0.44 (the vacuum front, where c → 0, converges slowly) |
| E, K law: the same release | the exact solution puts a finite-mass layer exactly at P = 0 (ρ_cut) | **stops, unresolved**, at the first steps on every grid (t = 0.018 at 200 shells, 0.009 at 400; ρ = 0.570 against 0.607) | n/a |

**C was revised after its first full run**, and that first receipt is kept as `receipts/surface1d-first.json`. Two causes:
- **The outer radius changed with N.** core1d's grid generator cannot compress cells, so "rout = 4" with n₀ = N/6 gave an outer radius near 7, a slightly different problem at each N. It is now pinned at 4R₀ exactly.
- **The compressible correction is not linear in P_c over 0.005–0.02.** A fourth P_c was added, and the extrapolation fits a quadratic, with the linear two-point estimate beside it.

**What it shows:**
- **An already open surface is handled without regularization.** Pressure, conservation and convergence hold against exact answers for steady, collapsing and expanding surfaces: second order wherever the surface has finite density and a sound speed, first order where they vanish at the surface (law Q).
- **The edge case stays unresolved, as designed.** A surface released from pressure under his K law (or the constant-sound-speed law S) at once creates medium exactly at P = 0, with finite mass. That is the edge of his law's domain, and no law continues it. It is the opening problem of §6, not a numerical failure.

## 9. The 2D numerical fluxes: losses under refinement

[flux2d.py](shatter/flux2d.py), receipt `shatter/receipts/flux2d.json` (cake).
- **Runs:** strict, base A, G1 random swirl, seed 0, l = 1, to t = 10.
- **Measurement:** the unbooked loss as a fraction of E₀ at t = 10. That is the energy the HLL fluxes and the limiter dissipate, which a barotropic medium does not book. Booked losses (relaxation, breaking) are separate.

| | 64 | 128 | 256 | 512 | Observed order |
|---|---|---|---|---|---|
| M 0.1, MC | 0.699 | 0.249 | 0.057 | 0.018 | 1.5, 2.1, 1.7 |
| M 0.1, minmod | 0.869 | 0.578 | 0.231 | 0.067 | 0.6, 1.3, 1.8 |
| M 0.3, MC | 0.740 | 0.300 | 0.113 | 0.041 | 1.3, 1.4, 1.5 |
| M 0.3, minmod | 0.887 | 0.597 | 0.285 | 0.105 | 0.6, 1.1, 1.4 |
| M 0.6 | **stops**: leaves the law's domain at t = 0.092–0.118 on every grid and both limiters (the start already reaches Mach 1.5–1.8) | | | | |

**Reading:**
- **These losses are discretization:** they fall with refinement at a positive and rising order, and most of each accrues before t ≈ 4.
- **No nonzero limit can be seen at these grids,** so nothing here suggests a shock. Nor could anything here be claimed as one, since no source law for shocks is given.
- **The losses are not small at 128–256 cells** (6–30 % of E₀). Any 2D quantity that depends on energy must be quoted at two grids with this loss beside it.

