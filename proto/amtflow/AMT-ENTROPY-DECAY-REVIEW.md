# AT40 independent review · decay along arbitrary centers

## Freeze · 2026-12-13

Audit [AT40](AMT-ENTROPY-DECAY.md), draft blob
`821a594a197105e7be7d3a019440f1e2c96582db`. Rebuild the boosted
relative current from [AT36](AMT-ENTROPY-CURRENT.md); test worst
alignment, flux cancellation and infinite tails. Check translated
compactness without strong derivative convergence, the zero-production
constraint in moving rest spaces, the distributional divergence and
cutoff cost, and the exceptional-line issue in the rigidity proof.
Require the conclusion for arbitrary sequences of centers without
assuming recurrence or tightness. Analytic only; no campaign or
[physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass under the stated uniform bounds

No gap found. The finite budget survives translation even if energy
escapes to infinity. The key ordering is to take the limit in the
first-order equations **before** forming the quadratic kinematic
identity. Weak convergence of gradients alone would not justify
passing their squares.

### Relative current and tails

Write `A=dev B`, `P=I+wwᵀ/(Γ+1)`. The rotation-free boost has
spatial columns `(wᵢ,P·i)`. Boosting the rest blocks `e` and
`bI−αn²A` gives

    T⁰⁰ = e + (e+b)|w|² − αn² wᵀAw,
    F = [(e+b)Γ − (m+1)n]w − αn² P A w.

Here `Pw=Γw`. Subtracting the bath tangent from the energy leaves

    R = (nΓ−1)²/2 + mnΓ(Γ−1) + αn²Φ
        + n² wᵀ[(1/2+2αΦ)I−αA]w.

At fixed B and speed the worst direction is a largest eigenvector
of B. For `s=tr B` the least eigenvalue of the bracket is
`1/2+α(4s/3−3−λmax(B)) ≥ 1/2−2α`, strictly positive at
[AT37](AMT-ENTROPY-SYMBOL.md)'s `α=1/137`. This estimate costs no
rapidity cutoff. For `X=log B` traceless, `Φ=|X|²/4+O(|X|³)`.
Also `Γ−1≤|w|` and `|n−1|≤|nΓ−1|+n(Γ−1)`. Thus on the compact
range R controls the squared bath deviation, including the time
component. Both coefficients multiplying w in F vanish at rest
reference, so `|F|≤C R` by smoothness and compactness.

The AT36 time projection supplies energy conservation; subtracting
the entropy equation gives the negative source `−(m+1)Q/Θ`. At
intermediate time r integrate over radius `a+C(t−r)`. The boundary
contribution to the derivative is `−∫(F·ν+C R)≤0`. Increasing a
exhausts each slice and the whole time slab monotonically for R
and production. No integrability of `nΓ−1` in absolute value is
needed. In particular `sup_t ∫|u−U|² dx` is finite.

### The translated limit

On each box `[-j,j]×B_j` discard the finite prefix with `t_k<j`.
Diagonal uniform convergence follows from equicontinuity and compact
range. The bounded derivatives converge weak-star locally to the
distributional derivatives of that same limit. Each smooth coefficient
converges uniformly on the box, so its product with an `L¹` test
converges strongly in `L¹`. This passes every first-order row,
including derivatives of the boosted shape by the chain rule.
Fatou on each fixed time slice bounds the limiting spatial budget
by the original initial budget, even for negative translated times.

Production on the box is bounded by the entire original production
after `t_k−j`, which tends to zero. The source is continuous with
positive prefactor `αn²/(2τΘ)`; hence `dev B=0` everywhere in the
limit and the determinant fixes B to identity. As a spacetime tensor
this is H, **not** a constant matrix. But `DH=Du⊗u♭+u⊗(Du)♭`
in mixed indices, killed by projection on both slots. The remaining
shape row is `2Σ=0` almost everywhere.

### Divergence and rigidity

For `M^μ_ν=∂νu^μ`, smooth differentiation of
`J=z div z−(z·∂)z` cancels both second-derivative terms and gives
`div J=(tr M)²−tr(M²)`. Mollifying the limit locally gives strong
`W¹,²` convergence on smaller boxes and thus `L¹` convergence of
these products. Only now use normalization: at differentiability
points M in an instantaneous inertial rest basis has block rows
`(0,0)` and `(Du,L)`. Thus `tr(M²)=θ²/3+|Σ|²−|Ω|²`; the skew
sign is essential and no acceleration square occurs.

Since `J^μ=2z^μθ−∂ν(z^μz^ν)`, the exact pairing with `φ²` is

    ∫ φ²(2θ²/3+|Ω|²) =
        −4∫ φ θ z·∂φ − ∫ z^μ z^ν ∂μν(φ²).

Young's inequality costs `φ²θ²/3+12|z·∂φ|²`. Scaling a fixed smooth
box cutoff by R₀ leaves error at most `C R₀⁻² ∫|z|²` on the doubled
box, hence `O(1/R₀)` by its time length. Every fixed inner box
therefore has zero expansion and rotation almost everywhere. Together
with zero shear this gives `M=−Du⊗u♭`.

For fixed spatial unit d, absolute continuity and Fubini give, for
almost every time and transverse offset y and **all** `a<b`,

    |u(t,y+bd)−u(t,y+ad)| ≤ ‖Du‖∞ ∫ₐᵇ |w(t,y+sd)·d| ds.

The constant is finite by bounded boosts and derivatives. Good
time-offset pairs are dense; continuity passes the inequality to
all pairs. Rebase at any point and approximate directions from a
countable dense set. This extends the integral bound, not pointwise
differentiability, to a direction perpendicular to w at that point.
Projecting onto d and applying Gronwall in both directions gives
zero longitudinal component along the line, hence constant u there.
A nonzero deviation δ would persist above δ/2 on disjoint balls
of radius `δ/(2(1+Lip u))` along that line at the same time,
contradicting the slice budget.

With `u=U`, momentum fixes `n²/2` spatially almost everywhere;
positivity, the slice budget and continuity give `n=1` everywhere.
This erases any retained point deviation, proving uniform decay
and therefore decay of R integrated over balls of any fixed radius.
Neither a decay rate nor vanishing of the whole-space integral
follows. The argument concerns the proposed unforced mechanics;
it supplies no global continuation theorem.
