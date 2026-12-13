# Can small initial gradients keep the bath regular?

## Freeze CT4 · analytic only · after `f41155e3d84895a0cc9fae867ca2999ba03fff2d`

OURS. Test the continuation premise of [CT2](AST-CUBIC-TRAVEL.md)
and [CT3](AST-CUBIC-TRACK.md) for [bounded sine](AST-CUBIC.md),
both masses, `α=1/137`, any fixed finite positive proper R1 time,
flat η, light speed one, whole space, no drive. Predict smooth
compatible data with vanishing initial CT2 material norms and energy
error but unbounded sequence of later density gradients in vanishing
time. Test both zero initial field and an exact moving minimizing
profile on the initial slice. Require actual nonlinear solutions
through the test events, positive cone margins for material, full
scalar sourcing, and no alteration of relaxation. A linear example
alone is insufficient. Separate high Sobolev data and joint observer
boosts. No physical admission, launch or campaign.

## CT4 result · no uniform propagation, even for a short time

An incoming spherical sound shell can have arbitrarily small first
derivatives everywhere and still produce an arbitrarily large first
derivative near its focus. The shell and its travel time both shrink.
The strain stays small. This is **loss of a uniform estimate**, not
a singularity of any one solution.

Take as background the cold motionless bath with identity labels and
body metric, and either `U_*=0` or any fixed smooth [moving minimizing
cycle](AST-CHARGE-REVIEW.md) of binding charge q and velocity `|V|<1`.
These are exact backgrounds. Set both initial scalar data equal to
the background data. There are solutions on `[0,t_N]`, `t_N→0`, with

    ‖(δ,v,Z)(0)‖_{W^{1,∞}} + sup_t (‖∇Z‖₃ + ‖χ‖∞ + D_m) → 0,
    sup_t ‖(δ,v,Z)‖∞ → 0,        ‖∇δ(t_N)‖∞ → ∞.

