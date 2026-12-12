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
