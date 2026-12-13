# Does steepening survive at coincident exterior clock rates?

## Freeze AT233

Use [AT232](AMT-NULL-TWO-STEEP.md) with both exterior
rates one. Resolve the repeated outgoing characteristic
without taking a limit of the simple-root proof.
Construct or exclude a smooth simple curve through
rest, quantify speed and metric steepening, check
that opposite-end phase offsets are not essential,
and distinguish a reverse wave from an autonomous
flat-slice rate release. Analytic only.

## Result · the differential branch steepens at the uniform exterior

At the coincident unit rates the repeated sound speed
splits along a smooth exact simple curve. The common
branch remains exceptional. The differential branch
slows at second amplitude order and gives finite
gradient failure with zero net integrated gradients
possible for **both** clocks. The two gradients are
opposite only to leading order; imposing exact opposition
as a constraint would not establish this result.

### 1. Remove the double root without dividing by a speed gap

Use the [AT232 longitudinal pencil](AMT-NULL-TWO-STEEP.md#2-follow-the-actual-characteristic)
at `s₁=s₂=1`, with `c=1/√3`. For a prospective right
simple curve put

    g₂=w,    g₁=w b,      a_i=1−c g_i+w³ z_i,
    λ=c+w² μ,             u=(v,1).

Here u is the characteristic gradient direction,
not the material axis. Divide the pencil by `w²`.
Its entries extend analytically near w zero: for
each clock `B_i(c)=0` along `a_i=1−c g_i` exactly,
and the perturbations of rate and speed are divisible
by `w³` and `w²`. Also `J=w(1−b)+O(w⁴)` in these
coordinates. At w zero the divided pencil is

    (2μ/c) Id + 3h⁴(1−b)² [ 1,−1; −1,1 ].

Near `b=−1` the differential choice

    v=−1,     μ=−3c h⁴(1−b)²

is simple in the **divided** equations. The Jacobian
of the two rows applied to `(v,1)` in v,μ is invertible:
the v column is a nonzero common direction and the μ
column a nonzero differential direction. The implicit
function theorem yields analytic v,μ in `w,b,z₁,z₂`
at this branch. At w zero their displayed values
hold independently of z.

### 2. Integrate the singular parameter equations

The necessary tangent equations `g_i′=u_i`,
`a_i′=−λ u_i` now become

    w b′=v−b,       w z₁′=−μ v−3z₁,
    w z₂′=−μ−3z₂.

Set `C=12 c h⁴>0`. The right sides vanish at
`w=0, b=−1, z₁=−C/3, z₂=C/3`. Their Jacobian
in these three unknowns is lower triangular with
diagonal `−1,−3,−3`: v is constant on the limiting
branch and μ there depends only on b. Thus the
singular initial point is solvable, not an arbitrary
assignment of integration constants.

For detail translate this equilibrium to y zero,
writing `w y′=A y+R(w,y)` with
`R=O(|w|+|y|²)` and `R_y(0,0)=0`. Solve

    y(w)=∫₀¹ t^(−A) R(tw,y(tw)) dt/t.

The matrix norm of `t^(−A)` is at most a constant
times t on `(0,1]` since the simple eigenvalue −1
is separated from the other two. The integral
therefore contracts a sufficiently small closed ball
of bounded holomorphic functions vanishing at zero
on a sufficiently small complex disk, using the
analytic extension of R and the small supremum of
`R_y`. Differentiation or the coefficient identity
gives the differential equation, and reality follows
by uniqueness. This constructs an analytic curve on
both sides of rest. The construction is at fixed
nonzero h; the disk need not be uniform as h vanishes.

### 3. Exact breakdown and controls

On the resulting curve

    λ=c−C w²+O(w³),      J=2w+O(w²),
    E=2h w+O(w²),        1−q=2 h⁴ w⁴+O(w⁵).

The expansions use the exact zero-displacement
inverse and `q²=1−E⁴/4`. Let `w(0,x)=ε f(x)`
with a smooth nonnegative bump and `A_f=max f f′>0`.
Then the [AT232 characteristic map](AMT-NULL-TWO-STEEP.md#3-observable-breakdown)
solves the original equations strictly before the first
crossing, with

    |1/T_break − 24 c h⁴ A_f ε²|
         ≤ M ε³ ‖f² f′‖∞,

where `M=sup |λ′(w)+2Cw|/w²` on the small real
interval with its continuous limiting value. The
electric and load gradients diverge at the crossing
since their derivatives on the analytic curve start
with `2h` and `8h⁴ w³`, and `f f′` stays positive
at the maximizing labels for small ε. The pressure,
drift, fields and loaded ray bounds stay regular up
to that event. A common perturbation `g₁=g₂=w`,
`a₁=a₂=1−cw` instead has J zero, zero field and an
exact translation at c, a distinct control.

To make both potentials equal at opposite infinities,
put the right-moving bump to the right of the origin
and its spatial reflection on the left. Reflect both
gradients and the electric component with a minus
sign, leaving rates unchanged. This is a symmetry
of the reduced law since J changes sign and V is
even. Each wave travels away from the other, with
an open exact rest region between; glue the smooth
solutions on that region. Integrated gradients cancel
for both clocks. The reconstructed potentials can
have a common exterior normalization on both ends.
The construction uses no time-dependent forcing.

This is still a prepared plane solution with nonzero
initial gradients and constrained electric profile.
It has infinite transverse extent. It is not evidence
of gradient failure from the specific compact release
of AT230. Times and velocities are in the uniform
exterior apparatus carried under joint boosts; no
post-crossing law is inferred. Analytic deduction
after `3f3519f`.
