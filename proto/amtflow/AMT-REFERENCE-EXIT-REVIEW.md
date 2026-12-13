# Independent audit of compact access to the bad pole

## Analytic freeze

[AT52](AMT-REFERENCE-EXIT.md), working blob `10947283` (claim visible
before freeze). Test [AT47](AMT-ENTROPY-COMMUTATOR.md) with physical
η, c=1, either mass, fixed positive relaxation time and either sign
of fixed finite nonzero κ under the [relativistic gate](../../.tasks/task-shatter-relativity.md).
This is a falsifier of our candidate, not source admission.

* Demand a compatible compact plateau from cold rest. Check exactly
  which [AT51](AMT-REFERENCE-PREPARE.md) estimates are needed, their
  order of limits, symmetry and errors at both endpoints.
* Reconstruct proper rates, energy exchange, signed curls, scaled
  principal and source terms, uniform lifespan and overlap for gluing.
  Reject derivative loss, imposed interior field data or uniformity
  assumed in the large exterior map.
* Require a strict constrained negative light test with positive
  kinetic form, not a failed bound. Check rest, κ zero and reversed
  sign, and identify what is proved at first failure.

Exact algebra and controlled limits only. No campaign or continuation
of a failed physical evolution.

## Verdict after `d155bb4` · passes as a forced counterexample

The actual terminal center has **exactly zero field but generally
not B identity**. In fact the specified monotone preparation leaves
a strict transverse split. The ideal endpoint and the open negative
sign suffice. The conclusion is failure by a finite deadline, not
admissibility of the path up to its last point.

### Plateau and handoff

Use `D=diag(log t,−log t,0)/2`, transition φ increasing from 0 to 1.
Since `curl(x×Dx)=−3Dx`, the radial curl cutoff realizes the affine
generator in its core and is equivariant under all three coordinate
half-turns (proper rotations). For desired final ball radius R choose
core radius greater than `√t R`: the backward path to slow time σ is
`exp((φ(σ)−1)D)y`. The lab Jacobian is one throughout preparation.
At handoff the velocity vanishes, proper label density ρ is one and
the rest shape A is exactly `exp(2D)` there. These statements also
hold for finite preparation time. The entire map, including its
exterior transition, is fixed before slowing it.

I use [the reviewed AT51 estimate](AMT-REFERENCE-PREPARE-REVIEW.md)
including the boosted offset: rest flux is bounded using
`‖X‖+‖v‖ ‖J‖`, not lab flux alone. At fixed δ it gives on all space
`C=log B,ζ−1=O(ε)` and lab flux `X=O(ε²)` in any chosen fixed
Hᵏ, k≥4. At rest `j=O_δ(ε³)` and `Y=O_δ(ε²)`. Neither a bound
uniform in t nor convergence in a fixed radiation volume follows or
is needed. The ideal replacement is a comparison solution only.

### Center: exact controls and their limitation

Uniqueness with rotation-equivariant data forces both field vectors
and velocity to vanish at the origin, and both shapes to be diagonal.
No common nonzero vector survives the half-turns, even for an axial
vector. This uses spatial symmetry of **both** stages, not vanishing
incoming radiation. The central worldline has bath clock and no
triad rotation. For diagonal rates dᵢ there,

    (log Bᵢ)' = 2(dᵢ−mean d) − (Bᵢ−mean B)/τ,
    (log Aᵢ)' = 2(dᵢ−mean d),
    n' = −n Σdᵢ + Q/Θ,    Q = α n² |dev B|²/(2τ).

Here subscripts denote diagonal entries. These follow from the
zero-field mobility and `ρ Θ ζ'=Q`. For ideal data and `d=(g,0,0)`
the last two B entries agree, so `log B₁=2l` gives the stated
`l'=2g/3−(exp(2l)−exp(−l))/(3τ)`. Put
`uᵢ=∫exp((s−1)/τ) fᵢ(s) ds`, so `0<u₁<u₂`. The endpoint Jacobian
has determinant `2(u₁−u₂)/3`; the exact local controls begin with

    a = −δ u₂/(u₂−u₁) + O(δ²),    b = δ u₁/(u₂−u₁) + O(δ²).

Thus compression precedes partial unloading. Production starts at
second order; the target fixes n, not ρ. With `G=a+b` the final A
entries are `t exp(4G/3), exp(−2G/3)/t, exp(−2G/3)` on either path.

For the actual path set `r=log B₂−log B₃`. During preparation

    r' + c r = −ε φ'(εs) log t,
    c = ∫₀¹ exp(u log B₂+(1−u) log B₃) du / τ > 0

in elapsed bath time s. The right side becomes zero throughout
stage two. The integrating factor makes r strictly negative at any
finite endpoint after the transition. Also ζ increases during
preparation. Two planar bumps do not give the ideal reset on the
actual history. This is consistent with AT52's use of continuity.

### Scaled prescribed PDE and spatial gluing

Let `a₀=w−αN²`, `b₀=1/q−q`. Then
`δ(t−1/t)=√(2a₀ b₀/δ²)/|κ|` tends smoothly to
`2√(m+1−α)/|κ|`. Solving the positive quadratic for δt gives a
smooth bounded constant background for `A_*=δA`. Its limiting
singularity as a matrix is harmless: only the linear transport of A
and polynomial dependence on it enter these prescribed equations.
No inverse of the limiting shape is taken. The fixed spatial cutoff
gives `v=δV` with V smooth down to zero by the endpoint theorem.

Write `H_*=(n−1)/δ`, `C_*=C/δ`, `j_*=j/δ²`, `X_*=X/δ²`.
With `θ=∂·u`, `D₀=∂s+v·∇`, the exact density row is

    D₀ H_* = (−n θ + Q/Θ)/(Γδ),    θ/Γ = div v + D₀ log Γ.

