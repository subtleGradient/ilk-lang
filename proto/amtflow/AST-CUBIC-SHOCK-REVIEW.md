# CJ1 audit: does the energy flux force a heat jump?

## Analytic freeze · 2026-12-12

Audit [CJ1](AST-CUBIC-SHOCK.md), working blob
`db046732ccac06cfdbe063c1fcb4420beeb9a95c`. Rebuild axial stress
from R1, test the unsquared flux sign, and independently recover
the heat and two sonic defects using pressure as coordinate. Reject
if bounded exchange can supply the defect, heat carries rest stress,
or the coefficients or field sign tests fail for either mass. Check
degeneracy and distinguish trace compatibility from selection.
Exact local analysis only, no campaign or admission.

## Verdict · passes for the stated traces

The cold energy defect is a trapezoidal integration error in
**normal pressure**. Its sign also determines which side of the
acoustic speed each trace occupies for fixed nondegenerate fields.
This tests [CJ1](AST-CUBIC-SHOCK.md) at `ae96b55`, not a rule for
selecting general weak solutions.

### Which flux is missing?

In the front frame continuity of the axial label fixes its tangential
time derivative `−j`. The normal derivative `√(j²+s²)` then gives
the proper axial stretch of the label gradient s. For positive
through-flow, bounded [R1](SC1-RELAX.md#L69) with the proposed
memory current gives `j[γ]=0`, hence identity memory at both traces.
The same argument would force `j[χ]=0` with only bulk production.
The timelike front has spacelike unit conormal: the coefficients
of δ′ and then δ in the [C3 wave equation](AST-CUBIC.md#L29)
force continuous U and normal derivative, respectively. Tangential
derivatives agree by trace differentiation. Neither wave stress nor
charge flux can absorb a jump; bounded exchange integrates to zero
in a shrinking pillbox.

Put `A=s^(−4/3), L=s^(2/3)`. The shape eigenvalues are `(A,L,L)`.
The [rest tensor](SC1-RELAX.md#L116) gives, with H the C3 interaction,

    b=s²[1+α(A+2L−3)]/2,       e₀=ms+b+H,
    p=b−2αs²(A−L)/3+sH_s−H = s e₀′−e₀.

Using the mean instead loses `4α/3` in the unit-density slope.
The thermal stress `sχ u⊗u` contributes no rest pressure but does
enter `h=e₀′+χ`. Boosting the diagonal time-normal block gives
energy flux `j h√(1+j²/s²)` and momentum flux `p+j²h/s`.
Write `P=p−p(1)` and `w=m+1`. At matched momentum,
`j²(w−h/s)=P`; downstream minus upstream **squared** energy flux
divided by `j²` is

    F(h)=h²−w²−P(h/s+w).

Both unsquared fluxes are positive near rest, so the sign survives
and only CJ1's plus root applies. For cold compression at zero
field the downstream energy flux is too small. Heat changes the
momentum relation too; one cannot add energy at fixed j and s.

### Pressure-coordinate check

Write `a=e₀′`, `k=a′`, `X(P)=a/s` with primes in s. Then
`P′=sk>0` locally and `d(a²)/dP=2X`. Two integrations by parts give
the exact signed cold residual, also for negative P:

    F(a)=2∫₀ᴾ X(t)dt−P[X(0)+X(P)]
        =−∫₀ᴾ t(P−t) X_PP(t)dt,
    X_P=1/s²−a/(s³k),     X_PP=N/(s⁴k³),
    N=−3sk²+3ak+sa k′.

Differentiating the two shape powers and H gives at one
`k=K=1+4α/3`, `k′=C=28α/9+2 sin φ`, `k″=D=−4α/3+6 sin ψ`.
Thus `N₁=wG`, `N′₁=(4w−5K)C+wD` with CJ1's G. Using
`P=Kx+(K+C)x²/2+O(x³)`, `x=s−1`, yields

    F(a)=−N₁ x³/6+(N₁−N′₁)x⁴/12+O(x⁵).

This reproduces both residual coefficients. Since
`0=F(a)+(2a−P/s)χ+χ²`, the heat starts at `Gx³/12`, or at
`N′₁x⁴/(24w)` when `G=0`. The latter reduces to CJ1's quartic.

### Secant versus acoustic tangents

Set `q=1/j²`. The shock uses the negative secant of X corrected
by `−χ/(sP)=O(x²)`. Sonic flow at either endpoint instead needs
`q_s=(1/c_s²−1)/s²=−X_P+χ/(s³k)` since `c_s²=sk/h`.
Consequently `q−q_s` is `−wGx/(2K²)` upstream and `+wGx/(2K²)`
downstream to first order. Both tend to sonic flow at
`q=(w−K)/K>0`. Applying `V²=1/(1+s²q)` returns CJ1's defects
`±Gx/(2w)`. Along a right simple wave at rest, `dv/ds=c`;
differentiating `(v+c_s)/(1+v c_s)` gives `G/(2wc)`.
With `dR₊/ds=−2c` this checks [CR3](AST-CUBIC-STEEPEN.md#L174)
including the sign and factor two.

### Field controls and the double zero

For `α=1/137`, substitution bounds `G(0)` in `(1,1.02)` for
`w=3/2` and `(1.52,1.53)` for `w=2`. Hence the
[CP4 profile](AST-CUBIC-TARGET.md#L37) cannot flip the sign
(`2|sin φ|<1/√2`), but `φ=−π/2` flips it for both. At `G=0`,
`C=3K(K−w)/w`; the quartic changes sign with the two extreme
choices of `sin ψ` since its zero occurs at
`D=−(4w−5K)C/w`, between 0 and 3 for both masses.

As a further check at that simultaneous zero, `k‴(1)=200α/81`
and the same integral yields

    N″₁=−(K+5C)C+(5w−4K)D+w k‴(1),
    χ=N″₁ x⁵/(80w)+O(x⁶).

Indeed `X_PP(t)=N″₁ t²/(2K⁵)+O(t³)` there. Direct rational
substitution gives `−2<N″₁<−1` for the lighter bath and
`3<N″₁<4` for the heavier. These are fixed-field asymptotics.
There is no uniform nonzero defect over varying traces: near a
zero of G, `χ/x³` extends analytically with φ derivative
`cos φ/6≠0` at x zero. Holding ψ fixed, a curve `φ(x)` can
therefore cancel the heat exactly. This gives no formation claim.

With the proposed conversion, the singular divergence is
`+j[χ]δ_Σ` for the heat current and the opposite for the
[recoverable current](AST-CUBIC-APERTURE.md#L41). Full stress
remains conserved. This is a new surface production assumption;
positivity alone supplies neither a general entropy selection
theorem nor a continuation across interactions or contacts.
