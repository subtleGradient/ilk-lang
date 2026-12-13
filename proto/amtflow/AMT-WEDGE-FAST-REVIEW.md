# Independent review of AT114: forced fast roots

## Freeze

Review [AT114](AMT-WEDGE-FAST.md) analytically. Check the forced
events including slab boundaries and zero spatial gradient; derive the
scaled symbol directly; seek a real-root escape with either rate dominant,
mixed entries and full material recoil. Require persistence at finite
events, compatible amplitudes and a nonzero field variation. Flag any
extra constraints or physical conclusions the argument cannot support.
This is a mathematical falsifier under [relativistic admission](RELATIVITY.md).

## Verdict · passes under the stated principal-system assumptions

Reviewed blob `57fa16311eb0` after freeze `aabae7b`. On one fixed
nontrivial history, either the time matrix loses rank at nonzero R or
there are visible nonreal characteristics with unbounded imaginary
phase speed in the launch frame. The second conclusion does not follow
from rank loss alone.

### Forced events

Use [AT113](AMT-WEDGE-MASS-BIRTH.md) with both endpoint restrictions.
An interior nonzero R gives an open arc of β values there by local
submersion. Sard removes only a null set for the three maps together.
On a surviving level, λ is locally a quotient of smooth components
of R and dβ with nonzero denominator, including at the ends. In a
closed cylinder strictly enclosing the spatial support, λ vanishes on
the side and bottom. The factor T−t kills the top. Thus for every K
the positive maximum of `(T−t) exp(−Kt) |λ|` on this same compact
level is interior. Its log differential annihilates `ker dβ`, giving
`dλ=c dβ+Lλ dt`, `L=K+1/(T−t)`. If `P=∇β=0`, the pure λ rate
maps to zero in every independent argument: even mixed Hessian rows
cannot lift that kernel.

### An independent reduction to one quadratic

Otherwise use fixed units as in AT114, `ρ=β_t/|P|`,
`S=hypot(L,ρ)`, `(l,h)=(L,ρ)/S`, `p=P/|P|`, unit `n⊥p`.
For original amplitudes x,y the principal changes at `k=(−Sν,n)`
are `k∧[(x−cy)dβ−Lλ y dt]` and `λ y k`. The omitted `x dβ`
in δR has no amplitude derivative; the wedge Hessian correction
contains `k∧k`. Thus setting `a=S|P|(x−cy)`, `b=Sλ y` and
`ξ=S δlabels` gives the temporal map

    −ν(a p+b W+ξ) + (−h a+l b)n

with W the w axis and ξ embedded in label rates. The spatial map
is `(a n×p,b n,ξ⊗n)/S`. This congruence is invertible event by
event; no uniform inverse or uniform lower-order estimate is needed.
For bounded ν the mixed spatial terms are O(1/S), purely spatial
terms O(1/S²). Take a convergent subsequence of directions, ratios
and Hessians as K increases without bound.

In the limiting temporal metric H rotate `(a,b)` onto the orthonormal
directions `(-h,l)` and `(l,h)`. The columns become

    n−ν u,   −ν v,   −ν e_j,
    u=−h p+l W,   v=l p+h W

where the e_j span label rates. For ν nonzero eliminate the entire
last group **including v**. This projects the first column off
`span(v,e_j)` in H. Write g for the resulting Schur metric on
`span(n,u)`. If `m I ≤ H ≤ M I`, the same bounds hold for g:
minimize over the eliminated Euclidean-orthogonal directions.
The remaining bilinear polynomial and roots are

    g_nn − 2ν g_nu + ν² g_uu,
    ν = (g_nu ± i √det(g))/g_uu.

Thus `|Im ν| ≥ m/M` even at `l=0` or `h=0`, for either sign of h.
For the uncoupled electric unit metric with w weight μ² this gives
`ν²=−h²−l²/μ²`, matching the large-S limit of AT113.

### Return to finite events

Choose a small closed disk about the upper root with `Im ν > m/(2M)`.
The eliminated block tends uniformly there to ν² times a positive
matrix. Its inverse stays bounded, so the analytic scalar complement
converges uniformly too. Rouché on a boundary enclosing only that
simple zero gives a finite-event root with `Im ω > S m/(2M)`.
The first rotated amplitude must be nonzero. If a vanishes then
`δE=l b n≠0` since l is strictly positive at finite S; otherwise
`δB≠0`. This asserts visibility, not a uniform response magnitude.

Label gradients come from displacements and the pair variations
respect the differential identities by construction. Real timelike
transport cannot resonate on this disk. Dropping advected rows
requires their homogeneous principal elimination as specified in
[AT114](AMT-WEDGE-FAST.md); a sourced principal rate or independent
Gauss equation needs its own reduction. The test concerns direct
pair variation with bounded coefficients and uniform temporal
positivity in the specified foliation. It neither constructs a birth
nor tests all representations of R, other foliations, or a complete
relativistic material law.
