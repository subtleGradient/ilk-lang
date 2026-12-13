# Is the large-stretch failure forced by every orientation coupling?

## Freeze AT53

Challenge [AT52](AMT-REFERENCE-EXIT.md) by distinguishing extensive
stretch from the directional second moment of an initially isotropic
set of material lines. Derive the directional law before inserting
it into [AT47](AMT-ENTROPY-COMMUTATOR.md). Require no eigenframe
choice, denominator modification, fit or hard cutoff. Test uniform
first and second physical strain derivatives at arbitrary distortion,
the local constitutive work, cold onset coefficient and the *full*
weak-field frozen margin. Distinguish a bounded principal response
from a bound on spatial gradients or nonlinear continuation.

## Result · the first curl survives without the extensive stretch factor

One alternative has a weak frozen causal neighbourhood independent
of accumulated reference distortion. It gives **one fifth** the
leading AT47 curl for the same κ. The distinction is physical:
does each material line contribute in proportion to its squared
length, or does each original direction get equal weight regardless
of its new length? The sources have not selected either response.

### 1. Change the physical observable before varying the energy

Use the original material metric of [AT47](AMT-ENTROPY-COMMUTATOR.md).
At a label consider unit spatial directions ω uniformly distributed
in that metric. This is a deterministic isotropic integral, not a
population of fibers with fitted directions. Let F be the map from
reference increments to orthogonal material rest separations.
The squared-length-weighted dyad has mean `F Fᵀ/3` in original
orthonormal coordinates. Removing volume dilation and multiplying
by three gives A. For the alternative take instead the **unit**
direction of each deformed line:

    p=Fω/|Fω|,          M=⟨p⊗p⟩_ω.

This is well defined for every invertible F. By polar decomposition
and isotropic averaging it depends only on A: take `F=A^(1/2)`
in the integral. It is smooth on positive A, trace one, positive
and bounded by identity. No continuation at a collapsed map is
implied. No sampled orientations or new memory are needed. M
is not `A/tr A`: normalizing the average is not the same as
averaging the normalized directions.

