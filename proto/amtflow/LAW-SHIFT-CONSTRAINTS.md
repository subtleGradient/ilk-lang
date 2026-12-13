# Does T2's degenerate shift hide an extra mode at nonzero field?

2026-12-12 · **OURS** · Follows [LAW-SOURCE-SHIFT](LAW-SOURCE-SHIFT.md) ·
Checks: `shatter/law_shift_constraints_check.py`

## Freeze

*Frozen before any check below was written or run.*

**Law.** `ℒ = ℒ_SC1+R1 + G1_u(F − λ dw)`, `w = σu♭`, with
`λ, σ` functions of `(s, Φ, χ)`. The kinetic Schur complement vanishes
(LAW-SOURCE-LOADED T1). λ depends on first derivatives of the labels,
and w on the velocities. So the coefficient of the second time
derivatives, `M = λ ∂w/∂v`, is a velocity-dependent matrix. If
`λ dw_k` is not closed in velocity space, `Ȧ − M v̇` is not a total
derivative.

**Reduction (consistent truncation).** Fields homogeneous on lab slices:
* `A_i(t)` (no Gauss term);
* labels `ψ = P x − q(t)`, with P constant and equal to the label gradient of a boosted rest state;
* memory and heat frozen.

Let `v = q̇`. The material velocity is `V = P⁻¹v`. With a tilt (`V ≠ 0`)
the lab electric `F̃_{0i} = Ȧ_i − λ(v)∂_t w_i(v)` has, in the u frame,
both an electric part and a **magnetic** part `B_u = −γ V×E`. Both enter
G1. The label momentum p is conserved because q is cyclic.

**Claims.**

* **K1, constraint algebra.** The Ostrogradsky primary constraints are `φ = π_v + Mᵀπ_A`. Their brackets are `{φ_i, φ_j} = π_A·(dλ∧dw)_{ji}` in velocity space. This vanishes for constant λ and for zero displacement.
* **K2, reduced dynamics.** A is cyclic, so `π_A = 𝒟` is conserved. Routh reduction gives a Lagrangian **first order** in v, `R = 𝒜(v)·v̇ − U(v) − p·v`, with `d𝒜 = 𝔅 = −𝒟·(dλ∧dw)`. When `𝔅 = 0`, v is algebraic: no degree of freedom. When `rank 𝔅 = 2`, one extra degree of freedom appears, a gyroscopic first-order mode. So the count **jumps** when the field switches on.
* **K3, mode properties.** Linearized, the frequency is `ω² = det(H_plane)/b²`, where `b` is the Pfaffian of 𝔅 and `H_plane` is the Hessian of U reduced to the plane. With positive material inertia (H ≈ −inertia) the mode is oscillatory. It is **strongly coupled**: `ω ∝ 1/|𝒟|`. The background is an **energy maximum** of the conserved `H = U + p·v`, so the extra mode carries negative energy. The toy with constant 𝔅 is checked exactly. For SC-1 this relies on the [SC1-CONE](SC1-CONE.md) inertia `eI + S > 0` and on small fields.
* **K4, SC-1 at tilted states** (exact first derivatives at rational boosts, `w = u`):
  * `λ = D` at a loaded state (`s ≠ 1`): `dλ∧dw ≠ 0`, and `rank 𝔅 = 2` for `𝒟 ⟂ V`.
  * `λ = Φ` with isotropic memory: `dλ = 0` in velocity space. With anisotropic memory: nonzero.
  * At `V = 0`: every velocity-space gradient vanishes.
  * The Hessian `L_YY` of the reduced field term, including the magnetic `B_u`, is positive definite when `ε > νV²`.
  * σ = s (a number-weighted w) is also checked.
* **K5, frame.** At a fixed comoving background, `|dλ∧dw| ∝ |V|` as `V→0`. The lab-homogeneous mode boosts to material-frame waves with `k′ = γVω_lab`, which stays bounded, while `ω′ = γω_lab` grows without bound. A constant-coefficient hyperbolic system cannot have that. The **precise next obstruction**: material-frame slices are not well-posed Cauchy surfaces when the field and `dλ∧dw` are both nonzero. This is inferred from the homogeneous family and Lorentz covariance; a full k-space determinant is not computed here.

**Verdict rule.** If K1–K5 hold:
* **λ(D)** fails at loaded states with field (an extra negative-energy, strongly coupled mode, plus K5).
* **λ(Φ)** fails at anisotropic states with field, and survives this test only at isotropic states.

Any exact disagreement reopens the claim.
