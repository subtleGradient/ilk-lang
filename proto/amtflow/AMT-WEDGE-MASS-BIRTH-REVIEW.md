# Independent audit of compact massive wedge birth

## Freeze · AT113

Check [AT113](AMT-WEDGE-MASS-BIRTH.md) against the proposed
[AT110 action](AMT-WEDGE-ACTION.md) in the constant bath frame.
Try to invalidate the common regular level, attainment and sign of
the weighted extremum. Recompute the transverse determinant in the
original scalar variables, retaining temporal gradients. Check both
mass choices, visibility and the purely temporal exception without
dividing by a possibly zero kinetic coefficient. Analytic falsifier
only; no evolution or nonlinear extension.

## Verdict · passes with an endpoint clarification

At `f4a18f1` the forced alternative holds. For each finite positive
μ, the spatial cost encounters singular time kinetics; the Lorentz
cost encounters singular time kinetics or a visible nonreal root.
The proof needs no uniform control of the temporal gradient.

### Level and maximum

Near an interior point with `R≠0`, β is a submersion, so the
image of a small open set with `R≠0` contains an open interval
(an arc for an angular potential). Remove the critical values of
the interior map and **both** endpoint restrictions. Sard excludes
only a null set even on these noncompact domains, by countable
charts. Missing an endpoint slice entirely is fine.

The final restriction is optional for continuous λ. It closes a
minor gap if smoothness is assumed only for R and β: on the whole
selected level some component of `dβ` is locally nonzero, so λ is
locally the smooth quotient of matching components of R and `dβ`.
No bound on λ at critical points elsewhere follows or is needed.

Intersect the level with the closed slab and a closed ball strictly
containing the support cylinder's spatial section. This compact set
contains a positive witness for `W=(T−t)e^(−Kt)|λ|`. On the side
and bottom, R vanishes and `dβ≠0`; on top the weight vanishes.
At a maximum the covector `d log W=dλ/λ−(K+1/(T−t))dt`
annihilates `ker dβ`. Thus `dλ=c dβ+Lλ dt` with the stated
positive L, regardless of the sign of λ. This argument never
requires t to vary along the level.

### Direct determinant check

Write `dβ=(p₀,P)`, `dλ=(q₀,cP)`, `D=q₀−cp₀=Lλ`,
and take `k=(−ω,n)` with unit `n⊥P`. For original amplitudes
`(x,y)=(δλ,δβ)` the principal two-form is `k∧(x dβ−y dλ)`;
the quadratic wedge correction vanishes since `k∧k=0`.
The mass term sees only `λ y k` at derivative order. Hence with
`A=|P|²(ω²−1)` and `M=μ²λ²(χ ω²−1)` the pencil is

    [ A+p₀²       −cA−p₀q₀   ]
    [ −cA−p₀q₀     c²A+q₀²+M ]

    det = A D² + (A+p₀²) M.

The time matrix has determinant `χ μ²λ² |P|²`. For χ zero
the velocity direction `(c,1)` costs nothing, yet its spatial
variation produces `δE=D n≠0`. For `P=0` either completion
loses the x velocity, while x alone gives `δE=−p₀ n≠0`
at unit amplitude. Indeed the determinant then reduces to
`p₀² M`, not a regular quartic. This case is geometrically
possible: `β=t`, `λ=t f(x)` for a nonzero smooth spatial bump
has purely temporal R on its support. This is a kinematic example,
not a solution. Kinetic rank loss alone does not rule out a
constrained formulation.

For χ one and `P≠0`, the time matrix is positive definite.
Factoring out `λ²(ω²−1)` leaves
`|P|²[L²+μ²(ω²−1)]+μ²p₀²`. Taking `K>μ` makes the second
root `ω²=1−L²/μ²−p₀²/|P|²` strictly negative. Vanishing magnetic
increment would require `x=cy`, leaving electric increment
`D y n`; only the zero amplitude hides both. Thus the unstable
branch is visible in F. This tests the frozen two-scalar symbol,
not existence of a driven history or a continuation through rank loss.
