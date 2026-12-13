# How singular must an exposed flat PP front be?

## Freeze AT145

For a finite time slab of compact energy support use the
[AT3](AMT-EMPTY-BALL.md) symmetric double divergence. Cut
an exposed front by a spatial plane with quadratic time
penalty. Derive an exact layer identity and test an integral
growth criterion on the inverse normal stiffness. Include
unbounded rapidity, q approaching zero, and the case of
bounded laboratory energy density. No global future or
smooth support surface assumed. Analytic only.

## Result · an integrable inverse normal stiffness cannot end a pulse

On any compactly supported nonzero slab of flat PP energy,
each of the exposed caps below requires a nonintegrable
loss of normal stiffness. In particular if the laboratory
energy density is bounded, a uniform boost bound of order
`distance^(−α)` with `α<1/4` is impossible there, even
without a positive lower bound on q. The distance is a
defining coordinate for the **test cap**, not distance
to a presumed smooth material interface.

### 1. Choose a cap on a finite slab

Use only `∂μ∂ν S^μν=0` and the [AT2 flat constitutive form](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
with locally integrable S and timelike material velocity.
Suppose on a bounded open time interval the energy density
ρ vanishes outside a common spatial ball and is nonzero on
a set of positive spacetime measure. Choose an interior
support event at time t₀ and any unit spatial n. Put

    f=n·x−K(t−t₀)²,     K>0,     H=ess sup_{ρ>0} f.

Take K sufficiently large that for some `d₀>0` the loaded
part of `f>H−d₀` is separated from both time ends. This
is possible since the ball is bounded and H is at least
the value at the support event. The smooth coordinate
`d=H−f` has unit spatial gradient magnitude. The level
d zero has zero spacetime volume. On the unloaded region
S vanishes; no support condition on a pure skew extension
is needed.

### 2. Exact layer balance

Write `ξ=df`, `N=S(ξ,ξ)` and for `0<h<d₀` put

    M(h)=∫_{d<h} ρ dx dt,      W(h)=∫_{d<h} N dx dt.

All integrals here are restricted to the slab. The two
functions are absolutely continuous locally through h zero,
by using d in place of `n·x` with unit Jacobian. Both
vanish at zero, while `M(h)>0` at every positive h by
essential supremum. Then

    W′(h)=2K M(h)         for almost every h.

Indeed test with `(h−d)₊` smoothed in h against any smooth
compact test in `(0,d₀)`. The ramp Hessian is
`δ(h−d) ξ⊗ξ − 2K 1_{d<h} dt⊗dt`. Spatial and temporal
cutoffs can be placed where S vanishes or the ramp and
its derivatives vanish. Fubini gives the formula without
assuming a surface trace at any chosen h.

Consequently any positive measurable majorant B with

    ρ ≤ B(d) N       on loaded points of the cap

must satisfy `∫₀^h B(s) ds=∞` for every small positive h.
Otherwise `M′≤2K B M` and Gronwall from zero forces zero
mass in the cap. Equivalently, wherever `M′>0`, the
inverse of the ρ-weighted layer mean of `N/ρ` is exactly
`M′/(2K M)`. Its integral diverges at zero since `log M`
does. This is stronger than merely requiring a bad point
on some level. No division on an unloaded layer is needed.

### 3. Translate into physical state restrictions

Minimize the contraction over the temporal component of
ξ while keeping the spatial unit n. Completing the square
in the laboratory frame gives

    N ≥ nᵀ(S_sp−m⊗m/ρ)n ≥ p e/ρ.

The two transverse eigenvalues are p and the longitudinal
one is `p+(ρ−e)−(ρ+p)(ρ−e)/ρ=pe/ρ`, using AT2.
At zero drift all three are p. Thus the layer test applies
with any upper envelope of

    ρ²/(p e) = [(1+q)γ²−1]²/q

on loaded points. For `q≥1/2` this is at most `8γ⁴`.
For `q<1/2`, `e>P_c/2`, `p≥e`, so it is at most
`4(ρ/P_c)²`. In particular no combination of

    γ ≤ C₁ d^(−α)  on q≥1/2,     α<1/4,
    ρ/P_c ≤ C₂ d^(−β) on q<1/2,  β<1/2

is possible on an entire sufficiently thin loaded cap.
The constants refer to fixed units. More generally one
can test any integrable upper envelope, including logarithmic
improvements at a power endpoint. Equality of a power
with the threshold does not establish existence. For
example, with bounded ρ an escape must involve arbitrarily
large γ on the high-q branch; there `ρ≥e γ²` forces
`1−q` to approach zero along such a sequence.

### 4. Scope

This strengthens the [bounded-coefficient empty-ball test](AMT-EMPTY-BALL.md)
for compact slabs, with no need for the future limits of
[AT143](AMT-CONE-PLANES.md). The result does not prove a
pointwise lower growth rate on every trajectory, a sharp
threshold, or a law at a singular interface. Surface
storage outside the locally integrable constitutive current,
an additional force or a different connection changes the
identity. The normal includes its temporal part in the
chosen inertial chart; the Schur bound works for every
such part, without treating a moving front as stationary.
No material speed equal to light was admitted. Analytic
deduction after `a92e9f3`.
