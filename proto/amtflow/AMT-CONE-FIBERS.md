# Does one-sided regularity along almost every bath line suffice?

## Freeze AT267

Use [AT266](AMT-CONE-TILTS.md) at density points
of the exposed set. Test zero launch propagation at
unit speed assuming only local integrability and
right essential limits of q at first support along
almost every vertical fiber. Try a local quadratic
cap with convex spatial correction on arbitrarily
dense bad fibers of small volume. Require quantitative
height, slope and Hessian signs, justification for
nonsmooth tests against merely L¹ currents, and
precise residual failure conditions. Analytic only.

## Result · an incursion requires repeated full-range swings on individual fibers

Use the [AT146 flat PP current and launch traces](AMT-CONE-HOLE.md)
with only local integrability. If positive spacetime
energy enters the strict inner cone, then at almost
every y in the positive-volume contact set E of
[AT266](AMT-CONE-TILTS.md), with a the earliest
support time,

    ess liminf_{u↓0} q(a(y)+u,y) = 0,
    ess limsup_{u↓0} q(a(y)+u,y) = 1.

The second assertion follows from AT266's lower
limit of the mean of `e=P_c(1−q)`. The first is
stronger than unbounded pressure in every spacetime
neighborhood. In particular a right essential limit
on almost every such fiber suffices for the full
open cold light domain. Even finite vertical total
variation locally through arrival on almost every
fiber suffices, without an integrated variation bound.

### 1. Localize where most fibers have a common finite bound

If the first assertion fails on positive volume,
there is a positive-volume measurable subset A of E
on which `q≥η>0` almost everywhere on each interval
`a(x)<t<a(x)+τ`, for fixed positive η and τ.
Use countable thresholds and Fubini; a is measurable,
and E has uniform slack below the slab end.
Choose a density point y belonging to A. With the
tilt l exposing y put `G=F_l−H(l)` as in AT266.
Then `G≤a` everywhere and `G(y)=a(y)`. For a small
spatial ball of radius r about y use the base graph

    U(x)=G(x)−|x−y|²+r²/4.

Here and below work in fixed dimensionless bath
units. Its Hessian norm is bounded by a fixed M,
and for small r its gradient has a fixed sublight
margin. It is below a by at least `r²/4` on
`|x−y|≥3r/4` inside the ball. Its height above a
never exceeds `r²/4<τ`. The cylinder remains inside
the spatial launch patch and U below the upper end.

### 2. Pay curvature only on the bad fibers

Use the classical Aleksandrov Dirichlet theorem
for Monge–Ampère on a ball: for a finite nonnegative
measure there is a continuous convex solution with
zero boundary data and that subgradient-image
measure. Use the density

    det Hess ψ = L³ 1_{Ball(y,r) \ A}

in this measure sense. The absolutely continuous
density is the determinant of the almost-everywhere
second differential of ψ (Aleksandrov's theorem).
In particular the ordinary Hessian density is
positive semidefinite and has trace at least `3L`
almost everywhere outside A. No assertion of
bounded second derivatives is needed.

For clarity the height bound follows directly:
if the minimum is `−m`, every slope of magnitude
less than `m/(2r)` supports ψ at some interior
point by minimizing after subtracting that linear
function. Thus

    −C r L |Ball(y,r) \ A|^(1/3) ≤ ψ ≤ 0.

On the ball of radius `7r/8` all subgradients
have magnitude at most `8 sup|ψ|/r` by convexity.
For fixed L the height is `o(r²)` and these slopes
are `o(r)` by density. Choose L first, as follows.

Write `μ=ρ+p`, `w=u_sp/u⁰`. On loaded points
the exact [normalized spatial stress](AMT-CONE-CURVATURE.md)
is

    S_sp/μ=w⊗w+(1−|w|²) Id/(1+q).

It has trace at most three. All test gradients
v below can be kept in `|v|≤1−b` for a fixed
`b>0` by taking r small. When `|w−v|<b/2` the
spatial matrix dominates `c Id` with
`c=[1−(1−b/2)²]/2`. Fix `3cL>3M+1`, then r so
small that the slope margins hold and `sup|ψ|<r²/8`.
At almost every bad x, in this velocity range,

    S_sp : Hess(U+ψ) ≥ μ(3cL−3M)>0.

For `f=U+ψ−t`, wherever loaded and `f>0` on A,
we have `q≥η` almost everywhere by the height
bound and definition of arrival. There, or when
`|w−v|≥b/2`, the [normal estimate](AMT-CONE-CONCENTRATION.md)
gives `S(df,df)≥c₁ μ` for fixed `c₁>0`, with
`v=∇(U+ψ)`. Everywhere the curvature costs at
worst `−3M μ`. Thus for one sufficiently large
integer k at least three,

    (k−1) S(df,df) + f S_sp : Hess(U+ψ) > 0

almost everywhere loaded in the active region.
Here f is bounded above and all Hessians in this
inequality are the ordinary densities.

### 3. Pass from smooth tests in the correct direction

Mollify ψ spatially with a nonnegative smooth
kernel supported within distance less than `r/16`,
using only `|x−y|<13r/16`. Use the gradient of
`χ(x) (U+ψ_m−t)₊^k` in the exact launch identity,
with χ smooth between zero and one, equal to one
through radius `3r/4` and supported inside `13r/16`.
The collar terms vanish on support because `ψ_m≤0`.
The initial pairings vanish by cold energy and
zero momentum divergence. The skew cancels on the
whole Hessian. This gives zero integral for the
smooth version of the displayed expression times
`χ k f₊^(k−2)` (using the mollified f throughout).

The distributional Hessian of a convex function
is a positive matrix measure. Its mollifications
are positive and converge almost everywhere to the
Lebesgue density by differentiation of measures;
gradients converge almost everywhere too. Hence
all integrands are bounded **below** by `−C μ`
independently of smoothing, using spatial positivity
and `S(df,df)≥0`. Fatou gives integral at most
zero for the limiting density. This avoids pairing
any singular Hessian with a merely integrable
current. Strict positivity forces zero energy
throughout the open active core, impossible since
`f(a(y),y)>r²/8` at a support point, including
when that point is on the launch plane.

This proves the first assertion; the [slice argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
then applies under the stated fiber regularity.
All fibers refer to the same launch apparatus
carried under boosts. The elliptic construction
changes only a test function. It supplies neither
physical evolution nor a pressure regularization.
The argument still permits arbitrarily brief
excursions toward q zero on almost every exposed
fiber. Analytic deduction after `5d225d3`.
