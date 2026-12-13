# Must a fast incursion have a positive-volume set of sparse arrivals?

## Freeze AT266

Remove the smooth support graphs in [AT265](AMT-CONE-ARRIVAL.md).
Study the convex maximum as a function of cap tilt.
Test a uniform lower bound on its second variation by
the [curvature criterion](AMT-CONE-CURVATURE.md), then
test volume of contacts, projected exceptional sets,
and vertical pressure traces at the actual earliest
support. No smooth front, q margin, pressure-tail
or relative-pressure hypothesis. Analytic only.

## Result · any incursion forces a positive-volume set of singular, cold-average arrivals

Use the [AT146 flat PP current and launch traces](AMT-CONE-HOLE.md)
with local integrability only. On the closed energy
support in a compact launch cylinder let `a(x)` be
the first support time above x (infinite if absent).
If there is positive spacetime energy strictly inside
the protected region, a suitable such cylinder has
a positive spatial volume of points y satisfying
**both**

1. p has no local essential upper bound at `(a(y),y)`;
2. the forward rest-energy average has lower limit zero:

       liminf_{s↓0} (1/s) ∫₀ˢ e(a(y)+u,y) du = 0.

Here `e=P_c(1−q)`, not the boosted density. The
conclusion is insensitive to null-set representatives
of the spacetime current. It supplies a light-domain
test when these two properties cannot coexist on a
set of positive volume. There is no smooth support
assumption. In particular a jump to a nonzero
one-sided average at almost every singular arrival
cannot give a counterexample. A spatially thin set
of exceptional arrivals does not defeat this test.

### 1. An exposed cap cannot have positive limiting curvature

