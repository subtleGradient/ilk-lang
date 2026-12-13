# Independent audit of planar load continuity

## Analytic freeze

Target: [rate continuity](AMT-RATE-CONTINUITY.md) at `b9be60c`.
Check the uniform constants, derivative losses, shrinking patch,
continuation through possible zeros, and two-rate counterexample on
the **whole** prescribed cone. Test whether the second continuation
really needs a radius exponentially small in the square of the
threshold logarithm. Use [AT15](AMT-PLANAR-RATES.md) with fixed
α > 0, K > 0 and `0 < ρ < 1`; at ρ = 0 only initial load is tested.
The plane, bath and measuring slice transform together. This is an
analytic estimate for the leading Minkowski system only, under the
[source distinctions](RELATIVITY.md) and [admission rules](../../.tasks/task-shatter-relativity.md).

## Verdict

The stated modulus passes. In fact, writing `H = log(1/ε)` for
sufficiently small positive observation error, I obtain

    sup |D₊−D₋| ≤ C exp(−c H^(1/3))                 three rates,
                  C exp(−c H/log H)                two rates with fixed margin.

The sup is over `|x|+t ≤ ρ`, `t ≥ 0`. Constants have the target's
dependencies. Neither bound decides Hölder continuity. The qualitative
nonzero-wedge condition alone fails for two rates; below I repair the
short-interval qualification in the example.

### 1. Check the error budget before continuation

Work on nested interior disks with fixed gaps, retaining the target
disk and any interior margin disk. Write R and h for mean and
half-difference of r, and B for mean normal wedge. The initial
load bounds each r by `α^(3/2) √K`. Since `Δr = J grad curl r`,
interior Schauder estimates with curl in `C^(5,1/2)` bound r in
`C^(6,1/2)`. This also checks the compactness argument: subsequential
`C⁵` limits preserve the constraints and jets, and the
[exact uniqueness proof](AMT-PLANAR-RATES-REVIEW.md) uses no lift
of the limit. A fixed margin survives uniform convergence on its disk.

Take `R = J grad M` in wave gauge and `h = J grad u + E` with
u harmonic and static. Initially E is J times the gradient of the
zero-boundary Poisson solution for half the curl difference; `E_t`
is half the e difference. Interpolation to `C^(4,1/2)` costs at
most a reduction to `ε^(1/4)` from sup and bounded `C⁶` (rescale
by `ε^(1/6)` in the interior). Thus both error data are `O(ε^(1/4))`
in `C⁴` by the disk Poisson estimate. No boundary control at the
unit circle is needed. E is a wave. Its first four initial time
derivatives are `E_t, ΔE, ΔE_t, Δ²E`; these suffice because

    α³[D]/4 = grad u·grad M + R·E + R_t·E_t.

The last two terms are small through order three initially and in
value throughout the cone: differentiating the planar wave average
once needs only two spatial derivatives of displacement and one of
velocity. With `L = grad u·grad`, each `N = M(0), M_t(0)` therefore
has `LN = O(ε^(1/4))` initially, also `LΔN` when the corresponding
second or third rate is supplied. Uniform `C⁴` bounds on LN give
`||LN||_{C²} ≤ C ε^(1/8)` after shrinking. Use `a = 1/8` below.

### 2. A wider regular patch

Set `τ = exp(−q)` with q large. Put `p = u_x − i u_y`. If its
interior sup is at most τ, bounded `grad M` suffices. With three
rates, if both `B(0), B_t(0)` have sup at most τ, their uniform
`C⁴` bounds give interior `C²` norms `O(√τ)`. The wave average for
`M_tt` bounds `grad M_tt` by this order; integrate twice using the
initial LN bounds. Otherwise there is a disk of radius `R₀ = cτ`
where `|ΔN| ≥ τ/4` for a profile with `LΔN` controlled. This uses
the uniform Lipschitz bound, allowing the disk to extend into a
fixed spare annulus. For two rates the margin and small wedge
difference instead give `|ΔM(0)| ≥ κ/4` on a disk of **fixed**
radius `R₀` after decreasing that radius if necessary.

Let `m(r)` denote the maximum of `|p|` on the closed concentric
disk of radius r about this patch center. Set

    Q = q²   (shrinking patch),     Q = q   (fixed patch).

Then `m(R₀/4) ≥ exp(−C Q)`. Indeed three-circles from radius
`R₀/4` to fixed interior radii, then a bounded chain of overlapping
disks, propagates smallness with exponent at least
`c/(1+log(4/R₀))`. Invert using `sup |p| > exp(−q)` and a fixed
outer bound ≥ 1. The chain may terminate at any witness of this
strict inequality; all centers stay a fixed distance from the outer
boundary.

