# Does the simulated fluid implement the four shatter axioms?

2026-12-12, UNRATIFIED. Task [task-shatter-closure](../../.tasks/task-shatter-closure.md), prompted by [REVIEW-ASTRA.md](REVIEW-ASTRA.md) §3. Paper first; no thresholds or evidence labels are changed here. Axioms A1–A4: [SHATTER-LEDGER.md](SHATTER-LEDGER.md) §1. Code: [shatter/core1d.py](shatter/core1d.py), [shatter/planar2d.py](shatter/planar2d.py). Checks: [shatter/wallbalance.py](shatter/wallbalance.py) (`receipts/wallbalance.json`, strict 1D path) and [shatter/strictcheck.py](shatter/strictcheck.py).

**Corrected the same day** (§1 rescoped, §2–§4 narrowed). The first version applied Bernoulli across circular streamlines as if any steady barotropic swirl obeyed it. Bernoulli holds across streamlines only for an irrotational exterior. Since Tom's no-fudge rule ([AGENTS.md](AGENTS.md)), every 2D result quoted below came from the regularized path (density floor, pressure cut-off) and is a diagnostic only. 1D results are marked strict where they were rerun without artificial viscosity or floors.

## 1. The wall speed: radial balance for a general swirl

**Assumptions:**
- the flow is steady and circular, u = u_θ(r) e_θ, with no radial flow;
- the medium is barotropic, P(ρ), with h = ∫dP/ρ;
- the exterior is **stress-free**: no Maxwell stress acts (broken medium, or μ = 0);
- the ambient pressure P_c is reached at infinity;
- the void (r < R) is empty, P = 0, with a traction-free wall (CM l.217, NG l.651).

**Radial momentum** gives dP/dr = ρu²/r, so dh/dr = u²/r. Integrating from the wall to infinity:

    h_c ≡ ∫₀^{P_c} dP/ρ(P) = ∫_R^∞ u²/r dr = u_w² · I,    I = ∫_R^∞ (u(r)/u_w)² dr/r,

where u_w = u_θ(R) is the **swirl speed of the medium at the wall**.

**Bernoulli** (h + u²/2 the same on every circle) is a special case. In general d(h + u²/2)/dr = u²/r + u du/dr = u ω_z, with ω_z = (1/r) d(ru)/dr. So Bernoulli holds across streamlines **only where the exterior is irrotational**, u = u_w R/r. That gives I = ½ and u_w² = 2h_c.

**The inequality, properly scoped:**
- **For any compressible monotone law,** ρ(P) < ρ₀ on [0, P_c). Then h_c > P_c/ρ₀, which is c²/2 with his normalisation P_c = ½ρ₀c² (PP l.131, CM l.154).
- **u_w > c exactly when I < h_c/c²:** 0.649 for his constant K (e^½ − 1), 0.693 for constant sound speed (ln 2), 1 for the Q law.
- **Irrotational exterior (I = ½):** the wall is above c, at 1.139c (K), 1.177c (constant sound speed) or 1.414c (Q), as [SHATTER-PAPER.md](SHATTER-PAPER.md) §1 tabulated under that assumption. A finite box lowers I (ambient at 8R: I = 0.492) and raises the wall further.
- **Counter-rotating exterior** (swirl decaying faster than 1/r, I < ½): the wall is above c too. An example is the 2D planted quartet's tapered swirl, I = 0.385, wall 1.298c.
- **Co-rotating exterior** (swirl decaying slower than 1/r over some range, ω_z > 0 outside the wall, I ≥ h_c/c²): the wall can be at or below c.
    - For u = u_w (R/r)ⁿ, I = 1/(2n). The wall is at c for n = c²/(2h_c): 0.771 for K, 0.721 for constant sound speed, 0.5 for Q.
    - A **finite sheath** also works: rotational out to r₁, irrotational beyond. Under K it needs r₁ = 1.16R for uniform swirl (n = 0), 1.23R for n = ¼ and 1.42R for n = ½. The circulation far away is then 1.16–1.19 times the wall circulation, so Γ is no longer one number.

**What is and is not shown:**
- **Shown:** the review's contradiction (A4 + P_c = ½ρc² + finite compressibility) holds **for an irrotational, stress-free exterior**. That is the exterior his texts name (the cavity's outside is irrotational: PP l.105, l.155; CM l.559, as quoted in SHATTER-PLAN's A4 row).
- **Not shown for a general exterior.** A co-rotating stress-free sheath satisfies all of A4, his normalisation and a finite compressibility. It costs "the exterior is irrotational" and a single circulation.
- **Stress changes the balance.** With his Maxwell stress σ in the medium, the radial balance gains dσ_rr/dr + (σ_rr − σ_θθ)/r, and steadiness needs d(r²σ_rθ)/dr = 0.
    - **Both exteriors are sheared.** The irrotational one has shear rate −2u/r. An unbroken Maxwell exterior is therefore not stress-free in either case.
    - **Order of magnitude** (an estimate, not computed): under the Tresca test the stress is capped near αP_c ≈ 0.0036ρc², against a gap h_c − c²/2 = 0.149c² for K. The stress terms would need a large logarithmic range of radii to close it. Not checked in code.

