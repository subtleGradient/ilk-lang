# How continuous is planar load prediction?

## Freeze · analytic only, after `1eb4521`

On the unit disk in the [AT15](AMT-PLANAR-RATES.md) class, fix a
compact subcone `|x|+t ≤ ρ < 1`, `t ≥ 0`, and positive α. Compare
the later load in sup norm against initial sup discrepancies of
`e,b,D,D_t,D_tt,D_ttt` on compatible pairs, with uniform finite
smoothness bounds. Test compactness including degenerate limits,
then seek an explicit modulus by continuing the harmonic geometry
from a possibly shrinking wedge patch. Keep the second-order
nonzero-wedge qualification separate. Do not assume a uniform
lower bound on hidden velocity or on chart quality. This extends
the question left by [AT16](AMT-RATE-STABILITY.md); it is neither
an audit of that sequence nor a physical evolution claim.

## Result · uniform continuity with a stretched-log bound

Let ε be the largest of the six sup discrepancies. Assume initial
`e,b` bounded in spatial `C⁶` by K and initial D bounded by K
for each solution. For sufficiently small `0 < ε < 1`,

    sup_{|x|+t ≤ ρ} |D₊−D₋| ≤ C exp(−c (log(1/ε))^(1/4)).

Constants depend only on K, α and ρ. The same estimate drops
`D_ttt` if one initial normal wedge has sup norm at least `κ>0`
on a fixed interior disk (constants then also depend on κ and
that disk). Merely requiring a nonzero wedge for each pair does
**not** give uniform continuity with two rates. Optimality and
Hölder continuity with three rates remain open.

Use the [AT15](AMT-PLANAR-RATES.md) inertial bath and leading η
cone, `α³D=|e|²+|r|²`, transforming the plane, bath and measuring
surface together. Under [admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md) this is a mathematical
estimate only, not a finite-amplitude error bound.

### Compactness including degenerate limits

The initial load bounds r. Since `div r=0`, `curl r=b`, one has
`Δr=J grad B` with B the normal wedge. Interior elliptic estimates
bound r in `C⁶` on smaller disks (use B bounded in `C^(5,1/2)`).
Initial `r_t=e`. Along any sequence with `ε→0`, both initial
wave pairs subconverge in `C⁵` on smaller disks. The wave formula
gives uniform convergence of r and e on the compact subcone; the
six initial observations pass to the limit by the equations.
The [AT15 proof](AMT-PLANAR-RATES-REVIEW.md) needs only these
classical derivatives and analyticity of the harmonic difference,
not limiting Clebsch charts. Every limiting contrast thus vanishes,
ruling out a fixed positive gap. With two rates the wedge margin
keeps the limit in the appropriate branch. This gives no rate.

### 1. Reduce to a static harmonic difference

Use successively smaller concentric disks with fixed positive
gaps, all larger than ρ and containing any prescribed wedge disk
strictly inside. Constants C,c may change. Write the mean velocity
as `J grad M`, choosing the time gauge so `M_tt=ΔM`. Now B denotes
the mean wedge `ΔM`. Decompose the initial half-difference as

    (r₊−r₋)/2 = J grad u + J grad w,
    Δw = (B₊−B₋)/2,    Δu = 0,

using zero Dirichlet data for w on an intermediate disk. The
remaining solenoidal curl-free part has the stated harmonic stream.
For some fixed `a>0`, `grad w` and the initial half-rate difference
are `O(ε^a)` in `C⁴`: interpolate e,b differences between sup and
`C⁶` to `C^(4,1/2)` and use the Poisson estimate. The harmonic
part stays static. The error and its first time derivative stay
`O(ε^a)` on smaller cones: the planar wave with data A,F is

    average_y [A(x+ty) + t y·grad A(x+ty) + t F(x+ty)]

with probability weight `dy/(2π sqrt(1−|y|²))` on the unit disk.
Initial error derivatives through time order four of r are also
small by `∂tt=Δ`, covering three derivatives of e.

Put `g=grad u`, `L=g·grad`. Thus `α³[D]/4=LM+O(ε^a)` on the
cone, and initially for `N=M(0), M_t(0)`,

    ||LN||_{C²} + ||LΔN||_∞ ≤ C ε^a.                         (1)

Decrease a if necessary: orders zero and one of the contrast
control `LN` in sup, then interpolate using bounded derivatives;
orders two and three control `LΔN`. With two rates use only the
first profile for `LΔN`. Both still have the `LN` bound.

### 2. Find a regular patch or finish directly

Let `H=log(1/ε)`, `q=δ H^(1/4)` and `τ=exp(−q)` with a small
fixed δ chosen below. Take H large. In complex coordinates put
`p=u_x−i u_y`, holomorphic with uniformly bounded derivatives on
interior disks. On a fixed intermediate disk:

