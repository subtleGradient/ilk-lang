# Can every loop pass and the material lift still fail?

## Freeze AT294

Remove [AT293's round shape](AMT-DIRECTOR-CAP.md). For
smooth closed compact spatial curvature on a whole flat
rest slice and smooth positive remaining shear allowance
constant outside a ball, test whether normalized
circulation over **all** closed paths gives the exact
infimum of peak utilization over smooth finite-square-norm
primitives. Separate strict feasibility from endpoint
attainment, and a static test from causal phase dynamics.
Check topology, vanishing margin and chart dependence.
Analytic only, same PROPOSED identification.

## Result · one number from curvature decides strict feasibility

On the specified slice let Ω be the prescribed two-form,
and use the [PP ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L150)
with all other loads given. The remaining speed b is

    b²=α c² [1−(v₀²+v_parallel²)/c²] − |V|²,
    q=α_s²=(b²−|R|²)/(α c²).

Take `0<b_min≤b≤b_max` as a hypothesis on these data,
not a numerical floor. Define

    m = sup_C |∫_Σ Ω| / ∮_C b ds,       ∂Σ=C.

Use nonconstant closed piecewise smooth paths and oriented
spanning chains with multiplicity. Then

    m = inf_{smooth dR=Ω, R∈L²} sup_x |R|/b.

**A smooth lift with q positive everywhere exists iff m<1.**
If it exists it can be chosen compactly supported. This is
for an unrestricted compensated velocity as in [AT293](AMT-DIRECTOR-CAP.md),
not a guarantee for bare orthogonal Clebsch charts. All
objects are spatial relative to one fixed unit timelike
axis; b is a rest speed and ds a proper spatial length.
The test is invariant under a joint Lorentz transformation
of the data, hyperplane and observer. No simultaneity
convention for rotating nonintegrable axes is assumed.

### 1. Necessity, including nonuniformly strict candidates

There is a smooth compact primitive A: first take a global
primitive by the Poincaré homotopy on three-space. Outside
a large ball it is exact since the exterior is simply
connected. Subtract the differential of that exterior
potential times a smooth cutoff equal to one far out
and zero near the ball. Thus m is finite, flux is
independent of the chain, and Stokes gives the lower bound.

Even if a continuous smooth lift R obeys `|R|<b` with
no prescribed uniform slack at infinity, m is strictly
below one. On a closed ball containing the support of A,
write `k=max |R|/b<1` and `K=sup |A|/b`. If fraction f
of a loop's weighted length lies in the ball, its ratio
is at most **both** `K f` (use A) and `1−(1−k)f`
(use R). Their minimum has maximum strictly below one
on `[0,1]`. In particular a supremum of one suffices
to reject strict feasibility even absent a maximizing loop.

### 2. Construct the bounded lift first

Fix an origin o and define a real potential by directed
path cost

    ψ(x)=inf_{o→x} ∫ (m b ds − A).

Every closed path has nonnegative cost, so a fixed
return path bounds the infimum from below. A straight
path bounds it above. Appending either orientation of a
short segment gives

    |ψ(y)−ψ(x)+∫_[x,y] A| ≤ m ∫_[x,y] b ds.

Thus ψ is globally Lipschitz and `|A+dψ|≤m b` almost
everywhere by differentiability almost everywhere. This
also applies to `m=0`, when Stokes forces Ω zero.

For positive m choose a ball of radius H about o outside
which A vanishes and b is the constant `b_out`. On its
exterior clip **the auxiliary potential in this existence
proof only** to the interval

    [−g(r),g(r)],      g(r)=max(0,M−m b_out (r−H)),

where M exceeds its maximum absolute boundary value.
Equivalently use the median of `−g,ψ,g`. The resulting
function agrees on the boundary, vanishes far out, and
has exterior gradient at most `m b_out` almost everywhere:
each branch has that bound, and equal branches have equal
gradients almost everywhere on their coincidence set.
This constructs a compact Lipschitz potential; it changes
no prescribed curvature or allowance and is not a repair
of any evolved state.

### 3. Restore smoothness without changing the prescribed curvature

Convolve the compact potential with a smooth probability
kernel supported in radius ε, forming `R_ε=A+dψ_ε`.
Convolving R alone would change Ω. Instead

    |R_ε| ≤ m b + ε(m ‖∇b‖∞+‖∇A‖∞).

This follows by adding back `A−A*kernel` and estimating
the averaged b by the mean value theorem. Thus for any
`λ>m` one can achieve `|R_ε|≤λ b` by taking the error
at most `(λ−m)b_min`. This proves the infimum claim,
and for `m<λ<1` even gives
`q≥(1−λ²)b_min²/(α c²)`. At m itself the proof only
guarantees a bounded measurable velocity with distributional
curl Ω, not a smooth minimizer in general.

### 4. Strict loop-by-loop inequalities can miss saturation

In length and speed units with b one, take an embedded
torus and the smooth tangent vector obtained by normalizing
`∂θ+√2 ∂φ` in its two periodic coordinates. Extend as
a unit vector in a tubular neighborhood using the nearest
point, multiplying by a smooth compact bump of signed
normal distance, equal to one only at zero and between
zero and one elsewhere in its interior. Let A be its
Euclidean dual and Ω=dA. Equality for a closed path would
require it to stay on the torus and follow this vector
up to reparametrization and overall sign. The irrational
slope has no such closed orbit. Yet long unit-speed
segments followed by a straight return of bounded length
have ratios tending to one. This is a general closed-form
test, not an assertion that this particular Ω is a
sphere pullback.

If a puncture permits nonzero flux through a closed
surface, no global primitive exists there; on a multiply
connected domain one must also specify allowed periods.
If b vanishes anywhere, strictly positive q is already
impossible there. No assertion about saturation dynamics
or nonnegative feasibility at vanishing b is needed.
The construction uses whole-slice data. Turning it into
an instantaneous physical projection would bypass causal
evolution and reciprocal work. Only a mathematical
existence test has been supplied. Deduction after `694a272`.
