# Can a supersonic rigid profile start from a quiet exterior?

## Freeze AT207

For the [AT206 supersonic gap](AMT-NULL-PHASE-DRIFT.md)
use the direction of translation as a spatial evolution
coordinate for the reduced acoustic rows only. Test
compact or fast-decaying incoming tails up to light.
Account for the distinguished clock's field-axis reaction
even at zero clock gradient. Seek a quantitative tail
condition or identify an inhomogeneous obstruction.
Do not impose an elliptic gauge solve as physical time
evolution. Analytic only.

## Result · a rigid profile cannot have a quiet half-space

For **every** fixed `1/√3<V<1`, even arbitrarily close
to light, the smooth rigid profile is zero if its
perturbations vanish in one longitudinal half-space
under the regularity hypotheses below. The same proof
excludes a class of superexponential tails, and extends
to `0≤V<1/√3` by a different scalar estimate. It
does not cover the sonic speed or ordinary exponential
tails. No assumption that the gauge field vanishes
whenever the clocks are aligned is used.

### 1. Reduce the exact equations to inequalities on a given profile

Use [AT206's coordinates](AMT-NULL-PHASE-DRIFT.md#1-identities-and-uniform-control),
with x the longitudinal variable, `D=1−V²`, `d=1−3V²`.
Let g collect the spatial clock gradients and F the
laboratory two-form entries. Assume a smooth solution
in a compact regular constitutive neighborhood of rest
with bounded first and second spatial derivatives of
these entries. Compact perturbations strictly in the
domain satisfy these hypotheses. The two-form satisfies
the exact linear closure equation even at finite amplitude.
In the divergence equation subtract the linear Maxwell
effort. The remainder is cubic in F with smooth dependence
on g since the action correction is `R/(1−W)`.
The gauge source has at least two spatial perturbation
gradients: the three exterior dt factors coincide.

Apply the ordinary flat exterior derivative to the
Maxwell divergence equation and use closure, then
replace laboratory time derivatives by `−V∂x`.
The resulting wave operator on each component has
absolute residual bounded as follows:

    |(D ∂x²+Δ⊥) F| ≤ C (|F|+|g|).

Indeed two derivatives of a cubic leave at least one
field factor, and one derivative of the gauge source
leaves a gradient factor. Derivatives on the periodic
coefficient are bounded by its smooth derivatives and
the clock gradients. This is an inequality on a known
smooth profile; C may depend on the profile's derivative
bounds. It is not an estimate replacing the principal
symbol in the physical evolution.

For each reduced clock write

    (d ∂x²+Δ⊥) ψ_i = R_i,       |R_i|≤C (|g|+|F|).

The sign of R_i is immaterial here. The pressure
current beyond the linear term is quadratic in g,
so differentiation leaves a gradient. The four-form
exchange contains F. The distinguished-axis current
is of order six in F, so its divergence retains field
factors even when g vanishes. This last term obstructs
a homogeneous scalar-only uniqueness argument. The
operator on ψ follows directly from the cold acoustic
speed and the actual traveling ansatz. All these
bounds are exact at the stated regularity, without a
small derivative assumption.

### 2. A common spatial weight

Orient x so the quiet end is positive. First suppose
F,g vanish for `x≥b`. Use a smooth cutoff χ from
zero to one in `l<x<l+1` with `l+1<b`. On this slab
through b take a strictly increasing strictly convex
quadratic weight φ with `φ′≥1, φ″=1`. Denote the
L² norm after multiplication by `exp(τφ)` by N.

For `P_A=A∂x²+Δ⊥`, `A>0`, and compactly supported
test w the basic estimate is

    τ^(3/2) N(w) ≤ (2A)⁻¹ N(P_A w).

Indeed for `u=exp(τφ)w` the conjugate splits into
symmetric `S=P_A+Aτ²φ′²` and skew
`K=−Aτ(2φ′∂x+φ″)`. The cross term in the squared
norm is

    4A² τ ‖u_x‖₂² + 4A² τ³ ‖φ′ u‖₂².

There are no transverse commutators. The same proof
works on a positive half-line with `φ′≥1` there.
Apply it to `χ F` at `A=D`.

For d negative write the clock equation as a first-order
system in g with x as evolution variable:

    |d| ∂x g_x − div⊥ g⊥ = −R_i,
    ∂x g⊥ − ∇⊥ g_x = 0.

This uses only gradient compatibility. The matrices
are symmetric, with positive longitudinal matrix
`diag(|d|,1,1)`. After conjugation, integration against
the weighted unknown kills the unweighted derivative
terms and leaves the signed term from `−τφ′`. Thus

    τ min(|d|,1) N(χ g) ≤ N(χ R)+C_d N(χ′ g).

For d positive instead use the elliptic estimate on
the scalar gradients **after** differentiating their
equation. Here one must not bound a differentiated
quadratic current by g alone. Instead, for smooth
profiles with bounded second derivatives,

    |∇R|≤C (|∇g|+|g|+|F|+|∇F|).

The elliptic estimate also controls `√τ N(∇w)`:
the cross term controls `√τ ‖φ′u‖₂` with an extra
factor τ, while integration of `−⟨u,Su⟩` gives
`A‖u_x‖₂²+‖∇⊥u‖₂²` after adding `Aτ²‖φ′u‖₂²`.
Using `‖Su‖₂≤N(P_A w)` proves the stated gradient
control for `τ≥1`, including the conjugation derivative.
Use this for both `χ g` and `χ F` to absorb the
first derivatives. The constants may diverge at sound
or light; the proof does not take either endpoint.

### 3. Strip the tail

Assume g,F and their first two derivatives are square
integrable on each finite longitudinal slab. The
estimates extend by transverse cutoff and density.
For large τ, adding the appropriate two estimates
and absorbing the bounded residuals gives

    N(χ g)+N(χ F) ≤ C_l exp(τ φ(l+1))

because the remaining commutators contain only fixed
cutoff derivatives times unweighted profile entries or
their first derivatives on the transition strip. On
any closed slab strictly to its right division by the
minimum weight and passage to infinity give zero.
The left edge l is arbitrary, proving the claim.

More generally use `φ=(x−l+1)²/2` on `x≥l` and assume
`exp(τ x²)` times the entries and their first two
derivatives are in L² on the positive end for every
τ positive. An upper cutoff then passes to infinity
at each fixed τ before the same argument. This is a
sufficient faster-than-Gaussian condition, not an
exclusion of every fast tail. For the supersonic case
one can drop weighted second derivatives if the other
terms justify the same cutoff limit.

The slice and drift refer to the exterior apparatus
transported under joint boosts. This spatial uniqueness
argument does not impose an instantaneous field solve,
establish temporal stability or rule out a changing
shape. Analytic deduction after `130ff89`.
