# Can an exactly sonic texture have a quiet transverse half-space?

## Freeze AT208

At the missing speed in [AT207](AMT-NULL-PHASE-TAIL.md)
test the exceptional pressure's exact sonic cancellation,
first-order constrained field estimates and a common
transverse spatial weight. Do not assume a bound on
longitudinal derivatives by transverse ones. Seek an
exclusion of compact smooth profiles with full exchange
and no small total norm. Analytic only.

## Result · compact rigid profiles also fail at exact sound

At `V=c=1/√3` a smooth finite-work rigid solution
in the regular [AT193 comparison](AMT-NULL-PHASE.md)
with bounded first derivatives of gradients and field
entries cannot vanish on a transverse half-space unless
trivial. Here vanishing refers to gradients relative to
the bath and the two-form. No small total energy or
bound on the longitudinal size is needed. Combined
with [AT207](AMT-NULL-PHASE-TAIL.md) this covers every
strictly sublight speed for smooth compact perturbations.

### 1. Only the transverse clock rows are needed

Write the clocks `t+ψ_i(x−ct,y,z)` and let h denote
one longitudinal gradient and w its two transverse
entries. Set

    B=√(3−2Y_i)=√((1+2c h)²+2|w|²).

The proper-rate bounds give `√0.8<B<√1.2`.
Both h and w are bounded by the upper bound for B.
The pure clock reduced longitudinal and transverse
currents, with spatial divergence in moving coordinates,
are exactly

    −c(1+2c h)/B,       −w/B.

In particular the longitudinal derivative of the first
is bounded by `C |w|`: differentiating the quotient
leaves `2|w|² ∂x(1+2c h)−2(1+2c h) w·∂x w`
over `B³`. The correction to the transverse divergence
beyond `−div⊥ w/B` also has an explicit factor w.
No division by `1+2c h` or estimate of a longitudinal
derivative by transverse derivatives is involved.

Write W for the array of the three w's in this proof.
The reciprocal clock sources contain F and the optical
axis current correction has at least six field factors
before differentiation. All chart factors are bounded:
the rate and h bounds control the first-clock boost,
and the rest field energy bound then controls laboratory
entries. On this smooth profile the equations imply

    |div⊥ w_i| ≤ C (|W|+|F|),     curl⊥ w_i=0.

Likewise every component of `dφ∧dχ∧dσ` contains a
transverse gradient, since dt and dx span only two
directions. The nonlinear field effort beyond Maxwell
is cubic in F, leaving a field factor upon differentiation.
Thus ordinary flat Maxwell divergence has residual
bounded by `C(|W|+|F|)` and closure is exact. Constants
may depend on the given profile's first derivative
bounds. The argument is not a truncation of the law.

### 2. A first-order spatial estimate

Pass to the inertial frame moving at c along x, carrying
the exterior bath with it. This is a joint boost for
the field equations, not a change of material state.
The fields are stationary in these coordinates; the
longitudinal profile coordinate is rescaled by a
constant, y,z unchanged. Ordinary Maxwell divergence
and closure now give the three-dimensional spatial
divergence and curl of both transformed fields bounded
by `C(|W|+|F|)`. Field norms are equivalent under this
fixed boost. The clock estimates of §1 still use the
two transverse derivatives alone.

For a Euclidean one-form u in either space, put
`𝒟=d_space+d_space*` on the full exterior algebra.
Its output on u consists of the divergence up to sign
and the exterior curl. Write `𝒟=Σ C_j ∂j` with
`C_j=dx_j∧−ι_j`; these are skew-adjoint orthogonal
matrices anticommuting for distinct directions. Multiply
by `−C_y` to write the operator as `∂y+L`, with L
self-adjoint in the remaining coordinates since each
coefficient `−C_y C_j` is skew. For the two-dimensional
rows integrate also over the unused longitudinal parameter.

For `φ(y)=y²/2` and `v=exp(τφ)u`, the squared weighted
operator norm is exactly

    ‖∂y v‖₂² + ‖(L−τ y)v‖₂² + τ ‖v‖₂².

The cross term follows by integration by parts; L is
independent of y. This proves a `√τ` estimate on u
itself, without differentiating the gauge source or
paying for any uncontrolled x derivative of w.

### 3. Remove the edge

Orient y so the solution is quiet for `y≥b`. Translate
the weight origin to `l−1`, with `l+1<b`, so the
weight increases on `y≥l`. Multiply all the first-order
unknowns by a common cutoff rising from zero to one
on `[l,l+1]`. Apply §2 to each. The unknowns are L²
by [AT193's work bound](AMT-NULL-PHASE.md#2-bound-the-metric-dependent-work-even-with-large-common-boosts);
ordinary compact cutoffs in the other variables pass
to the limit at fixed τ by these L² tails and the
divergence and curl inequalities. The right hand side
is at most a constant times the weighted cutoff norm
plus `C_l exp(τφ(l+1))` from the transition strip.
For large τ absorb the first term. On each slab
strictly above `l+1` the weight ratio then forces
W and F to vanish as τ tends to infinity. Taking l
arbitrarily negative removes them everywhere.

Compatibility makes each remaining h independent of
y,z, hence zero by square integrability. This last
step excludes the infinite planar sound waves from
the conclusion. There is no spatial inversion used as
time evolution. The result leaves tails without a
quiet edge, oscillating interiors and nonrigid motion
open. Analytic deduction after `54c4710`.
