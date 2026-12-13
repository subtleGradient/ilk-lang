# Can rotation inertia protect a compact birth?

## Freeze AT113

Extend [AT112](AMT-WEDGE-BIRTH.md) to the massive direct
pair in [AT110](AMT-WEDGE-ACTION.md). Test regular β levels
and weighted extrema of λ under compact cold one-form data.
Seek a necessary event exceeding every fixed electric-to-rotation
bound and compute the actual coupled two-scalar principal roots
there, including temporal β gradients and singular kinetic
alternatives. Distinguish the two mass completions and do
not infer access for an unrelated constitutive law. Analytic only.

## Result · no finite mass protects the direct two-scalar start

For the [AT110](AMT-WEDGE-ACTION.md) action with positive
finite μ, a smooth localized birth must encounter either a
singular time kinetic matrix at a nonzero one-form or, for
the Lorentz completion, a nonreal visible principal frequency.
This is a restriction on any such history, not just a bad
configuration found in jet space.

### 1. A weighted extremum on a potential level

In the constant bath frame let `R=λ dβ` be smooth on
`[0,T]×ℝ³`, with `R(0)=0` and uniformly bounded spatial
support of R. The potentials need not have compact support,
nor must λ vanish wherever dβ is zero. Require global real
λ and smooth scalar β (a circle-valued β also works with
the angular differential). Suppose R is nonzero somewhere
in the interior.

There λ and dβ are nonzero. Choose a regular value y of β
on the interior slab attained in this neighbourhood, also
regular for β on both endpoint slices, by Sard as in the
[independent review](AMT-WEDGE-MASS-BIRTH-REVIEW.md). On this level
λ vanishes at time zero by `λ dₓβ=0`; at interior times it
vanishes outside the spatial support cylinder because dβ is
nonzero. For any `K>0` maximize

    (T−t) exp(−K t) |λ|

on `β=y` in the closed cylinder, with radius strictly larger
than the support radius. A positive maximum exists away
from every boundary. Differentiation along the level gives

    dλ=L λ dt + c dβ,       L=K+1/(T−t)>K.

The logarithmic derivative is used only at the nonzero
maximum. Thus `F=dλ∧dβ=L dt∧R`, or `B=0, E=L r`.
If r is nonzero the ratio exceeds any prescribed finite
bound by choice of K. These are events in a **fixed**
history, not changes of its evolution. If r is zero then
dβ is purely temporal and the kinetic degeneracy below applies.

### 2. Check the coupled modes at the forced event

Put `p=dβ=(p₀,P)` and choose a unit spatial n perpendicular
to P, with phase `k=n·dx−ω dt`. Use the invertible shift
`a=δλ−c δβ`, `b=δβ`. The principal variations are

    δF=k∧(a p−b L λ dt),        δR=b λ k.

Hence `δE=−ω a P+(b L λ−a p₀)n`, `δB=a n×P`. The
quadratic form is

    |P|²(ω²−1)a²+(b L λ−a p₀)²+μ²λ²(χ ω²−1)b².

At `χ=0` the time matrix lacks the b entry, equivalently
the spatial Gram matrix loses rank when B vanishes. At
`χ=1` it is positive definite unless P is zero. For `P≠0`
and χ one the determinant is

    λ² (ω²−1) [ |P|²(L²+μ²(ω²−1))+μ² p₀² ].

The extra root satisfies `ω²=1−L²/μ²−p₀²/|P|²<0`
for `K>μ`, irrespective of the temporal gradient. A
nontrivial null vector changes F: zero δB requires a zero,
then zero δE requires b zero. This is a growth rate
proportional to spatial frequency in the frozen symbol.
For P zero the a time coefficient vanishes while a spatial
increment in λ changes F because `p₀≠0`. This is not a
regular two-scalar kinetic system even though R is nonzero.
A constrained transition would need its own continuation law.

The argument applies on arbitrarily short intervals containing
nonzero R. Boost the bath and initial slice together. It
does not prohibit a pre-existing background, independent
temporal fields, charts without a global potential level,
or changed principal dynamics. It does not yet transfer the
forced event to every [AT111](AMT-WEDGE-PENCIL.md) nonlinear
symbol: `p₀/|P|` need not be bounded along the extrema.
Analytic deduction after `57aa277`.