In the [AT47 energy](AMT-ENTROPY-COMMUTATOR.md#1-what-is-added-and-what-is-recoverable)
replace J by

    J_dir=κ h² ax[M,B],     h=n−1,     C=log B.

Everything else in the energy, action and curl orientation is the
same. This is **OURS**, a new constitutive law, not a numerical
cap applied during the failed history. Keep κ fixed when comparing
responses.

### 2. Uniform derivatives and reciprocal work

For a left increment `δF=P F`,

    δp=(I−p⊗p)P p,
    δM=⟨δp⊗p+p⊗δp⟩.

These derivatives are bounded by `|P|` and `2|P|` respectively.
More generally for a left factor `U(z)` with `U(0)=I`, write
the varied direction as `U(z)p/|U(z)p|`. On `‖U−I‖<1/2` its
denominator is greater than 1/2 by the triangle inequality.
Its first and second derivatives at zero are bounded by constants
times `|U′|` and `|U″|+|U′|²`, uniformly in the original map.
This is a proof neighbourhood for differentiation, not an imposed
lower bound on a physical length. For a principal label variation
in a fixed rest tetrad the inverse spatial label gradient changes
by left multiplication by the inverse relative label increment;
the rest projection also multiplies on the left by the boost
stretch. Both factors and the tetrad change have bounded derivatives
near the identity in physical gradient and velocity increments.
Thus no unbounded condition number of F enters the principal
variations. An isotropic rescaling of F has zero effect.

For a symmetric virtual stretch P, let `G_M` be the symmetric
derivative of W with respect to M. The additional rest momentum
flux from the original direction dependence is now

    −2 sym(G_M M) + 2 ⟨(p·G_M p) p⊗p⟩.

Indeed its contraction with P is `−G_M:δM`; its trace vanishes.
Use this **instead of** the old `−2 dev sym(G_A A)`. The angular
fourth moment here is reconstructed from F, not a new evolved
tensor. The G_B reaction differentiates J_dir at fixed M and the
entropy conjugate differentiates at fixed M,B. The [AT45 time
projection](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
is unchanged because the reference metric is advected, not relaxed.
The full metric current remains symmetric, with rest energy
`e₀+W` and flux `−E×H`. No bath recoil is needed.

### 3. Same test drive, different signed coefficient

At A identity, for symmetric trace-free `δA` use `P=δA/2` and
`⟨ω_i ω_j ω_k ω_l⟩=(δij δkl+δik δjl+δil δjk)/15`. Hence

    M=I/3+(A−I)/5+O(|A−I|²).

In the [AT47 jets](AMT-ENTROPY-COMMUTATOR.md#3-exact-early-time-shape-jets),
the higher terms in M commute with A by isotropy. Their commutator
with B therefore involves `B−A=O(t³)` and is at least order
seven. Thus `[M,B]=t⁶[S,T]/(60τ)+O(t⁷)`. Repeating the same
curl differentiation with the scaled leading J gives

    b(t,0)=κ ε³ δ t¹² ẑ/(990τ)+O(t¹³).

The commuting-shape and zero-coupling controls stay zero. This
changes the physical amplitude without a new adjustable threshold.
It **still fails** the [AT48 velocity sum](AMT-ENTROPY-VELOCITY.md)
if imposed on the test motion.

### 4. Full weak frozen symbol, not just the selected pole

Take the [AT47 coupled pencil and constraint reduction](AMT-ENTROPY-COMMUTATOR-MARGIN.md)
in the instantaneous inertial rest frame, both masses and fixed
finite κ. The only changed principal terms come from the second
variation of `−J_dir·b_rest`. Let `r²=h²+tr C²`, z denote a
velocity and deformation-gradient increment and w the electric
and magnetic increments in the fixed tetrad. The physical field
background has norm f. The lab coefficient j including the
magnetic boost projection satisfies, with constants now independent
of **all** positive unimodular A,

    |j|≤c|κ|r³,    |j′[z]|≤c|κ|r²|z|,    |j″[z,z]|≤c|κ|r|z|².

Use `[M,B]=[M,B−I]` and §2 for the product derivatives. Therefore
the mixed term `−2j′[z]·w` and the material term `−j″[z,z]·field`
obey the same orders as in the bounded-A estimate. No pure field
block changes. In particular at r zero they vanish even when the
background gauge field is nonzero.

For clarity, on null gradients `P=σ v⊗l`, `g=σ l×e`, normal l
unit, `σ=±1`, the full action Hessian obeys

    N ≥ (μ₀−c₁ f²−c₂ |κ| r f)|v|² + (l·e)² + r²|e|²/2
        −2r(c₃ f+c₄ |κ| r)|v||e|.

Here `μ₀=(1/2−4α/3)/2>0` is a lower mechanical gap on a small
neighbourhood; the unchanged optical diagonal follows from
`I−L≥r²I/2` and `L⁻¹−I≥r²I/2`. Thus for sufficiently small
r,f one has `N≥μ₀|v|²/2+(l·e)²+r²|e|²/4`. The radii can
depend on κ but not on A. The same derivative bounds maintain
positive kinetic and gradient blocks after the constant rank-one
null correction of the [margin proof §3](AMT-ENTROPY-COMMUTATOR-MARGIN.md#3-constraints-and-support).
The first-order null energy decomposition there then bounds
both signs of the flux and yields finite η support. The curl
and Gauss constraints, the invertible moving restriction and
the stationary offset decomposition use the same transported
shapes as before, not an independent evolution of M.

For uniformity of that last statement measure reference variations
by a relative stretch `δA=P A+A Pᵀ` with trace-free P of least
Frobenius norm. Every tangent has such a representation (one
choice is `P=δA A⁻¹/2`). This quotient norm makes the compatible
injection uniformly bounded, and the B block together with the
density variation gives its uniform lower bound on rank-one
gradients. Independent reference offsets enter through the same
bounded left derivatives of M. No uniform Euclidean condition
number of raw A entries at extreme aspect ratios is claimed.

In particular on [AT52's pole](AMT-REFERENCE-EXIT.md) the dangerous
factor `t−1/t` becomes a difference of two eigenvalues of M of
magnitude at most one. Its squared mixing is at most `κ²δ⁴`
against a positive margin of order `δ²`. This changes a continuum
prediction before any solver is chosen. It does not bound higher
spatial derivatives of the deformation or prove nonlinear
continuation. The frozen test is against η, not the full PP
optical law. Analytic deduction after `df0d3f3`.
