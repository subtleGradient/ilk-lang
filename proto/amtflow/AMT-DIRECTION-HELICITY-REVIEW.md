# Independent audit of cold-launch helicity

## AT68 analytic freeze

Review [AT68](AMT-DIRECTION-HELICITY.md), draft blob `c6212bb555be`,
on oriented whole-space bath slices. Reconstruct the cold weighted
wave moment, improper rotation and translation signs. Reject if the
growing mode can vanish for the chosen witness, self terms survive
in the sum, or overlapping source translations can exhaust the
signed moment. Require a nonzero **integral** for fixed separated
data, with smaller nonlinear error for each forcing protocol.
Check exactly when the projected wedge becomes a spatial curl and
whether gauge or chart freedom can restore a regular single pair.
Mathematical falsifier only; no physical admission or campaign.

## Verdict · passes in the directional comparison

### Cold moment

In [AT57](AMT-DIRECTION-EMISSION.md) the term linear in β in
`M_z` has coefficient

    (8κτ/5) ∫ u² f² ds ∫ (x−y) ψ d³x.

The two spatial integrations by parts give a plus sign; the
mixed derivative of `(x+y)²(x−y)` is `2(x−y)`. Both integrals
are positive, so fix κ nonzero, τ positive and sufficiently small
nonzero β. Returning the linear material to rest does not cancel M.

Write `⟨F⟩±=∫ exp(±σ n·x) F dx` and `N v=n×v`. Compact support
at each finite time gives `⟨curl F⟩±=∓σ N⟨F⟩±`. With `A_t=d₄`
and cold data, induction gives `b₄=curl A` and `div A=0`.
Thus `W=⟨A⟩+` is transverse. Directly from the two flux equations,

    W″=σ N(−σ N W+⟨J₄⟩+),
    W(t)=∫₀ᵀ sinh(σ(t−s)) N⟨J₄(s)⟩+ ds       (t>T).

The σ in the forcing cancels the Green function denominator.
The growing coefficient G tends to `N M/2` for σ down to zero,
nonzero for unit n perpendicular to M. Fix such a small positive
σ before increasing t. There is no claim of growth at σ zero.

### Signed integral outside the overlap region

Use `Q=δ N−n⊗n`, `δ=±1`. Both maps reverse orientation and send
n to −n. Conjugating both scalar Hessians conjugates their
commutator, so its axial representative transforms by `−Q`.
The curl supplies a second determinant factor in the wave source:
the transformed potential B is polar, its curl axial. Consequently
the two individual helicities sum to zero even if neither vanishes.
For separation beyond twice the linear support radius the local
quartic source is additive. The two mixed integrals agree by curl
integration by parts, giving `2 C_t(z)` with the translation as
in AT68.

In the correlation integral substitute `y=x−z`, so the weight on
y is **negative** in the exponent. Finite support permits exchange
of integrals even for the auxiliary overlapping translations:

    ∫ exp(σ n·z) C_t(z) dz
      = W·σ N⟨B⟩− = σ W·N Q W = −δ σ |W|².

For any fixed `D≥2R`, the absolute contribution inside D is at most

    (4πD³/3) exp(σD) K [‖A(T)‖₂+(t−T)K],   K=√(2ℰ₄).

Indeed the post-drive energy bounds both `A_t` and `curl B` in L².
Eventually `|W|≥|G| exp(σt)/2`, so the exterior weighted integral
strictly has sign `−δ`. Positivity of the weight forces that sign
at some finite translation outside D. The two signs may use
different translations. No overlapping nonlinear launches enter.

### Transfer to the actual slice

Fix that t and z. For either protocol let P be the summed fourth
potential and `q=curl P`. The fixed-interval field error bound
`L |ε|⁵` in L² for each lab entry gives potential error at most
`t L |ε|⁵` by time integration. Bianchi gives the exact curl even
if the actual electric field is not transverse. Hence

    |H−2 ε⁸ C_t(z)| ≤ L (‖P‖₂+t ‖q‖₂) |ε|⁹ + t L² |ε|¹⁰.

This preserves sign for either sign of sufficiently small nonzero
ε. Only the coefficient argument needed arbitrarily late times.

For the gradient launch use AT57; higher material orders need not
stop. For [AT63](AMT-DIRECTION-STILL.md) prescribe the summed first
velocity times ε. Its first shape and memory variations are identical,
which suffices for the quartic source. The transported effort estimate
allows a different L. The required spatial `div T_total` can include
reaction after T; lab power is velocity dotted with force. Zero
velocity then means zero power, not zero reaction.

Only the latter construction guarantees a constant material normal
on the whole observation slice. The [projector](AMT-CHANNELS.md#L62)
then restricts to the identity spatially, with zero tangential
derivative, also at a one-sided free restart. For any global regular
velocity R with `curl R=γ b_lab`, constant `γ≠0`, compact support of
the actual potential allows

    ∫ R·curl R = γ ∫ A_actual·curl R = γ² H ≠ 0.

No decay of R is needed. Yet locally `R=λ d_space β` gives
`R∧d_space R=0` on every chart agreeing on R. This rules out that
regular identification on the supported slice, without controlling
temporal rates. It does not establish a force-free preparation,
exclude singular lifts, or admit the comparison as physical evolution.
