# Independent audit of the finite-slab cap

## Freeze · AT145

Audit [AT145](AMT-CONE-EDGE.md), working-tree blob
`1c7c91807b84a46f54a358f477a64b7f852023fa`. Check isolation from both
time ends, the signed weak identity and layer measure, division at
empty levels, and the worst temporal and spatial orientations of the
normal. Test both q branches, bounded laboratory energy and endpoint
powers. Fail any step requiring a regular front, a uniform boost, a
pressure bound or future evolution. Analytic only.

## Verdict · passes as a necessary condition

### Compact test without end data

Take `(t₀,x₀)` in the relative support of `ρ dx dt` inside the slab;
an isolated nonzero representative would not suffice. Let `2δ` be
the distance from t₀ to the nearer end and enclose the spatial support
in `|x|≤R`. Then `H≥n·x₀≥−R` by continuity of f. Choose
`Kδ²>2R+d₀`. On the ball for `|t−t₀|≥δ`, `f≤R−Kδ²<H−d₀`.
Thus a time cutoff equal to one through δ can transition strictly
inside the slab. A spatial cutoff can transition outside the ball:
there S vanishes, even if the skew does not. Local integrability
now suffices for every pairing below.

### Layer measure and sign

Write `x=y+rn`, `y⊥n`. At `d=s`, `r=H+K(t−t₀)²−s`. Hence the
volume element is `dt dy ds` in absolute value. Equivalently the
surface element factor `√(1+4K²(t−t₀)²)` cancels the coarea divisor.
Integrating ρ and N in `dt dy` gives the a.e. derivatives of M and W.
Neither cumulative has an atom at zero; negative d is empty a.e.

For arbitrary smooth g supported compactly in `(0,d₀)`, use
`F(d)=∫_d^∞ (h−d)g(h) dh` with the cutoffs above. Then `F″=g`,
`F′=−∫_d^∞ g`, and `Hess d=2K dt⊗dt`. The
[double divergence](AMT-EMPTY-BALL.md#1-eliminate-the-skew-without-discarding-its-equations-of-motion)
therefore pairs to `∫g(h)[W′(h)−2K M(h)] dh=0`. This tests the full
moving normal; dropping the time component would change W.

In fact `M(h)>0` for every `0<h<d₀` by essential supremum, so
`W′>0` a.e. Since `ρ=0` implies `N=0`, also `M′>0` a.e. by slicing.
For `0<a<h<d₀` any proposed majorant satisfies

    ∫_a^h B(s) ds ≥ ∫_a^h M′/W′ ds = log(M(h)/M(a))/(2K).

The right side diverges as a decreases to zero. This proves the
claim even for the reciprocal layer mean, without taking a trace
at contact or interchanging averaging and inversion.

### Worst orientation and growth

In axes aligned with the drift, the time–longitudinal block of
[S](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
is a unit-determinant boost congruence of `diag(e,p)`. Its determinant
is ep. For temporal covector component b and spatial projection z
onto the drift axis, the contraction on loaded points is exactly

    ρ(b+m·n/ρ)² + (ep/ρ)z² + p(1−z²).

Since `ρ≥e>0`, the minimum is `ep/ρ`, also correct at rest. Thus
`ρ/N≤ρ²/(ep)`. Substituting `p=e/q` gives `[(1+q)γ²−1]²/q`,
bounded by `8γ⁴` for `q≥1/2`. For smaller q use `ep≥e²>P_c²/4`
instead: the bound `4(ρ/P_c)²` needs no control of p from above.

The sum of the two proposed envelopes integrates at zero when
`4α<1` and `2β<1`, regardless of how the branches alternate.
At equality the pure power gives `1/d` and no contradiction;
dividing that envelope by `log(d_*/d)^r` restores integrability
exactly for `r>1` near zero. With bounded ρ, every thinner cap must
have essentially unbounded γ on the high-q branch. There
`ρ−eγ²=p(γ²−1)≥0` forces `q→1` along a sequence with `γ→∞`.
This is a restriction on loaded sets in the chosen inertial slab,
not a trajectory rate, an existence result or a continuation rule.