**What the code assumes, verified:**
- **The 1D vortex start** (`core1d.Run(start="vortex")`) is irrotational: l = r·u is the same in every shell. The density is pointwise Bernoulli, which for that profile is exact radial balance (discrete residual 3e-4 near the wall). The wall swirl is the Bernoulli speed, `wall_speed()`. S1's "at balance" means this irrotational state. Γ × ½ and × 2 keep the same density, so they start out of balance on purpose.
- **The 2D planted quartet** (check2d #8, floor2d, audit2d) uses swirl a₀u_w/r · e^(−r²/s²), s = 4a₀, which is rotational, with density from **pointwise** Bernoulli. That is not radial balance.
    - **Size of the imbalance:** at t = 0 the azimuthally averaged dP/dr exceeds ρu²/r by 0.070 against 0.314 at r = 1.375a₀ (22 %). For an isolated vortex of that swirl, radial balance would put h at the wall 0.32 h_c above the cut-off.
    - **Consequence:** the planted voids are pushed inward from t = 0. check2d's "edge where Bernoulli puts it" holds at the start only.
    - **The floor is not purely numerical.** floor2d's radius erosion (the numerical floor of SA-1) mixes numerical erosion with this physical relaxation. SA-1's 4-cell threshold is therefore conservative. All those runs are regularized diagnostics.
- **Dynamics, strict 1D path** (no artificial viscosity, no floors, cut-off never used; wallbalance part C):
    - the irrotational vortex at its Bernoulli wall is steady for 5 turns (radius within 5e-5);
    - the **co-rotating sheath** (n = 0.771, in radial balance, wall swirl exactly c) is steady for 5 turns (radius within 1e-4). The escape above is a steady state of the code's own medium;
    - an irrotational exterior with its wall forced to c (in radial balance, P = 0.10ρc² at the wall) is **unresolved**: at t = 0.025, step 3, the cell next to the wall falls to ρ = 0.593, below the cut-off 0.607. An earlier regularized run (artificial viscosity on, pressure cut-off in use) showed it contracting to a = 0.877R, where its swirl is 1.140c. That is a diagnostic only.

**Swirl speed against the interface's own speed:**
- **A4's "the flow at the void's surface goes at c"** is the **swirl** speed u_w = u_θ(R), the medium's speed **along** the wall.
- **The interface's normal speed Ṙ** is a different quantity. For a free surface the kinematic condition gives Ṙ = u_r(R) (tangency u·n = 0 when steady: CM, NG l.651). Ṙ is 0 in a steady state and is set by radial momentum in a collapse or opening (Rayleigh, CM l.217). Nothing in A4 bounds Ṙ.
- **In the 2D cut-off model** the edge of the P = 0 set is not a material surface. It also moves where density crosses the cut-off, so its normal speed need not equal u_r there. A strict free-surface treatment would enforce Ṙ = u_r.

## 2. What the code does, axiom by axiom

| Axiom | core1d.py and planar2d.py | Base A (α_s from the pressure) | Base B (α_s from the whole speed against v_s) |
|---|---|---|---|
| A1 only his medium | his pressure law, Maxwell stress, breaking laws; no new field. Regularized path only: artificial viscosity in 1D, a density floor in 2D | implements (strict path); the regularized path adds those | as A |
| A2 past De = 1 it shatters, **and that** cavitates | breaking is the test of L1. Regularized path: cavitation is a **separate** pressure cut-off (`cut = any`: P(ρ) reaching 0 lets go whatever the test says; in 2D a cell at P ≤ 0 is also forced to count as broken). Strict path: reaching P = 0 in the medium stops the run (no law for an opening interface) | **relaxes** (regularized): the state test fires at P = α²P_c, a hair before the cut-off, so the two are one event. Strict: breaking is resolved, opening is not | **relaxes** (regularized): breaking and cavitation are independent. Strict: as A |
| A3 a void, slipping | 1D: the wall is a free surface (upstream). 2D regularized: "void" is any cell at P = 0, mostly pressure-free medium (§4); strict 2D has no void at all | 1D implements; 2D relaxes (regularized), absent (strict) | as A |
| A4 wall at c | 1D start and 2D planted voids: the swirl at the wall is the Bernoulli speed of an **irrotational** (1D) or tapered (2D, out of balance) exterior: 1.139c for his K | **relaxes** for the irrotational exterior (§1); a co-rotating sheath would satisfy it, at a cost (§1, §3) | as A. Also: B loads α_s with the **absolute** speed, so a uniform drift just above v_s (0.085c) breaks the medium at zero strain. B has a preferred frame |

**Ledger L10** (curvature pressure with Γ in place of ħ): the review is right that ρcΓ/R⁴ has the dimensions of pressure per length. A pressure built from ħ needs a particle's mass, which A1 forbids. L10 stays off; its formula is withdrawn from the ledger.

## 3. Options for A4, none chosen

Each departs from his theory somewhere. Each is **PROPOSED**, to be run beside the present closure (which takes option C), and none is chosen by outcome. Walls are for his K law.

| | Change | What it costs | Wall swirl |
|---|---|---|---|
| **N, normalisation** | ambient pressure set so that h_c = c²/2: P_c/ρ₀c² = ln(3/2) = 0.405 for his K law, 1 − e^(−½) = 0.393 for constant sound speed | his P_c = ½ρc² (PP l.131) | exactly c, irrotational |
| **S, stiff in tension** | ρ(P) = ρ₀ below ambient pressure, his K above | finite compressibility in tension: the sound speed is infinite there | exactly c, irrotational |
| **C, wall at the law's speed** | keep his constants; read A4 as "the wall moves at the Bernoulli speed of his medium" | c as the universal limit of the wall | 1.139c, irrotational |
| **V, a pressurised void** | the void holds a pressure P_v with ∫_{P_v}^{P_c} dP/ρ = c²/2 | A3: a void with pressure is not empty | exactly c, irrotational |
| **W, a co-rotating sheath** (added with the correction) | the exterior carries co-rotating vorticity next to the wall: I = h_c/c² (e.g. uniform swirl out to 1.16R, then irrotational) | his irrotational exterior (PP l.105, l.155; CM l.559); Γ differs between wall and far field (×1.16–1.19); steady only where the sheath is stress-free (broken medium) | exactly c; steady in the strict 1D code (§1) |

**B's preferred frame** has its own proposal, **R: load α_s with the speed relative to the local mean flow** (or with the rotation rate times a length the medium supplies, c t_r). It costs the plain reading of CM l.199 (swirl speed against v_s) and buys Galilean invariance.

## 4. Telling De-triggered opening from pressure clipping

**One factor:** the pressure cut-off applied **everywhere** (`cut = any`) or **only in broken medium** (`cut = broken`: unbroken medium carries tension, so P may go negative). Everything else is held fixed. Under `cut = broken`, a void can only open where De has shattered the medium, which is A2 read strictly.

**The plan already says which.** [SHATTER-PLAN.md](SHATTER-PLAN.md) §5 defines the void as "where the medium has **shattered** and its pressure would go negative". That is `cut = broken`. The code took `cut = any`, our deviation.

**Since Tom's no-fudge rule, both cuts are regularizations.** His texts bound the pressure drop, ΔP ≤ P_c (NG l.636), so neither tension nor a pressure-free medium below the cut-off is his law, and no law is given for evolving through a newly opening interface ([task-amtflow-no-fudge](../../.tasks/task-amtflow-no-fudge.md)). The strict 2D path stops at the first P ≤ 0. The comparison below is regularized throughout and is a diagnostic.

**Done** (regularized, planted or retired seed; [audit2d.py](shatter/audit2d.py), [probe2d.py](shatter/probe2d.py)):
1. **The rarefaction** (U = 0.8c each way, breaking off):
    - under `cut = broken` the middle holds tension at the exact state, ρ = 0.510 (exact 0.5102, below the cut-off 0.607), and no void;
    - under `cut = any` it opens a void.
    - **Strict** stops at the cut-off with the last valid state kept ([strictcheck.py](shatter/strictcheck.py)).
2. **The drift under B:** 1.05 v_s breaks every cell at zero strain, and 0.95 v_s breaks none.
3. **G4 at 1.2c, l = 1** (a probe):
    - **What opens the void:** under A the test fired by itself on every birth cell under both cuts. Under B with `cut = any` clipping alone opened 8 % of the birth cells; with `cut = broken`, none.
    - **What the void is:** the opened P = 0 region peaks at 40 of 64 (c t_r)² with about a fifth of the mass and no vacuum, so it is mostly pressure-free medium, not an empty cavity.
    - **"Wall speed 0.62c" (0.45c for B broken), as reported then and as quoted in SA-2, is mislabelled.** It is the mean flow speed |u| in the cells just outside the P = 0 set: not the swirl speed along a wall and not the interface's normal speed (§1). A3's void and A4's wall do not exist in that run, so the number says nothing about A4.
    - **Strict:** the same start leaves the law's domain at t = 0.145 (base grid) and stops; see [task-shatter-planar-audit](../../.tasks/task-shatter-planar-audit.md) for its convergence under dt and grid.
