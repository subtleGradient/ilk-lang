# Can degeneracy rescue an emitter with unchanged zero-field mechanics?

## Freeze AT223

Combine [AT221](AMT-NULL-DERIVATIVE-BOOST.md) and
[AT222](AMT-NULL-HESSIAN.md) for a general scalar
Hessian. Allow third derivatives in the gauge equation.
Require positive electric kinetics on nearby cuts and
one physical clock pair. Determine the exact scalar
acceleration cost of a nonboundary source and whether
it can vanish for a separately regular first- or
second-order scalar theory. Check mixed spatial
derivatives, Gauss and the scope of any converse.
Analytic only.

## Result · an unchanged scalar sector forces a boundary even without manifest order

Allow arbitrary smooth `L(p,S,F)` in the local
[AT222 setting](AMT-NULL-HESSIAN.md), with a regular
positive electric Hessian. Require the ordinary two
gauge pairs and at most one clock pair on an open
jet neighborhood on every nearby spacelike slice.
If `L(p,S,0)` separately gives a scalar equation
of at most second order, then the coupling linear
in F is a boundary. The order of the **coupled**
equations has not been assumed.

### 1. A directional price at every zero-field jet

In an inertial chart with future time direction and
unit time covector n (sign unimportant), call the
coordinate acceleration `r=φ_tt`. At fixed other
Hessian entries variation of r is `δS=δr n⊗n`.
Let `E_i=−F₀ᵢ`, and define at F zero

    A=L_EE,    b=L_Er,    a=L_rr.

All three are evaluated on the same p,S in this
chart. The velocity Hessian in electric entries
and r has determinant `det(A)(a−bᵀ A⁻¹ b)`.
The [AT221 count](AMT-NULL-DERIVATIVE-BOOST.md#1-which-degeneracy-is-necessary)
applies with the full Hessian: introduce `q=φ_t`
using a multiplier, take `S_ti=∂i q`, `S_ij=∂ij φ`.
These spatial derivatives introduce no derivatives
of the velocities `q_t,E` in the momentum map.
Gauss constrains the divergence of the independent
gauge momenta; it removes neither the independent
scalar momentum nor the extra pair if this determinant
is nonzero. Hence a necessary equality is

    a=bᵀ A⁻¹ b,       |b|²/λ_max(A) ≤ a ≤ |b|²/λ_min(A).

This is an exact local relation, not an assertion of
positive full higher derivative energy. Degeneracy
alone says nothing about secondary constraints or
the physical propagation cone.

### 2. From the scalar equation to the full gauge symbol

Write `L_s(p,S)=L(p,S,0)`. The scalar Euler expression
contains `∂μ∂ν(∂L_s/∂S_μν)−∂μ(∂L_s/∂p_μ)`.
Its coefficient of the pure fourth time derivative
is a. No mixed derivative term contributes to that
coefficient on an unconstrained scalar jet. Thus a
separately second-order law has a zero on every such
cut, even if its density contains Hessian minors.
The same necessity holds for an isolated single
scalar with a nonsingular ordinary one-pair evolution
and no other constraints, by the velocity count
alone. The matched first-gradient pressure is a
special case.

Positive A now forces b zero. To see what that means
for the possible source, define the two-form B by
`δ_F L d⁴x=δF∧B` at F zero. Varying E at fixed
magnetic field tests all forms `n∧v`. Therefore b
zero is precisely

    n∧D_S B[n⊗n]=0.

Indeed its pairing with every spatial v by exterior
product vanishes, and the missing temporal test
vanishes identically. This conclusion is tensorial
at the **fixed physical jet**. Nearby timelike
covectors suffice: rescale by homogeneity and the
cubic polynomial identity extends from an open cone
to all real k. It is exactly the hypothesis used in
[AT222 §1](AMT-NULL-HESSIAN.md#1-a-differential-identity-on-hessian-space).
Consequently `B=h(Y)dY∧p` and `F∧B` is exact.
There is no independent mechanical onset from F
zero on a unique smooth history.

Conversely a nonboundary coupling requires at some
jet and cut a strictly positive fourth-derivative
coefficient in the scalar equation with F held at
zero. Its magnitude is fixed by the directional
price above. This is stronger than merely requiring
the action to mention S. It does **not** prove that
the full coupled system has a ghost: holding F at
zero can violate its equations, and the missing
scalar constraint may rely on gauge response.

### 3. Control and scope

For the [completed shift](AMT-NULL-DERIVATIVE.md)
the electric argument varies with r by a vector d
while the magnetic argument stays fixed. The chain
rule gives `b=A d`, `a=dᵀ A d`, precisely saturating
the necessary price on tilted slices. At F zero its
scalar density really contains the square of the
shift. The full law still has no new radiative sector.
This control separates necessity from sufficiency.

The conclusion excludes keeping an independently
ordinary scalar action while activating skew by
degenerate mixing of the stated kind. It does not
exclude compensating pure-Hessian terms, explicit
derivatives of F, extra directions or independent
geometric fields. The statements use the same event
on jointly boosted cuts, not a drift approximation.
Analytic deduction after `001ee49`.