* If `sup |p| ≤ τ`, the estimate for LM is immediate.
* If both `B(0), B_t(0)` have sup norm at most τ, then `M_tt`
  is a wave with these data. Interpolation on a smaller disk gives
  `C²` bounds `C τ^c` for them. The wave formula bounds `grad M_tt`
  by the same order. Integrate twice using (1).
* Otherwise some `|ΔN| ≥ τ/2` at a point, hence `|ΔN| ≥ τ/4`
  on a ball of radius `cτ` there by bounded first derivatives.
  With two rates the margin guarantees this using M alone unless
  the first bullet applies, since `|B₊−B₋|≤ε`.

Use the following disk estimate twice. For a holomorphic function
bounded by A on a larger fixed disk and by `d≤A` on a ball of
radius h centered in a fixed interior disk, the sup on that
interior disk is at most

    A (d/A)^(c/(1+log(1/h))).                                 (2)

Indeed apply Hadamard three-circles about the ball center up to
fixed radii r and 2r inside the larger disk. The exponent at r
is `log 2/log(2r/h)` for `h<r`. Move the center by at most r/2
per step, using radii `r/2,r,2r` thereafter; the bounded number
of steps costs only a constant factor in the exponent.

Since `sup |p|>τ`, (2) on the half-sized wedge ball gives a point
there with `|p| ≥ exp(−C q²)`. By the derivative bound, on a
smaller ball of radius `exp(−C′ q²)` within the wedge ball we
still have `|p| ≥ exp(−C′ q²)` for sufficiently large C′.
This allows zeros anywhere else.

### 3. Continue an approximate translation or rotation

Write `s=|g|²`, `U=Hess u`, `T=Hess N`. The trace-free symmetric
matrix U satisfies `U²=λI`. On the regular ball,

    2 U:T = Δ(LN) − LΔN,
    s U:T = 2(Ug)·grad(LN) − 2λ LN − (g·Ug) ΔN.

The second identity follows in axes along and across g using
`Tg=grad(LN)−U grad N`. Thus (1) bounds `|(g·Ug) ΔN|` by
`C ε^a`. For the holomorphic reciprocal `P=1/p` this gives

    |Re P′| = |g·Ug|/s² ≤ exp(−aH + C q²).

On the half ball the harmonic gradient estimate for `Re P′`
and Cauchy–Riemann bound `|P″|` by the same expression with a
larger C. At its center z* take `k=Im P′(z*)` and set
`X(z)=P(z*)+i k(z−z*)`. Integrating gives
`|P−X| ≤ exp(−aH+C q²)` there. The real vector field represented
by X is translation plus rotation; its coefficients are bounded
by `exp(C q²)` from the lower bound on p and bounded p′.

Continue **`pX−1`**, holomorphic even at zeros of p. Its outer
bound is `exp(C q²)` and its half-ball bound `exp(−aH+C q²)`.
By (2) its interior sup is at most

    exp(C q² − c H/q²).                                      (3)

The constants here are independent of δ. Choose δ sufficiently
small that `H/q²=δ^(−4) q²` absorbs all fixed multiples of q²
below. In particular (3) is below 1/2, hence `|p|≥exp(−C q²)`
on the interior disk. Since `g=conj(p)` in complex vector notation,
`|sX−g|=|p| |pX−1|`. It follows from (1) and (3) that both
initial profiles `X·grad N` are bounded by `exp(C q²−c H/q²)`.
Their `C²` norms are at most `exp(C q²)`, so interpolation on a
smaller disk gives the same form of bound in `C¹` with adjusted
constants.

The operator `X·grad` commutes with Δ because its linear part is
skew. Apply the wave formula to `X·grad M`, then replace sX by g
using (3) and bounded `grad M`. This bounds LM by `C exp(−q²)`
for the chosen δ. Combining with the direct branches and the
initial reduction gives the stated rate. Only spatial harmonic
geometry required analytic continuation.

### Why a qualitative wedge condition loses uniformity

In the [AT15 cubic pair](AMT-PLANAR-RATES.md#2-a-delayed-contrast-with-nonzero-slip)
use `x=2+ξ, y=1+η` on the unit disk in `(ξ,η)`. Keep u and add
`h (S/4+t²/2)` to M for `h→0⁺`. This is a stream wave since
`ΔS=4`. The common initial wedge is h. Initial e and b match
between signs, and the only new scaled contrast is
`2h(x²−y²)`, independent of time. Hence the first two rates
still match and the initial load discrepancy tends to zero.
At the center the original scaled contrast `4t³` persists at
any fixed sufficiently small positive time. The initial stream
gradients stay bounded away from zero since `|grad u|≥√5−1`
before the small perturbation; by uniform smoothness this holds
for a common short interval, giving local Clebsch charts. A fixed
common rescaling of both streams makes the example arbitrarily
small without removing the gap. This disproves uniformity over
the nonzero-wedge stratum, not continuity at an individual datum
with nonzero wedge.