**Avoid using the global derivative bound at this point.** Partition
`[R₀/4,R₀/2]` into `ceil(Q)` equal steps of length ℓ. The sum of
the log growths of m is at most `C Q` by the last lower bound and
the outer upper bound. Some step `[r,r+ℓ]` thus satisfies
`m(r+ℓ) ≤ C₀ m(r)` for a fixed `C₀ ≥ 1`. At a maximizer z* for
m(r), the disk of radius ℓ lies inside the larger disk of this
step. Cauchy's estimate on its inner half gives
`|p′| ≤ 2 C₀ m(r)/ℓ`. Hence on radius `d = ℓ/(4 C₀)` around z*,

    |p| ≥ m(r)/2 ≥ exp(−C Q),     1 + log(1/d) ≤ C W,
    W = q   (shrinking patch),     W = log q   (fixed patch).

The lower bound on amplitude still costs Q in the exponent, but
the second continuation now costs only W.

### 3. Check the continuation and choice of threshold

Write `g = grad u`, `U = Hess u`, `T = Hess N`, `s = |g|²`.
In axes with `g = (√s,0)` write the first row of U as `(A,F)`;
the second is `(F,−A)`. Then

    Δ(LN) − LΔN = 2 U:T,
    2(Ug)·Tg − s U:T = s A tr T = (g·Ug) ΔN.

Since `Tg = grad(LN) − U grad N` and `U² = (A²+F²)I`, the right
side is `O(ε^a)`. In the original axes `g·Ug = Re(p′ conj(p)²)`.
Thus for `P = 1/p`, `|Re P′| ≤ exp(−aH + C Q)` on the patch,
including the loss from dividing by `|ΔN| s²`. The interior
harmonic gradient bound on the half patch controls `|P″|` by
the same expression with a larger C since `1/d ≤ exp(C Q)`.
Taylor expansion there gives

    X(z) = P(z*) + i Im(P′(z*)) (z−z*),
    |P−X| ≤ exp(−aH+C Q).

The coefficients of X cost at most `exp(C Q)` by bounded p′.
Continue `pX−1`, not P, from the half patch. Its outer bound is
`exp(C Q)` and its patch bound is that times `exp(−aH)` with
a common enlarged C. Three-circles and the same fixed chain give

    ||pX−1|| ≤ exp(C Q − c H/W).

When this is below 1/2, `|p| ≥ exp(−C Q)` throughout the interior
disk. Since `|sX−g| = |p| |pX−1|`, division by s bounds both
`X·grad N` by `exp(C Q − c H/W)` with adjusted constants.
Interpolation with `C²` bound `exp(C Q)` retains this form in
`C¹`. The skew linear part makes `X·grad M` a wave, so the wave
average propagates this bound to the cone. Multiplying by s and
replacing sX with g costs only the same form of error.

All constants precede the choice of δ. Take `q = δ H^(1/3)` in
the shrinking case or `q = δ H/log H` in the fixed case. Then
`H/(W Q)` is respectively `δ^(−3)` or at least `1/δ` for large H.
Small fixed δ therefore makes every continuation error at most
`exp(−Q)`. The direct branches give the stated final bounds.

### 4. Two rates: ensure lifts even on a long cone

The target's unscaled short-time argument alone does not certify
nonvanishing gradients up to an arbitrary prescribed ρ. Scaling
both streams together cannot remove a zero. Instead attenuate the
mean **relative** to the harmonic difference first.

On the unit disk centered at `(2,1)` put `S=x²+y²`, `v=xy`,
`u=(x²−y²)/2` and use streams

    ψ± = λ [ ±u + β (t v²/2 + t³ S/6 + t⁵/30) + h(S/4+t²/2) ].

Each term solves the wave equation by `Δ(v²/2)=S`, `ΔS=4`.
For `0 ≤ t ≤ 1` the cubic example's mean gradient has magnitude
at most `A = (√5+1)³/2 + (√5+1)/3`. Fix β positive with
`β A < (√5−1)/4`, and let `h ↓ 0` with `h(√5+1)/2 < (√5−1)/4`.
Then `|grad ψ±| ≥ λ(√5−1)/2` everywhere on that cylinder, giving
local transverse charts throughout. Choose fixed λ positive small
enough for K by uniform polynomial bounds.

The initial wedge is `λh` for both signs and slip agrees for all
times. Direct subtraction gives

    α³[D] = λ² (x²−y²) (2h + 4β t³/3).

Thus both rate discrepancies vanish, the initial load discrepancy
tends uniformly to zero, and at the center at `t=ρ/2` the scaled
gap tends to `4 λ² β (ρ/2)³ > 0`. This is a failure of uniformity
across shrinking margins, consistent with continuity at each fixed
nonzero-wedge datum.
