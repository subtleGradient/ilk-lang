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

## Results · 2026-12-12

**The concern is confirmed in the homogeneous sector. K1–K4 hold
exactly, and K5 holds as frozen: an inference, not a full k-space
determinant.** A vanishing kinetic Schur complement is not enough. At
nonzero displacement, with `dλ∧dw ≠ 0` in velocity space, the primary
constraints fail to commute and the degree-of-freedom count rises by
one. The new mode is first-order (gyroscopic) and strongly coupled
(`ω ∝ 1/|𝒟|`). The background is an energy maximum for it.

### K1 · Constraint algebra (exact identity)

With `M_ki = λ ∂_{v_i} w_k`, the second derivatives of w cancel, giving

    {φ_i, φ_j} = π_{A,k}(∂_j M_ki − ∂_i M_kj) = π_A·(dλ∧dw)_{ji}.

It is zero for constant λ (λdw closed, so `A − λw` is a point
transformation) and for zero displacement. Verified for polynomial
`λ(v), w(v)` and arbitrary `π_A`.

### K2 · Routh reduction and the jump

`π_A = 𝒟` is conserved. Then `Ȧ = Y(𝒟, v) + M v̇`, and

    R = −(𝒟·M) v̇ − U(v) − p·v,   𝒜 = −Mᵀ𝒟,   d𝒜 = 𝔅 = −𝒟·(dλ∧dw)

(identity verified). The equation of motion is `𝔅 v̇ = −∇_v(U + p·v)`.

* `𝔅 = 0`: v is algebraic, and there is no material degree of freedom in this sector.
* `rank 𝔅 = 2`: two components evolve to first order, and the kernel direction is a constraint. That is one extra degree of freedom.
* Dirac count for `(A, v)`:
  * rank 0: 3 primary + 3 secondary constraints, so `(12−6)/2 = 3` degrees of freedom;
  * rank 2: 2 second-class primaries, plus one primary with a secondary, so `(12−4)/2 = 4`.

### K3 · The extra mode

Let `H = U + p·v` (the conserved Noether energy of the sector, at fixed
p and 𝒟). Its Hessian is minus the material inertia, plus field
corrections. SC-1's inertia `eI + S` is positive ([SC1-CONE](SC1-CONE.md)).
So for small fields the background is an **energy maximum** and the
mode is linearly stable but has negative energy. Its frequency is
`ω = m/b` (toy, exact) and in general `ω² = det H_plane / b²`, with
`b ∝ |𝒟|`. It diverges as the field switches off: **strong coupling**.
Coupling to positive-energy modes (`k ≠ 0`, dissipation through R1) is
the usual route to runaway. That is not computed here.

### K4 · SC-1 at tilted states (exact jets)

Setup: boosted rest at `V = 3/5` (`γ = 5/4`), `s = 1.331`, and
`𝒟 ⊥ V`:

* **λ = D:** `dλ∧dw ≠ 0` and `rank 𝔅 = 2`. This holds for isotropic and anisotropic memory, and for `w = u` and `w = s u`.
* **λ = Φ:** zero velocity-space gradient with isotropic memory, nonzero with anisotropic memory, giving rank 2.
* **V = 0:** every gradient of `s`, Φ and D vanishes. So in the comoving homogeneous sector there is no bracket.
* **Magnetic part:** the reduced field Hessian `εE_x² + γ²(ε−νV²)|E_⊥|²` is positive (for `r = 0, ½, 1`). Routh inversion is therefore valid.

### K5 · Frame

At a fixed comoving state with boosts `V = 2t/(1+t²)` and
`t = 10⁻¹, 10⁻², 10⁻³`, the ratio `𝔅₁₂/V` converges to within 1% and
is nonzero. The lab-homogeneous extra mode has `ω_lab ∝ 1/|𝔅| ∝ 1/V`.
Boosting it to the material frame gives a bounded `k′ = γVω_lab` while
`ω′ = γω_lab → ∞`. A constant-coefficient hyperbolic system cannot do
that. **This is the precise next obstruction:** with `F̃ ≠ 0` and
`dλ∧dw ≠ 0`, material-frame slices fail as well-posed Cauchy surfaces.

The argument uses Lorentz covariance of T2 (u from the material, G1 in
the u frame) and the exact boost of the uniform background. It is
**not** a computed k-space determinant. That is the next check: show the
`k′ ∥ V`-family root explicitly in the material-frame pencil around rest
plus a uniform field.

### Verdict

* **λ(D):** fails at loaded states (`D > 0`) with nonzero field. There is an extra negative-energy, strongly coupled homogeneous mode, plus the K5 obstruction.
* **λ(Φ):** fails at anisotropic states with field. It survives this test at isotropic memory, where `dΦ = 0` in velocity space.
* **Any λ with `dλ ≠ 0` in velocity space at a field-carrying state:** gets the same structure, since the obstruction is `𝒟·(dλ∧dw)`.

Combined with LAW-SOURCE-SHIFT, the only T2 shifts untouched by either
test depend on Φ alone and are evaluated at isotropic memory states.
That is not a reachable open set once fields or shears appear.

### Scope and receipt

Covered: the homogeneous lab-slice truncation, frozen memory and heat,
and small fields for the energy sign. The toy uses constant 𝔅 and the
inertia stand-in m. Not computed: the full field-theory determinant
(K5 next), nonlinear coupling to the `k ≠ 0` modes, and R1 dissipation.

```sh
tools/ilk-remote --lane amt-source --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/law_shift_constraints_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread: **4/4 OK, first run**.

## Correction · 2026-12-12 · [LAW-SHIFT-POLE](LAW-SHIFT-POLE.md)

* **K3's energy statement is withdrawn.** "Energy maximum / negative-energy mode" used the lab Routhian energy `U + p·v` at fixed label momentum and displacement. That quantity depends on the frame (boosted energy mixes in momentum). In the material frame the corresponding branch has **positive** Krein energy below `k*`. The defect is the finite-k pole and the exponential growth above `k*`, not a negative-energy oscillator.
* **K5 is confirmed directly.** The material-frame time matrix `M + iεσ₀(Λ∧E₀)` is singular at `k* = w₀/(εσ₀|ℓk̂×E₀|)`. This equals the boosted homogeneous limit `w₀/(s₀|𝒟|)` exactly, at fixed comoving field.
* **"At field-carrying states" means generic fields:** electric displacement with `Λ(k)×E₀ ≠ 0`, or magnetic with `Λ∧(B₀×k) ≠ 0`. A purely magnetic background has no pole but has an unbounded-speed `ω ∝ k²` branch.
* **The λ(Φ) "fails at anisotropic states" verdict holds only with frozen memory.** Such states are not stationary under R1. At exact isotropic relaxed states λ(Φ) has `ℓ = 0` and survives.
