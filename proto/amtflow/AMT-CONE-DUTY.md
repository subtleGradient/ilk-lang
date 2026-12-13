# How intense must brief pressure bursts be relative to their duration?

## Freeze AT268

Use [AT267](AMT-CONE-FIBERS.md) without essential
limits. Compare cumulative rest pressure and rest
energy on each fiber from first arrival. Test a
divergent integral criterion in the elapsed time
variable, allowing fiber-dependent constants,
arbitrarily sparse bursts and unbounded boosts.
Check the inverse-time borderline and distinguish
a scalar comparison from actual evolution. Analytic only.

## Result · a necessary pressure impulse on nearly every exposed fiber

Keep [AT266](AMT-CONE-TILTS.md)'s hypotheses, earliest
support a and positive-volume exposed set E under a
hypothetical incursion. Define on each forward fiber
in fixed bath units

    D(s)=∫₀ˢ e(a(x)+u,x) du,    P(s)=∫₀ˢ p(a(x)+u,x) du,
    I(s)=∫₀ˢ P(v) dv.

Use zero ratios when D vanishes: p vanishes almost
everywhere on the same interval because `p=e/q`,
`0<q≤1`. For a fixed cap family there is a constant
`λ>0` such that almost everywhere on E,

    limsup_{s↓0} I(s)/D(s) ≥ λ.

Consequently both

    limsup_{s↓0} s P(s)/D(s) ≥ λ,    ∫₀^τ P(s)/D(s) ds = ∞

are required for every sufficiently small τ. Indeed
`I(s)≤sP(s)` and `I(s)/D(s)≤∫₀ˢ P(v)/D(v) dv`
by monotonicity of D. Thus even a nonuniform
`P(s)/D(s)=o(1/s)` almost everywhere at first
support protects the open light domain. This permits
oscillation without any pointwise bound on p.

### 1. Separate the boost cost before averaging

Use the [AT267 construction](AMT-CONE-FIBERS.md)
with the same base graph U, bound M on its Hessian,
uniform sublight margin b and `μ=ρ+p`. These
constants can be chosen before the good subset A
is specified, by taking the initial tilt ball and
compact cylinder fixed. For the corrected graph
write `v=∇(U+ψ)`, `f=U+ψ−t`, `N=S(df,df)`.
On every loaded point

    N ≥ d [e+μ|w−v|²],    d=1−(1−b)².

For `|w−v|≥b/2` this pays for μ. Otherwise
`|w|≤1−b/2` so `μ=(e+p)/(1−|w|²)≤2p/[1−(1−b/2)²]`.
Hence for finite positive constants

    μ ≤ C₁ N+C₂ p,    C₁=4/(d b²),    C₂=2/[1−(1−b/2)²].

This is exact even at arbitrarily large rapidity.
Let `K=3(M+1)`, `λ=d/(4 K C₂)`. If the claimed
lower bound fails on positive volume, choose A
of positive volume with

    I(s) ≤ λ D(s)     for all 0<s<τ

for a common τ. This follows by countable thresholds
and continuity of the primitives, without any
uniformity hypothesis on the original fibers.

### 2. Integrate the curvature term twice

At a density point of A take exactly the small ball,
convex correction and cutoff of AT267. On the bad
fibers outside A the positive Hessian density pays
for the negative curvature when `|w−v|<b/2` as
before. Elsewhere on those fibers the normal pays
for μ. Take `k≥3` large enough that on the active
core `(k−1)/2 > K C₁ sup f₊`. On good fibers
the density in the limiting test, omitting the
positive constant k, is bounded below by

    (k−1) f₊^(k−2) N/2 − K C₂ f₊^(k−1) p.

Only the integral of this expression needs to be
positive. The cutoff is one on active support.
For fixed x the available height
`h=(U+ψ−a(x))₊` is at most `r²/4<τ`; ignore empty
fibers. No load precedes a for almost every x.
Suppressing the shift by a in the integrands,
two integrations by parts give

    ∫₀ʰ (h−u)^(k−1) p(u) du
      = (k−1)(k−2) ∫₀ʰ (h−u)^(k−3) I(u) du
      ≤ λ (k−1) ∫₀ʰ (h−u)^(k−2) e(u) du.

This also holds for k three; no trace at u zero
is used beyond the zero initial primitives. Since
`N≥d e`, at least a quarter of the original
normal contribution remains after integration.
On bad fibers the test is strictly positive where
loaded and active. As in AT267 the mollified
identities and Fatou give integral at most zero
for the limiting density: the uniform negative
bound uses only `K μ` times bounded weights,
**not** the good-fiber comparison at a mollified
height. The contradiction at the exposed point
follows. This proves the asserted lower bound.

### 3. Why the borderline cannot just be discarded

On a single fiber put `q=u` on intervals
`[2^(−j),2^(−j)+2^(−2j)]` for integers `j≥2`,
and q one elsewhere. The values at endpoints do
not matter. Then `D(s)` is comparable to `P_c s²`
and `P(s)` to `P_c s` for all sufficiently small
s: sum the geometric series of complete intervals
below s and include at most one more for an upper
bound. Thus `I(s)/D(s)` stays between positive
constants, p is integrable, and the average rest
energy tends to zero despite full-range oscillation.
Changing q on the intervals to `c u` with fixed
positive c and starting sufficiently late scales
the limiting comparison by `1/c`. This shows why
an arbitrary finite coefficient at inverse time
does not yield the required smallness automatically.
It is a scalar control only, not a conserved current
or a faster-than-light solution.

Time and the fibers are those of the jointly
specified launch apparatus. λ has units of time
when dimensions are restored and depends on the
test geometry, not a new physical parameter.
The [slice conclusion](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
uses the same flat conservation law. Analytic
deduction after `e0f0ad7`.
