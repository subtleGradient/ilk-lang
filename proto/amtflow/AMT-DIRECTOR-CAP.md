# What is the least material shear needed to carry a round Hopf curvature?

## Freeze AT293

Return to [Binyamin's director suggestion](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
and the [patch question](https://github.com/lilalittle/asymmetric-tensor/issues/118).
In a single flat material rest slice test the proposed
global one-form lift `dR=Γ n*area/(4π)` against the
actual PP shear allowance. Use a unit Hopf map pulled
back by inverse stereographic projection of scale L.
Minimize the peak speed over smooth lifts, requiring
both a circulation lower bound and an explicit regular
finite-square-norm control for any claimed sharp value.
Distinguish phase and material normalization, direct
Clebsch speed and compensated lift, helicity and sphere
degree. Constructed diagnostic only; no evolution claim.

## Result · the best possible peak is fixed by a circle that is not the core

For the curvature and scale defined below, the exact minimum is

    min ‖R‖∞ = (3√3/4) |Γ|/(2π L).

The familiar central circle gives only the factor one. A smaller
circle carrying a fraction of the circulation gives the sharp bound.
No phase adjustment of a regular global potential can lower it.

### 1. What is being identified?

Use the [preprint's spatial rest metric and velocity ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L150).
Fix a constant timelike axis u, use lengths on its Minkowski-orthogonal
hyperplane, and require R spatial. Equivalently the norm is the
positive rest contraction using `η⁻¹+u⊗u` for unit u. Projection,
lengths and circles transform together under a joint Lorentz boost.
There is no lab-simultaneous length substituted for a rest length.
This is an exact instantaneous budget test, not a low-speed equation.

**PROPOSED identification:** charge a single global R as the entire
rotational material velocity, with curvature `dR=Γ n*area/(4π)`.
Here area is the outward area form of the unit sphere. The sign
can be reversed with no effect on the peak. Locally this permits
adding a phase gradient to a Clebsch potential; the sum is being
charged in the shear channel, **not** split between shear and
longitudinal pressure. The phase is a physical freedom if changing
it changes the load. No instantaneous minimization law is proposed.

### 2. A sharp lower bound independent of the lift

Use dimensionless Cartesian coordinates `(x,y,z)=X/L`,
`ρ²=x²+y²`, `r²=ρ²+z²`, `D=1+r²`. Set

    Z=(2(x+i y), 2z+i(r²−1))/D,
    n=(2 Re(conj Z₁ Z₂), 2 Im(conj Z₁ Z₂), |Z₁|²−|Z₂|²),
    A=Im(Z† dZ).

The spinor Z has unit norm. In a local section
`Z=exp(iχ)(cos(Θ/2),exp(iΦ) sin(Θ/2))`,
`A=dχ+sin²(Θ/2)dΦ`, so `dA=n*area/2` globally.
This is the standard Hopf projection after inverse stereographic
projection. Its equatorial-plane circle `ρ=1,z=0` is a fibre
with circulation `2π` for A. Thus `R₀=Γ A/(2π)` has the stated
curvature and fibre circulation Γ.

Every smooth lift differs from R₀ by an exact form on all of
three-space. On the circle of arbitrary radius ρ at z zero,
`A(∂φ)=4ρ²/(1+ρ²)²`. Dividing the absolute circulation by
the proper circumference gives

    ‖R‖∞ ≥ |Γ|/(2π L) · 4ρ/(1+ρ²)².

The derivative of the last factor is `4(1−3ρ²)/(1+ρ²)³`.
At `ρ=1/√3` the circulation is `3Γ/4` and the factor is
`3√3/4`. This argument uses no axial symmetry of R.

### 3. An attaining smooth lift

Take `R*=Γ [A−d(z/D)]/(2π)`. Expansion gives

    D² [A−d(z/D)] =
        4(x dy−y dx) + 6z(x dx+y dy) + (1−3ρ²+3z²) dz.

The squared norm in dimensionless coordinates is therefore

    (1+10ρ²+6z²+9r⁴)/D⁴ ≤ (1+9r²)/(1+r²)³ ≤ 27/16.

The last function peaks at `r²=1/3`; both inequalities
are equalities on the testing circle. Physical covector norms
restore `1/L`. The formula has no string or core singularity
and decays as `O(r⁻²)` at infinity, giving finite squared
norm integral. The curvature decays at least as `O(r⁻⁴)`
by stereographic conformality. The unshifted A has norm
`2/D` because the unit Hopf connection has unit norm on
the round three-sphere. Using it alone would overestimate
the necessary peak by a factor `8/(3√3)`.

### 4. Implications and limits

With other loads set to zero as a best-case control,
strictly positive compliance everywhere is feasible exactly for

    L > (3√3/4) |Γ|/(2π v_s),      v_s=√α c.

At equality the optimal control saturates on the testing
circle; any other lift must at least reach the limit.
No continuation or finite stress integral is inferred there.
For a spatially varying remaining speed allowance b, every
loop must satisfy `|∮R₀|≤∮ b ds`; other nonnegative PP
depletions cannot help. Under the [phase normalization](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
`|Γ|=2π r_c c`, taking that same quantum as **material**
curvature would require `L/r_c>(3√3/4)/√α`, about 15.2
at `α=1/137`. Even replacing it by `2π r_c v_s` requires
`L/r_c>3√3/4`. Neither replacement nor `L=r_c` is a
source deduction. The result tests precisely the missing
conversion from phase to material motion.

This field has zero sphere degree on every enclosing sphere
by extension, yet `|∫R*∧dR*|=Γ²`: on the unit spinor sphere
the integral of `A∧dA` has magnitude `2π·(4π/2)` by fibre
integration. The exact shift is smooth there (`z/D=Re Z₂/2`)
and does not change it. A single smooth global `λ dβ` would
give zero pointwise helicity and cannot realize this lift
for nonzero Γ. See the [earlier global-pair test](AMT-SCALE.md).
No argument here selects a shape, generates topology from rest,
or supplies reciprocal torque, propagation or stability. The
bound is for this specified curvature, not every Hopf texture.
Analytic deduction after `82afff2`.