In the [AT265 setup](AMT-CONE-ARRIVAL.md#1-expose-a-typical-contact-not-a-chosen-exceptional-point)
write `F_l(x)=F(x)+l·x` for l in a small convex
open tilt ball. The maximum

    H(l)=max_support [F_l(x)−t]

is uniformly positive, away from sides and the top.
All `|∇F_l|≤1−b` with `b>0`. Let y be any
maximizing position; its time is necessarily a(y).
For this argument a(x) can be defined as the minimum
on the compact support fiber, a lower semicontinuous
function on the cylinder base. The support means
that of the positive spacetime measure `ρ dx dt`
relative to the closed launch half-slab; there is
no added initial surface measure.

At **any** such contact, a C² local lower support
graph G to a, touching at y with `|∇G(y)|<1`,
must satisfy

    [(1−|∇G|²) Id+∇G⊗∇G] : Hess G ≤ 0     at y.       (1)

Indeed if it were positive, subtract a small
positive multiple of `|x−y|²` from G to make contact
strict while retaining positivity. In a sufficiently
small closed spatial ball about y the graph remains
spacelike with positive curvature and below the
upper time boundary. Raise it by a sufficiently
small constant so that the region between time
zero and the raised graph misses all support on a
collar of the spatial boundary. This uses the strict
quadratic gap, including at empty fibers. Multiply
the positive-part power test by a spatial cutoff
in that collar. The extra Hessian terms integrate
to zero since S vanishes there wherever the raised
test or its derivatives are nonzero. The local
launch identity is used on the **whole gradient**
of this product, so uncontrolled skew does not
charge the collar. As in [AT263](AMT-CONE-CURVATURE.md#3-apply-the-exact-skew-cancellation),
positive curvature controls the sole normalized
degeneracy and the normal term controls its
complement. A large power excludes all energy
in the raised cap, contradicting support at the
contact. This works also at time zero. A locally
bounded pressure likewise suffices without a
curvature sign, so every exposed point is singular.

### 2. The tilt maximum is strongly convex

H is finite convex and Lipschitz as a supremum of
affine functions on a bounded spatial base. Put
`M=sup ‖Hess F‖` and `d₀=1−(1−b)²`. Fix
`B>(3M+1)/d₀`. At any point where H has a
second-order expansion, let `y=∇H(l)` (all maximizing
positions must equal this gradient). For any unit
direction n, suppose `nᵀ H″ n<1/B`. Then for
all sufficiently small real t of either sign,

    H(l+t n) ≤ H(l)+t n·y+t²/(2B).

For x near y take `t=B n·(x−y)` and compare with
the affine function at the first support above x.
This gives the lower support graph

    a(x) ≥ F_l(x)−H(l)+(B/2)[n·(x−y)]².

Its curvature at y is at least `−3M+B d₀>0`,
contradicting (1). Consequently `H″≥Id/B` at
every such point.

For precision, use Alexandrov's twice differentiability
theorem for finite convex functions: this expansion
holds almost everywhere, and its Hessian is the
density of the absolutely continuous part of the
distributional Hessian. The singular part is a
positive semidefinite matrix measure by convexity.
Thus `H−|l|²/(2B)` is convex on the tilt ball
(equivalently mollify on interior subballs). In
particular for any two tilts and maximizing positions,
which are subgradients,

    (y−y′)·(l−l′) ≥ |l−l′|²/B.

On the compact set E of contact positions over a
smaller **closed** tilt ball, each y therefore
determines a unique tilt `l(y)` with Lipschitz
constant B. Its image is that entire smaller ball,
so `|E|≥|ball|/B³>0`. This replaces a presumed
smooth arrival graph. Moreover for x,y in E,

    0 ≤ a(x)−[F_l(x)−H(l)] ≤ B |x−y|²,    l=l(y).

The lower bound holds by definition. The upper
one follows using `l(x)` at x and
`H(l(x))≥H(l)+y·(l(x)−l)`. In particular all
graphs used below have uniform quadratic contact
**on E** even though a may be rough elsewhere.

### 3. Average over the actual contact set

Fix a small δ positive keeping the penalized cap
`F_l(x)−t−δ|x−y|²` uniformly timelike on the
cylinder. For `0<s` uniformly small use its top
layer of thickness s as in [AT265 §1](AMT-CONE-ARRIVAL.md#1-expose-a-typical-contact-not-a-chosen-exceptional-point).
Writing `μ=ρ+p`, there is a common finite C such that

    ∫_layer e ≤ C s ∫_layer μ.

The layer where loaded lies in `|x−y|≤√(s/δ)`
and `a(x)≤t≤a(x)+s`. This follows since each
earliest time is above `F_l−H(l)` **everywhere**.
Conversely for x in E with `|x−y|<b₁√s` the
layer contains `a(x)≤t≤a(x)+s/2`, by choosing
`(B+δ)b₁²<1/2`. These bounds use no trace of
pressure on the graph.

Integrate that layer inequality over y in E. For
the right side exchange integrals, bounding the
y volume for each x by `C s^(3/2)`. For the left
side the factor is `|E∩Ball(x,b₁√s)|`. Thus

    ∫_E d_s(x) [s⁻¹ ∫₀^(s/2) e(a(x)+u,x) du] dx
       ≤ C′ ∫_{0≤t−a(x)≤s} μ dx dt,
    d_s(x)=|E∩Ball(x,b₁√s)| / |Ball(0,b₁√s)|.

The right side tends to zero by integrability,
and `d_s→1` almost everywhere on E. This alone
would give convergence in L¹, not pointwise for
all s. To get the latter retain the **individual**
layer estimate: for each y in E,

    average_{|x−y|<b₁√s} 1_E(x) s⁻¹ ∫₀^(s/2) e(a(x)+u,x) du
        ≤ C″ average_{|x−y|<√(s/δ)} ∫₀ˢ μ(a(x)+u,x) du.

An additional issue is that the left integrand
itself depends on s. Ordinary differentiation
of fixed functions on the right does not suffice
to identify its pointwise limit on the left.
The estimates so far imply only the following
unconditional pointwise conclusion: **liminf zero**
almost everywhere on E, by Fatou or a subsequence
of the L¹ convergence. Where a one-sided average
exists it must be zero. A full limit without a
trace assumption requires further control of
intermittent time layers.

### 4. A sufficient condition for a full zero limit

If `μ log(1+μ/P_c)` is locally integrable, a
full limit follows on almost all of the same E.
Indeed (2) of [AT265](AMT-CONE-ARRIVAL.md#1-expose-a-typical-contact-not-a-chosen-exceptional-point)
gave the integrated estimate above. Its right side
summed over dyadic `s=2^(−j)` costs at most a
constant times

    ∫_{0<t−a(x)<1} μ [1+|log(t−a(x))|] dx dt

in fixed units. This is finite by the elementary
Young inequality `ab≤a log a−a+exp(b)` with
`a=μ/P_c` and `b=|log(t−a(x))|/2`, since the
inverse square root of time distance is integrable
on each vertical fiber. Consequently the nonnegative
weighted left sides are summable also pointwise
almost everywhere in x. The density factor tends
to one there. Dyadic averages therefore vanish,
and every intermediate average is bounded by twice
the next larger one. The same argument works for
any history with the indicated logarithmic time
moment, without the entropy condition.

The conclusion is for the original launch slice
and bath fibers carried together under boosts. It
does not construct singular arrivals or assert
propagation of an arbitrary skew extension.
Analytic deduction after `91f3e67`.
