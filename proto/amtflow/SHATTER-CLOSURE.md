# Does the simulated fluid implement the four shatter axioms?

2026-12-12, UNRATIFIED. Task [task-shatter-closure](../../.tasks/task-shatter-closure.md), prompted by [REVIEW-ASTRA.md](REVIEW-ASTRA.md) §3. Paper only; no thresholds or evidence labels are changed here. Axioms A1–A4: [SHATTER-LEDGER.md](SHATTER-LEDGER.md) §1. Code: [shatter/core1d.py](shatter/core1d.py), [shatter/planar2d.py](shatter/planar2d.py).

## 1. The wall speed: the review is right

A steady, circular, stress-free, barotropic exterior obeys Bernoulli along the swirl: h(ρ) + u²/2 = h(ρ₀), with h = ∫dP/ρ. At the void's surface P = 0, so

    u_wall²/2 = ∫₀^{P_c} dP / ρ(P).

If the medium is compressible at all, it is less dense below ambient pressure, ρ(P) < ρ₀ for P < P_c. The integral then exceeds P_c/ρ₀. With his normalisation P_c = ½ρ₀c² (PP l.131, CM l.154), that bound is c²/2, so **u_wall > c strictly**.

- **It agrees with [SHATTER-PAPER.md](SHATTER-PAPER.md) §1,** which found 1.139c (his constant bulk modulus), 1.177c (constant sound speed) and 1.414c (bulk modulus × α_s²), and exactly c only at fixed density, whose sound speed is infinite. I tabulated it there and did not draw the conclusion.
- **So A4** (the wall at c), **his normalisation and a finite compressibility cannot all hold.** The inequality can be escaped only by extra stress work at the wall, a different ambient pressure, a different kinetic law, or a moving interface.

## 2. What the code does, axiom by axiom

| Axiom | core1d.py and planar2d.py | Base A (α_s from the pressure) | Base B (α_s from the whole speed against v_s) |
|---|---|---|---|
| A1 only his medium | his pressure law, Maxwell stress, breaking laws; no new field | implements | implements |
| A2 past De = 1 it shatters, **and that** cavitates | breaking is the test of L1. Cavitation is a **separate** pressure cut-off: wherever P(ρ) reaches 0 the medium lets go, whatever the test says. In 2D a cell at P ≤ 0 is also **forced** to count as broken (planar2d.py, `state_fields`) | **relaxes**: with α_s² = P/P_c the state test fires at P = α²P_c, a hair before the cut-off, so shattering and cavitation are one event and De adds nothing | **relaxes**: breaking (speed above v_s) and cavitation (pressure at 0) are independent; a void can open in unbroken medium |
| A3 a void, slipping | 1D: the wall is a free surface, exact. 2D: "void" is any cell at P = 0, which under the constant-K law still holds up to 0.607 of ambient density as pressure-free medium | 1D implements; 2D **relaxes** | as A |
| A4 wall at c | the wall sits at the Bernoulli speed of the law: 1.139c for his K | **relaxes** (§1) | **relaxes** (§1). Also: B loads α_s with the **absolute** speed, so a uniform drift just above v_s (0.085c) breaks the medium at zero strain. B has a preferred frame |

**Ledger L10** (curvature pressure with Γ in place of ħ): the review is right that ρ c Γ/R⁴ has the dimensions of pressure per length. And a pressure built from ħ needs a particle's mass, which A1 forbids. L10 stays off; its formula is withdrawn from the ledger.

## 3. Options for A4, none chosen

Each departs from his theory somewhere. Each is **PROPOSED**, run beside the present closure (which takes option C), and none is chosen by outcome.

| | Change | What it costs | Wall |
|---|---|---|---|
| **N, normalisation** | ambient pressure set so that ∫₀^{P_c} dP/ρ = c²/2: P_c/ρ₀c² = ln(3/2) = 0.405 for his K law, 1 − e^(−½) = 0.393 for constant sound speed | his P_c = ½ρc² (PP l.131) | exactly c |
| **S, stiff in tension** | ρ(P) = ρ₀ below ambient pressure, his K above | finite compressibility in tension: the sound speed is infinite there | exactly c |
| **C, wall at the law's speed** | keep his constants; read A4 as "the wall moves at the Bernoulli speed of his medium" | c as the universal limit of the wall: 1.139c with his K | 1.139c |
| **V, a pressurised void** | the void holds a pressure P_v with ∫_{P_v}^{P_c} dP/ρ = c²/2 | A3: a void with pressure is not empty | exactly c |

**B's preferred frame** has its own proposal, **R: load α_s with the speed relative to the local mean flow** (or with the rotation rate times a length the medium supplies, c t_r). It costs the plain reading of CM l.199 (swirl speed against v_s) and buys Galilean invariance.

## 4. Telling De-triggered opening from pressure clipping

**One factor:** the pressure cut-off applied **everywhere** (the present closure, `cut = any`) or **only in broken medium** (`cut = broken`: unbroken medium carries tension, so P may go negative). Everything else is held fixed. Under `cut = broken`, a void can only open where De has shattered the medium, which is A2 read strictly. That makes `cut = broken` the closure that implements A2, and the present one relaxes it.

**Three probes (planted, deciding nothing):**
1. a rarefaction strong enough to reach P = 0, with the breaking test disabled. Under `cut = any` it opens a void with no De at all; under `cut = broken` it must not;
2. a uniform drift across v_s under B: it must break everywhere at zero strain, which shows the preferred frame;
3. one generic opening (G4 at 1.2c) under both values of `cut`, measuring the wall speed, the mass left inside the void and where the void was born.

**The plan already says which.** [SHATTER-PLAN.md](SHATTER-PLAN.md) §5 defines the void as "where the medium has **shattered** and its pressure would go negative". That is `cut = broken`. The code took `cut = any`, our deviation, now a declared factor of the re-run ([SHATTER-LEDGER.md](SHATTER-LEDGER.md), SA-2).

**Done** (planar2d.py `cut`; [audit2d.py](shatter/audit2d.py) and [probe2d.py](shatter/probe2d.py), receipts in `shatter/receipts/`):
1. **The rarefaction** (U = 0.8c each way, breaking off):
    - under `cut = broken` the middle holds tension at the exact state, ρ = 0.510 (exact 0.5102, below the cut-off 0.607), and no void;
    - under `cut = any` it opens a void.
2. **The drift under B:** 1.05 v_s breaks every cell at zero strain, and 0.95 v_s breaks none.
3. **G4 at 1.2c, l = 1** (a probe):
    - **What opens the void:** under A the test fired by itself on every birth cell under both cuts, as the paper says it must (A's test is the cut-off less a hair). Under B with `cut = any` clipping alone opened 8 % of the birth cells; with `cut = broken`, none.
    - **What the void is:** under all four, the opened P = 0 region peaks at 40 of 64 (c t_r)² with about a fifth of the mass in it and no vacuum, so in 2D the "void" is mostly pressure-free medium (A3 relaxed).
    - **Wall speed:** 0.62c (B broken 0.45c), not c.