In the shape row `D₀ C_*=2 dev sym ∇V−C_*/τ+O(δ)` in canonical
boost axes. Indeed the projected gradient starts with δ∇V, the
rotation commutator vanishes at identity, and the bare proper log
relaxation is `−dev exp(C)/τ`. To verify the remainder, use

    J/δ² = κ H_*² ax[A_*, ∫₀¹ exp(uδC_*) C_* du].

The lab Legendre offset is smooth linear in J, including the electric
offset from `Γ J×v`. Thus `X_*=S⁻¹(Y_*−j_*)` is bounded, as are
rescaled rest fluxes. At fixed rest flux `J_B,J_n=O(δ)` and
`L_B,L_n=O(δ)`; hence wave corrections to either conjugate are
`O(δ³)` and `Q=O(δ²)`. Temperature tends to `m+1`. These orders
factor smooth powers on bounded scaled sets, including after scaled
state differentiation.

For either lab flux f,
`−curl(v×f)+P_v f=v·∇f−v div f`. Thus the extended time equations
are `∂s X=(−curl H_lab,curl E_lab)−v div X` componentwise in the
two fluxes. Each divergence satisfies homogeneous continuity, even
in this compressive drive. The exact effort equation is

    S⁻¹ D₀ Y_* = (−curl Y_*₂,curl Y_*₁)
                 + S⁻¹[(D₀ S) X_* + D₀ j_*] + P_v X_*.

Here the two effort subscripts label triples. Substituting the
material rows into `D₀ j_*` and `D₀ S` costs no unknown spatial
derivative; `D₀ A_*=O(δ)` on bounded sets. The time form is positive
since `S=I+O(δ)`; the curl symbol is symmetric by skewness of the
cross product. At zero the material rows reduce to forced linear
ODEs (`∂s H_*=−div V`), followed by vacuum curls forced by
`∂s j_*`. The smooth limiting solution bounds a regular neighbourhood
on `[0,1]`. Subtract constant backgrounds and apply local symmetric
hyperbolic continuous dependence in Hᵏ on a finite cover of that
interval, using smooth prescribed coefficients. This establishes
uniform existence without a long-time estimate in scaled variables.

For any unit direction, speeds are bounded by `|v|+‖S‖` by the
symmetric Rayleigh quotient, hence below two. Beyond distance two
from the fixed drive support the constant-extension solution is
trivial through time one. Choose R with **strictly more** clearance,
and splice in the static actual map on the open unperturbed annulus.
There `n=1,B=I,X=0` kills polarization and wave work for arbitrary
static A. The maps agree on the overlap, so neither label mismatch
nor a distributional curl is introduced. This glue is for ideal data
only. For fixed δ the glued solution has finite smooth deviations;
continuous dependence now applies to the true AT51 handoff on all
space, with ε chosen last. In particular the actual terminal error
can be made smaller than any fixed δ-dependent strict margin.

### Signed pole, force and stopping

In the [loaded pencil](AMT-ENTROPY-COMMUTATOR-MARGIN.md) use normal
1, displacement p along 2 and potential z with `e₂=λz,g₃=z`.
At the ideal endpoint `δn=0`, `[δA,I]=0`, `δB₁₂=p`, so
`δJ₃=κδ²(A₁−A₂)p` in AT47's axial convention. The action contributes
**minus** twice this times z to the Hessian. At speed one the form is

    a₀ p² − 2κδ²(A₁−A₂)pz + b₀ z².

Its minimum at z one is `b₀[1−2(1+O(δ))²]`, strictly negative.
Changing κ's sign reverses the preferred p. At the actual diagonal
center the common variation instead gives
`δJ₃=κ(n−1)²(A₁B₂−A₂B₁)p`, including `[δA,B]`. The optical entry
is `1/L₂−L₃`. J itself and the background field still vanish;
electric displacement is transverse. All entries converge at fixed δ,
and the ideal kinetic blocks `w I,I/q` remain positive under the
perturbation. Thus the full symmetric temporal-gauge pencil has a
kernel above one by continuity to large speed. Its electric row
`λ δd_lab=−e₁×δH_lab` enforces Gauss, magnetic flux is a curl,
and a nonzero speed excludes pure gauge and stationary offsets.
This is a physical rest-frame violation, invariant under joint boosts.
At κ zero the stretch prescription is unavailable and mixing vanishes;
with no drive cold rest retains vacuum light contact.

Use the [full two-shape stress](AMT-ENTROPY-COMMUTATOR.md) and
`f=div T`. The projection `u·f=−ρΘ Dζ−G_B:Z=0` gives positive-sign
power `f⁰=v·f_space`; its space integral is the rate of excess bath
energy by finite propagation. As in the [helical audit](AMT-REFERENCE-HELIX-REVIEW.md),
tabulate spatial forcing and supply this power at the evolving velocity.
Fixing all four components under perturbation could impose an extra
constraint. Compact motion does not require the supporting force to
vanish on the last slice; a smooth short prescribed extension and
later source cutoff suffice if compact time support is wanted.

The bounded-A local margin covers sufficiently slow preparation at
each fixed map. On stage two consider the infimum of times with any
strictly negative null direction over space, unit normals, both signs
and normalized amplitudes, stopping sooner for any other failed gate.
The negative set is nonempty on the auxiliary path; finite propagation
and continuity allow a boundary of mere contact, not necessarily a
first strictly negative instant. No earliest location or uniqueness
of free evolution is needed. The prescribed system supplies forced
identities and a deadline for failure, not a causal trajectory through
the bad pole or a free-release prediction.