Here v is material velocity and the norms and `D_m` are [CT2's](AST-CUBIC-TRAVEL.md#1-material-estimates-with-bounded-coupling).
In the zero case the total relative energy tends to zero. In the
cycle case the initial CT2 error `B₀` is just `D_m(0)→0`; the cycle
energy itself is not small. The pulse can focus inside the cycle.

### 1. Choose the gain before choosing the physical scale

In dimensionless coordinates `(r,y)` let `w=m+1` and
`c_L²=(1+4α/3)/w`. Pick a smooth radial real bump F supported in
the unit ball with `|∇ΔF(y₀)|=1` somewhere (normalize any nonzero
bump). Solve the ordinary three-dimensional wave equation **only
to specify data and a comparison solution**:

    f_rr=c_L² Δf,       f(N)=F,        f_r(N)=0,       ξ=∇f.

The unrelaxed principal material tangent is

    δ₁=−div ξ,     v₁=ξ_r,     Z₁=2 dev sym ∇ξ.

Indeed the label perturbation is `−ξ`, the body metric perturbation
is zero, and `w ξ_rr=∇div ξ+α div Z₁` by the [tangent balances](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient).
Thus this is longitudinal with the instantaneous shear stiffness
included. At the test event `|∇δ₁(N,y₀)|=1`, `∂rδ₁(N,y₀)=0`.
At r zero the three profiles and their first derivatives are
`O(1/N)` uniformly. In fact, with `R=|y|`, `g(R)=R F(|R|)` extended
oddly, the radial formula is

    R f(r,R)=[g(R+c_L(N−r))+g(R−c_L(N−r))]/2.

Initially the support is `|R−c_L N|≤1`; each fixed derivative of
the numerator stays bounded there. Smooth radial continuation at
the origin follows from oddness, not a denominator offset.

### 2. Realize it in the exact equations

Fix N large but finite. Set `t=h r`, `x=h y`, `b=h√N`, and prescribe
on the initial slice the labels and their lab rates

    labels=x−hb ξ(0,y),       ∂t labels=−b ξ_r(0,y),
    γ=I,                      χ=0.

Velocity follows from label advection, `v=−P⁻¹∂t labels` with
`P=∇x labels`. This gives compatible invertible data for small h;
no independent density or shear is imposed. The perturbation is
compact and has zero net label excess by the change of variables.

For each fixed N, as `h↓0`, on the entire scaled slab one has

    (δ,v,Z)/b → (δ₁,v₁,Z₁)    in C¹ in (r,y).

Here is the local Cauchy argument behind this limit. Use first-order
variables P, label rate, local determinant-one coordinates for γ,
χ, U and its **physical** first derivatives. Subtract the exact
background and divide all differences by b, writing the result W.
In evolution form `A_t + B^i(A) ∂i A = S(A)` for the unscaled
state A, the scaled difference satisfies (sum over i)

    W_r + B^i(A_*+bW) ∂yi W
      = h [ S(A_*+bW)−S(A_*)
           −(B^i(A_*+bW)−B^i(A_*)) ∂xi A_* ] / b.

Background quantities are evaluated at `(hr,hy)`. The divided
differences are smooth by the integral Taylor formula. In particular
the rate term is of size `h/τ` in the scaled tangent, not a change
of the physical τ. The exact [R1](SC1-RELAX.md) metric and heat
equations remain active, with nonnegative production. Likewise
`H_U=(δ³ cos φ/3, δ⁴ cos ψ/4)` is retained with the opposite
four-force in the material balance. **Zero field is not invariant
under compression.** Only the limiting field difference vanishes.

For clarity on well-posedness, use the [label reduction and transport
columns](AST-CHARGE-MECH-EXIT.md#L158) near rest. In its spatial
null-Lagrangian calculation replace `1+φ` by 1 since `H_ss(1,U)=0`.
The corrected spatial quadratic form is then
`[α|D|²+(1+α/3)(tr D)²]/2` for label-gradient variation D, and
the rate Hessian of the Lagrangian is `wI`. Both stay positive.
At the memory/heat transport speed the longitudinal-gradient
compatibility ansatz in that reduction solves against an acoustic
matrix with rest eigenvalues α and `1+4α/3`, bounded away from
zero. Thus the smooth directional symmetrizer persists, including
at coincident transverse speeds; the canonical wave block is separate.
Compatibility propagates by the gradient equations. The rest
principal matrices are constant even on the moving background:
H and its first two density derivatives vanish there, and field
gradients enter as state variables in lower order terms.

More explicitly, take an integer `k≥6`. On a fixed scaled `H^k`
ball for W, the source on the right is `O_N(h)` in `H^k` and
`B−B(rest)` is `O_N(b)` there by smooth composition (background
derivatives are uniformly bounded, no global scaled background
L² bound needed). The linear limit has the same initial W, zero
field and memory differences, and the smooth elastic wave above.
Subtract it: the additional forcing is the matrix difference times
the known smooth wave gradient, `O_N(b)` in `H^k`. The standard
smooth microlocally symmetrizable hyperbolic energy estimate gives
an `H^k` error `≤C_N(h+b)` on the bootstrap interval: coefficients,
their first time derivatives in sup norm and symmetrizer bounds
are uniform there, and the commutator bound uses `H^k` and first
derivatives in sup norm. Choose the ball larger than the maximum
linear norm by one, then h small enough to close by continuation
through N. Higher smoothness persists, and the equation gives the
time derivative convergence. Smooth reconstruction at rest gives
the stated limit. No estimate uniform as `N→∞` was used.

### 3. Return to lab gradients

For each N choose h small enough for scaled normalized C¹ error
below `1/N`, `hN<1/N`, and the following small-norm conditions.
At fixed N, material amplitudes are `O_N(b)`, their L² norms
`O_N(b h^{3/2})`, and `‖∇x Z‖₃=O_N(b)` by scaling and Sobolev
embedding. Heat has sup norm `O_N(b)` and integral `O_N(h³ b²)`
or smaller by integrating the quadratic production over `hN`
using the scaled L² bounds. Thus all the desired vanishing quantities
other than initial Lipschitz size can be made below `1/N`. Now

    initial spatial gradients ≤ (b/h) C/N = C/√N,
    |∇x δ(hN,h y₀)| ≥ (b/h)(1−1/N) = √N (1−1/N).

This proves the claim with `t_N=hN`. For every fixed small CT2
threshold the hypotheses therefore exit by continuity, even though
there is a smooth solution through the focus. The comparison after
that exit uses local Cauchy theory, not CT2 beyond its domain.

### 4. Scope and controls

* The [bounded all-direction cone margins](AST-CUBIC.md#all-directions-including-anisotropic-material)
  hold throughout: proper density near one, shape near identity,
  timelike motion, nonnegative heat, sublight material waves, light
  scalar fronts. The comparison shell starts at radius `c_L hN`
  up to h, inside the light travel distance for large N. No
  instantaneous projection or physical time reversal is used.
* In a fixed joint Lorentz boost transform the whole solution and
  the initial hypersurface. The proper density four-gradient at the
  event has invariant squared norm `N(1+O(1/N))` in signature
  `−+++`, so no such observer removes the large spatial gradient.
  Small initial derivatives refer to the mapped data surface, not
  a newly chosen simultaneous boosted slice. V above instead moves
  only the cycle relative to the bath.
* Small high Sobolev perturbations of the full first-order state
  give a different local theorem: the same Cauchy estimate on a
  fixed physical interval around the smooth background controls
  first derivatives for sufficiently small `H^k` error. Here even
  the initial label-gradient perturbation has second derivative
  L² norm `b h^(−1/2) ‖∇³ξ(0)‖₂`; higher orders cost further
  powers of `1/h`. In particular the third derivative norm diverges
  (`‖∇⁴ξ(0)‖₂` stays bounded below by the radial shell formula).
  No global high-regularity conclusion follows either way.

CT4 blocks deriving CT2's uniform Lipschitz premise from the stated
initial controls. It does not disprove orbital stability or tracking
by another argument, predict shock formation, or produce a cycle
from rest. Analytic deduction after freeze `3d66f33`.
