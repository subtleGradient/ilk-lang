# Does local integrability alone protect the flat PP cold light cone?

## Freeze AT273

Return to [AT146](AMT-CONE-HOLE.md) with locally
integrable current through launch, no pressure
ratio, tail, regularity or boost hypothesis. At
a typical [AT266](AMT-CONE-TILTS.md) contact test
an anisotropic four-dimensional convex correction
of width r and depth r². Compare the determinant
cost with the actual integrable pressure in this
box. Check the temporal slope, every cutoff collar,
the launch terms, high boosts and passage to the
weak test. Seek the exact open light domain or
identify the residual obstruction. Analytic only.

## Result · the full open light domain follows from integrability alone

For the [flat PP deviation current](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
assume first-index weak conservation through launch,
local integrability of the whole current up to launch,
zero initial deviation energy and zero distributional
divergence of initial momentum in a ball of radius R
about x₀. Then on the forward slab

    ρ = 0     inside |x−x₀|+t<R.

Use the ordinary weak energy traces on interior
slices. There is **no additional condition** on
pressure tails, `p/ρ`, material boosts, support
geometry, continuity of q or the axis. This closes
the gap in [AT146](AMT-CONE-HOLE-REVIEW.md#what-relative-pressure-buys)
for this flat current. It is not uniqueness between
loaded histories or existence of any nonzero pulse.

### 1. Find one point with enough room in the integral budget

Use `P_c=1` as stress unit and fixed bath lengths.
Write `S=(e+p)u⊗u+pη`, `e=1−q`, `p=e/q`,
`0<q≤1`, `μ=ρ+p=(e+p)γ²`. The spatial trace
dominates `3p`, so μ is locally integrable even
without a relative bound. Only S enters the scalar
Hessian test, since skew cancels. In the cylinder
above the cold patch extend S by zero before launch:

    ∫ S:∂²Φ = 0

for compact smooth scalar tests there, including
across launch. This is exactly the [launch pairing](AMT-CONE-HOLE.md#2-a-cap-wholly-inside-the-launch-patch);
the temporal boundary term tests initial energy,
the spatial one pairs momentum with a gradient.
No separate sheet measure is present.

Suppose positive spacetime energy enters the strict
inner region. Use only §§1–2 of [AT266](AMT-CONE-TILTS.md):
there is a compact positive-spatial-volume set E
of exposed positions y, with first support time a(y)
in a compact cylinder away from sides and top. At
each such point there is a smooth lower graph G
with `G≤a`, `G(y)=a(y)` and `v=∇G(y)` strictly
sublight. Here a is the lower semicontinuous first
support time on all fibers, infinite if absent.
No assertion about vertical limits of q is used.

At almost every y in E, for every fixed finite C,

    ∫_{|x−y|<Cr, 0≤t−a(x)≤Cr²} μ dx dt = o(r³).          (1)

Indeed differentiate the spatial L¹ functions
`m_j(x)=∫_{0≤t−a(x)≤1/j} μ dt` for all positive
integers j, setting them zero on empty fibers.
They decrease to zero almost everywhere by absolute
continuity. Bound the normalized integral by the
ball averages of each fixed m_j times a volume
constant, take the upper limit and then send j to
infinity. Fix one such contact, including possibly
a(y) zero. Positive volume in AT266 matters here.

### 2. Use an affine thin box, not a curved change of coordinates

Define dimensionless test coordinates by

    x=y+r X,     t=a(y)+v·(x−y)+r² T.

Choose M nonnegative so `G(x)≥a(y)+v·(x−y)−M|x−y|²`
near y. On support in the local box,

    T≥−M|X|²,     0≤t−a(x)≤r²(T+M|X|²).

Take `L=4(M+2)`, and the fixed ellipsoid
`Ω={|X|²+(T/L)²<1}`. Its physical image is inside
the local patch for small r, using the past zero
extension. Thus by (1) its μ integral is `o(r³)`.
Start with

    f₀=r² [1/16−T−(M+1)|X|²].

On support where `f₀≥0`, `|X|≤1/4` and
`−M/16≤T≤1/16`; these points are inside the
half-size ellipsoid. The physical Hessian has
only spatial block `−2(M+1) Id`. In particular
`S:∂²f₀≥−K μ`, `K=6(M+1)`. The normal is
`(−1,v+O(r))`. These estimates do not charge the
large inverse thickness as a curvature error.

### 3. The determinant cost is exactly affordable

On loaded points the four-dimensional determinant
is

    det S=e p³,

by transformation from the material rest frame
with Lorentz determinant one. S is positive
definite there as a matrix on covectors. Choose
`b=(1−|v|)/4` and call the loaded part with
`|w|≤1−b` moderate, where `w=u_sp/u⁰`. There

    μ⁴/det S = γ⁸ (1+q)⁴/q ≤ C_b (1+p).

On Ω prescribe the Aleksandrov Monge–Ampère measure
of a convex function ψ with zero boundary data to
have density

    r² (K+1)⁴ μ⁴/(4⁴ det S)

on the moderate part pulled back to Ω, zero elsewhere
(no quotient on vacuum). Its total mass is at most

    C r² r^(−5) [O(r⁵)+o(r³)] = o(1).

Here `r⁵` is the affine volume Jacobian. By the
[convex Dirichlet argument](AMT-CONE-FIBERS.md#2-pay-curvature-only-on-the-bad-fibers)
in dimension four, `ψ≤0`, `sup|ψ|=o(1)` and
all slopes on the three-quarter ellipsoid are
`o(1)`. Indeed the subgradient image contains a
ball of radius `sup|ψ|/diam Ω`, and interior
slopes are bounded by oscillation over boundary
distance. The determinant of the ordinary Hessian
density equals the prescribed density almost
everywhere.

Put `f=f₀+r² ψ(X,T)`. For the physical Hessian
H of the correction, the affine rule gives

    det H = r⁸ (r⁵)^(−2) det Hess ψ = r^(−2) det Hess ψ.

Thus on the moderate part the arithmetic-geometric
mean applied to `S^(1/2) H S^(1/2)` gives

    S:H ≥ 4(det S det H)^(1/4) = (K+1) μ.

The correction therefore more than pays the entire
negative curvature there. On every other part H
is still nonnegative. The time derivative of the
correction is `ψ_T`, the spatial gradient is
`r∇_X ψ−v ψ_T`. Both are small. In particular
on the three-quarter ellipsoid write `df=(−h,z)`
with `h≥1/2`, `|z/h|≤1−2b` for sufficiently
small r, and `f(a(y),y)>r²/32`.

### 4. Large boosts pay through the normal; pass to weak tests

For `|w|>1−b` the velocity mismatch is at least b.
The [exact normal completion](AMT-CONE-CONCENTRATION.md#1-a-timelike-cap-measures-velocity-mismatch-as-well-as-rest-energy)
then gives `S(df,df)≥(h²−|z|²) μ b²≥c μ`
for fixed positive c. Consequently for an integer
`k≥3` with `(k−1)c>K sup f₀₊`, the density

    k f₊^(k−2) [(k−1) S(df,df) + f S:∂²f]

is strictly positive wherever loaded and `f>0`
in the core, almost everywhere. The Hessian here
is only the ordinary density; no singular matrix
measure is multiplied by S.

To justify the integral, fix r and use nonnegative
smooth mollification of ψ in the scaled variables
on the interior. Multiply the resulting positive-
part power by a smooth cutoff between zero and one
equal to one on the half ellipsoid and supported
inside the three-quarter ellipsoid. All cutoff
errors vanish on support because the mollified
correction stays nonpositive and the active base
region on support is inside the half ellipsoid.
The resulting C² scalar tests are admissible by
approximation. Their Hessian contractions integrate
to zero; they are uniformly bounded below by
`−C_r μ` because the mollified convex correction
has positive semidefinite Hessian and the normal
term is nonnegative. Gradients and Hessians converge
almost everywhere to their ordinary densities by
differentiation of measures. Fatou thus makes the
limiting integral at most zero. Strict positivity
excludes energy on an open neighborhood of the
contact, contradicting its definition as a support
point.

This proves the spacetime assertion. The usual
[weak slice argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
gives the open-domain result at every interior
time. The affine rescaling and convex problem
were only for test functions. Pressure and the
physical current were never truncated or smoothed.
The statement transforms with the entire launch
apparatus. Nothing here transfers automatically to
connection forces, extra sheet currents or a
velocity lift of the skew sector. Analytic
deduction after `6bd66f8`.
