# Can organization stay localized without a hole?

2026-12-12 · **Paper audit, ours, unratified** · [Work order](../../.tasks/task-shatter-localize.md) ·
[Exact controls](shatter/amt_localize_check.py) · Builds on [scale selection](AMT-SCALE.md) and
[contractibility](AMT-TOPOLOGY.md)

**Answer, scoped.** This note adds lab-frame bookkeeping and conditional
predictions. It adds no new exclusion class.

* **L1:** Identities for localized states that are rigidly moving or comoving-periodic. They say what a moving candidate must show in the lab: its energy flux, stress trace and trace budget. For a Lorentz-covariant current on an invariant background, they agree with [AMT-SCALE](AMT-SCALE.md), which already covers stationary and periodic states in **any** inertial frame.
* **L2:** Trace inventories. For PP the trace is nonnegative only on admissible loads. One modular Lean term has a trace that can take either sign. For SC-1 + R1, only rarefaction and heat lower the trace.
* **L3:** SC-1 + R1 admits an exact family of static heat spots. Whether generic disturbances end in one is **not** shown.
* **L4:** Linear rotational modes under R1, quoted from [SC1-RELAX §4](SC1-RELAX.md#4-linear-stress-modes-and-characteristics). These are per-mode rates, not lifetime bounds for general lumps.

No mechanism found here supplies a selected size or a restoring response.

Conventions: signature `−+++`, `c=1`. Currents are conserved on the
**first** index, `∂_μJ^{μν}=0`, so `J⁰⁰` is energy density, `J^{0i}`
momentum density and `J^{i0}` energy flux. They need not be symmetric.
`τ = η_{μν}J^{μν} = −J⁰⁰ + tr₃J` is a Lorentz scalar when J is a tensor.

## Inventory

| | Flat PP current ([C2](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load), [scale](AMT-SCALE.md)) | Modular Lean hyperelastic term | SC-1 cold ([tangent](SC1-TANGENT.md)) | SC-1 + R1 ([relax](SC1-RELAX.md)) |
|---|---|---|---|---|
| Transport law | `∂J=0` assumed, not derived from the action. `□U=0` is [printed separately](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L838) | No conservation law stated | Elastic Euler–Lagrange equations; symmetric `T` | Adds Maxwell memory with time `τ` and a comoving heat scalar `χ` |
| Conserved quantities | Energy-momentum, if conserved. [No tensor winding](AMT-TOPOLOGY.md). Flux is not frozen in ([scale](AMT-SCALE.md#what-could-forbid-the-amplitude-direction)) | — | Labels `s u`, energy-momentum. No circulation theorem stated or derived: shear stress removes the barotropic-fluid hypothesis | Same; heat-dependent inertia also departs from barotropic flow |
| Linear channels | Not derived for the nonlinear current | — | Longitudinal at `0.820c` (1a) or `0.711c` (1b), transverse at `0.0697c` or `0.0604c`, at rest and frozen | [§4 rates](SC1-RELAX.md#4-linear-stress-modes-and-characteristics): transverse `λ²+λ/τ+c_T²k²=0`. Heat advected, not diffused |
| Lengths | `ℓ = c t_p` | the same | None. `(x,t)→λ(x,t)` maps solutions to solutions | `cτ = r_e` ([CM 826](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)) and hence `c_Tτ` |
| `τ` relative to rest | `P_c(1−q)(3−q)/q`, **≥ 0 for admissible `0<q≤1`** | adds `χ_h[q²+3/q²−4+2|e|²−2|b|²]` (rest frame of u; either sign) | `(s−1)(s+1−m) + 2αs²Φ` | the same `− χ s` |

## 1. Lab identities for moving candidates (L1)

**Hypotheses.** J is conserved and has one of two forms. Either it is a rigid
profile `J(t,x)=F(x−vt)`, or it is periodic in comoving coordinates, in which
case average over one period. J and `|x|J` are integrable, and boundary terms
vanish. Decay faster than `|x|⁻³` suffices. A dipole tail at exactly
`|x|⁻³` does **not** qualify.

Then `∂_j⟨J^{jν} − v^jJ^{0ν}⟩ = 0` (time derivatives of periodic averages
vanish). Testing against `x_k` gives

    ∫⟨J^{k0}⟩ = v^k E,    ∫⟨tr₃J⟩ = v·P,    ∫⟨τ⟩ = v·P − E.

No symmetry of J is used.

**Covariant form.** Assume J is a Lorentz-covariant tensor current, its
background is invariant (`U=η` at infinity for PP), and `|v|<1`. Then `(E,P)`
is a four-vector and the comoving state is stationary or periodic with
energy `E′`. Any hidden momentum `P′` cancels:

    ∫⟨τ⟩ = −E′/γ,        and for symmetric J:  ∫⟨τ⟩ = −E/γ².

**This restates [AMT-SCALE's virial](AMT-SCALE.md#virial-independent-of-allowed-variations)
in the lab. It is not a new exclusion:** a pointwise `τ ≥ 0` on admissible
loads, together with `E′>0`, contradicts it. Its use is diagnostic. A moving
candidate must show energy flux `vE`, stress trace `v·P`, and a negative trace
budget when `E′>0`.

**Outside L1.** If `|v|=1`, a rigid profile requires `v·P = E + ∫⟨τ⟩`. PP's
momentum row is not bounded by its energy density. The controls give
`J^{0x}/J⁰⁰ = 5/4` at `q=1/4, v=1/2`, and `|e|/D = α²/|V|` in the slip
channel. So luminal profiles are not excluded by this argument. Transients
that are not exact profiles are also not covered. The same non-dominance blocks a
decay-rate bound from the trace sign, and the
[trapping argument](AMT-SCALE.md#virial-independent-of-allowed-variations)
needs bounded momentum moments that nothing yet guarantees.

**Modular hyperelastic term.** The [FieldCalculus stress](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L57)
`χ_h(UηU−η)` adds `χ_h[4f(D)+2|e|²−2|b|²]` to `τ` at the rest frame of u.
This can be negative. The control uses `q=0.99`, `χ_h=1/4`, `|b|²=4`.
The term has no stated conservation law, so the L1 hypotheses are not met
and it gives no prediction yet. If such a law is derived, L1 becomes a
necessary condition. A stationary candidate would need the wedge term to
supply the whole budget, which locates the deficit in wedge-dominated regions.

## 2. The SC-1 trace (L2)

`T = ΠΨ − eη` with `e = (m+χ)s + p + μΦ`, `p=s²/2`, `μ=αs²`. On the
[R1 state domain](SC1-RELAX.md#2-state-and-algebraic-rates), the deviation
from the cold, relaxed rest state is

    τ − τ₀ = (s−1)(s+1−m) + 2αs²Φ − χs,        τ₀ = 1−m.

Here `s>0`, `h` and `γ` are positive definite and `det γ=1`. This was checked
exactly in rest, sheared, unrelaxed and boosted samples. Compression and
shear raise τ. Only rarefaction (`s<1`) and heat (`χ>0`) lower it.

## 3. An exact static family: isobaric heat spots (L3)

R1 gives heat inertia but no pressure and no flux
([R1 costs](SC1-RELAX.md#1-inputs-and-choices)). Take `s=1`, at rest,
relaxed memory (`γ=C`) and any smooth compact `χ(x) ≥ 0`. Then
`T − T_cold = χ u⊗u`. Stress and momentum are independent of `χ`,
and the dissipation `Q=0`. **So this is an exact static solution** for every
shape and amplitude, and translates of it are solutions too. Its
`−τ/J⁰⁰ = 1`, consistent with L1 at `v=0`.

[A later controlled return](AMT-MEMORY-HEAT.md) reaches a nontrivial
member of this family from cold rest and tests a longitudinal
tensor reader. It uses a designed force, not generic capture.

**What is not shown:**

* That generic disturbances end in such a state. Dissipation `Q>0` wherever the deviatoric stress is nonzero, so heat is produced locally. Whether the material comes to rest with that heat in place is not derived; convergence is not derived either.
* That heat spots are the only exact survivors.
* How an AMT tensor detector would see `χ`, since no map from the SC-1 state to `U` exists.

Wave speeds inside a uniformly heated relaxed state are multiplied by
`(m+s)/(m+χ+s)` ([§4](SC1-RELAX.md#4-linear-stress-modes-and-characteristics)).
That is a frozen, local result, not a scattering prediction. The statement
that a decay would be an artifact holds only within R1's no-flux assumption.

**Consequence for instruments.** Any excess-energy observable applied
to an R1 run must report the thermal store `∫sχ` (lab-frame form as
measured) separately from the rest. Otherwise an exact static heat
spot is indistinguishable from a localized survivor by energy alone.

## 4. Linear rotation under R1 (L4)

Linearize about a uniform relaxed rest state. The transverse velocity
modes follow [SC1-RELAX §4](SC1-RELAX.md#4-linear-stress-modes-and-characteristics):
`λ² + λ/τ + c_T²k² = 0` with `ν = c_T²τ` and `k* = 1/(2c_Tτ)`.

* `k > k*`: oscillating modes with `Re λ = −1/(2τ)` exactly.
* `k < k*`: two real negative roots. The slow root's rate lies in `[νk², 2νk²]`.
* `k = k*`: a repeated root `−1/(2τ)`. The mode carries a `t e^{−t/2τ}` term.

These are **per-mode** rates in linear theory, controlled exactly. A
general lump superposes all `k`. The slow rate goes to 0 as `k→0`, and the
critical mode is secular. **So they give no lifetime bound for a lump of
size L,** only the statement that a fixed linear Fourier component decays.

With `τ = r_e/c`, `c_Tτ = 0.0697 r_e` (1a) or `0.0604 r_e` (1b). Nothing here
selects a size.

**Momentum accounting is conditional.** For a compact force, the
longitudinal and transverse Helmholtz parts each have `|x|⁻³` tails,
which cancel outside the support. How much momentum each part "holds"
depends on the integration domain and the order of limits. The direction average
`⟨k̂k̂ᵀ⟩ = I/3` at `k→0` is a property of that limit, **not** the fraction
of impulse that a general neutral disturbance propagates outward. L1
does not apply to states with such tails.

**Thin vortex rings (classical, conditional).** The thin-core Kelvin
ring of incompressible, inviscid fluid has `dE/dI = U` and
`dU/dI = (7/4 − ln(8R/a))/(8π²ρR³)` at fixed `Γ` and core volume.
That is negative once `ln(8R/a) > 7/4`; the jets are checked exactly. Applying
this to SC-1 + R1 assumes several things not derived here. The core must be
large compared with `c_Tτ`, so the material is effectively fluid. Mach number
and `τ`-scale Weissenberg number must be small. Compressible and relativistic
corrections must be negligible. Under those assumptions a forward impulse
enlarges and slows a ring, and a ring is a viscous transient in a
continuous family.

## Conditional predictions

Freeze these before any run. Each row states what follows **if** its
hypotheses hold.

| Candidate | Hypotheses | Prediction | Distinguishing measurement |
|---|---|---|---|
| Rigid or comoving-periodic moving state | L1: integrable, decay faster than `|x|⁻³`, conserved | `∫⟨J^{k0}⟩ = v^kE`, `∫⟨tr₃J⟩ = v·P`; covariant with `E′>0`: `∫⟨τ⟩ = −E′/γ < 0` | Lab energy flux, stress trace and τ in a window, including flux through its boundary |
| PP texture, `|v|<1` | Covariant, conserved, admissible `0<q≤1`, `E′>0` | None exist (AMT-SCALE, restated) | — |
| Heat spot under R1 | R1 as stated, no heat flux | Static for any shape; `−τ/J⁰⁰ = 1`; zero stress and momentum | Report `∫sχ` separately; check that stress is uniform |
| Linear rotation under R1 | Linearized about relaxed rest | Per-mode rates above | Fourier-resolved decay; no size claim |
| Thin ring | Classical thin-core assumptions transferred | Forward impulse: larger R, smaller U | Signed impulse test on a ring already identified |

**Survivor versus packet.** Assume a symmetric current, conserved energy and
momentum, finite second energy moment and vanishing boundary terms. Then

    d²(Eσ²)/dt² = 2(∫τ + M²/E),        M² = E² − P².

A rigidly moving state makes the left side zero. A positive time average
means spreading. It is a test inside its hypotheses, not a classifier
for open windows. A window test must also count flux through `∂W`.

## What would change this

* **For PP:** a conserved current with a trace that can be negative, as in the modular term; a non-flat connection force satisfying `∫⟨x·F⟩ = −∫⟨tr₃J⟩` ([decision](AMT-SCALE.md#other-apparent-sources-of-a-length)); or a bound on momentum moments that makes long transients decidable.
* **For SC-1:** a further intrinsic length; heat flux or thermal pressure, which would change L3; cohesion; or gradient-dependent relaxation, which would break the algebraic-rate assumption behind §4.
* **For both:** an exchange law ([U3](SOLUTION.md)). PP has the length `ℓ` and, on admissible loads, no trace deficit. SC-1 lowers the trace only by rarefaction or heat, and its only length comes from `τ`.

## Replay

```sh
tools/ilk-remote --lane amt-localize --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_localize_check.py
```

The controls use exact rationals. They cover:

* the lab identities with asymmetric `k` and boosts, plus a planted symmetric-shortcut control;
* PP and modular trace algebra, and PP momentum-row non-dominance;
* the SC-1 trace in boosted, sheared states;
* heat-spot statics and the χ-jet;
* transverse roots, including the repeated root;
* the `k→0` direction average;
* the thin-ring jets.

There are no trajectories and no global or lifetime claims.
