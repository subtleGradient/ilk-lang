# Can mechanical forcing make the wedge magnetic dominated?

## Freeze WM1 · analytic challenge

Use [W1](AST-WEDGE-BIRTH.md), flat η, either material mass, zero
perturbations throughout the past. OURS, conditional on smooth small-drive
response over a fixed finite interval. Test whether two separated compact
longitudinal force patches with a common retarded plateau and unequal
strengths give **positive** `F_μν F^μν` in an open region outside the
patches. Require smooth compact spacetime forcing compatible with label
conservation, mechanical work and the material tangent. Derive both fields
from zero data. Check signed reversal, equal strengths, single patch,
retardation, relaxation and nonlinear order. Fail the proposed witness
if the leading squared wedge is nonpositive or compatibility fails.
Analytic only under [relativistic admission](../../.tasks/task-shatter-relativity.md);
no physical launch or claim of persistence.

## WM1 result · freeze `acc905d`

**Yes, conditionally, even after switch-off.** The quadratic source sees
two equal patches where the cubic sees opposite signs. At a distant
observer their retarded gradients add along different axes. Both leading
time derivatives vanish there for a finite interval. This evades W1's
early electric sign without cancelling its onset coefficient at a node.

### Specify only the force

Use W1's normalized units, `c=1`, and `□=Δ−∂t²`. Let b be any nonzero
nonnegative smooth radial bump supported in the unit ball. Set

    g(x) = b(x) − b(x/2)/8,       Q_n = ∫ g^n d³x.

Then `Q_1=0`, `Q_2>0`, `Q_3>0`: dropping the positive mixed term
in the cube and applying Hölder gives
`Q_3 ≥ (1−3/4−1/64) ∫ b³` since `‖b(·/2)/8‖₃=‖b‖₃/4`.
Define a smooth radial potential h by
`h′(r)=−r⁻²∫₀ʳ ρ²g(ρ)dρ`, with h zero outside radius two. Zero
mean makes this compact; radial smoothness gives the regular center.
Thus `−Δh=g`. Write

    X₁=(10,0,0),   X₂=(0,10,0),   (a₁,a₂)=(1,−1),
    H(x)=Σ a_i h(x−X_i),          G=−ΔH.

Choose smooth time windows q supported in `[0,10]`, one on `[1,9]`,
and χ one through time 10 and zero from 11 onwards. Define
`z(t)=∫_{−∞}^t exp(−(t−r)/τ) q′(r) dr`. Supply

    f_sp = ε χ ∇[(m+1) q″ H + (q + 4α z/3) G],     f⁰=v·f_sp.

Use `α=0` for cold bulk alone; the z term covers the
[R1 rest tangent](SC1-DURATION.md). This is a precomputed spatial
force, with the work component fixed by orthogonality to u. All jets
vanish at initial rest. Total stress has divergence f by the reciprocal
[W1 exchange](AST-WEDGE-BIRTH.md#equations-and-price).

To verify compatibility, through time 10 the linear displacement
coefficient is `ξ=q∇H`: label conservation gives `δ₁=−div ξ=qG`
since Γ has no linear perturbation. The linear shear variable is
`d₁=2z dev Hess H` by `∂t d₁+d₁/τ=2 dev sym ∇ξ_t`.
Thus `(m+1)ξ_tt+∇δ₁−α div d₁` is exactly the force coefficient;
heat starts quadratically. Uniqueness of the rest tangent with zero
past gives this response. No density or displacement is imposed on the
nonlinear solution. Truncating the relaxation tail can radiate material
waves after time 10; we exclude them by causal separation below.

### Retarded test

Assume a smooth family through time 16 with sufficiently many bounded
amplitude derivatives for the following expansions in spacetime C¹.
From W1 with zero past,

    δ=εδ₁+O(ε²),    φ=ε²Φ+O(ε³),    ψ=ε³Ψ+O(ε⁴),
    □Φ=δ₁²/2,       □Ψ=δ₁³/3.

Indeed `e_s` first gets scalar feedback at order three, and the wedge
currents in the φ and ψ equations start at orders eight and seven.
These are coefficients of the reciprocal system, not a replacement
evolution. The retarded solution for either coefficient is minus the
integral of its source at `t−|x−y|` divided by `4π|x−y|` over d³y.

For `|x|<1/2`, `|t−15|<1/2`, the two balls sample times strictly
between 2 and 8. No event in either ball from time 10 can influence
this region even at light speed. Outside the balls the linear density
vanishes through 10; later disturbances from the cutoff propagate at
most at the rest longitudinal front `√[(1+4α/3)/(m+1)]≤1` for the
causal parameters of [SC-1](SC1-CONE.md). Hence the entire retarded
integral uses only the plateau or zero. Disjoint supports and the
radial shell integral give, with `R_i=1/|x−X_i|`,

    Φ = −Q₂ Σ a_i² R_i /(8π),      Ψ = −Q₃ Σ a_i³ R_i /(12π).

These formulas hold on an open spacetime set, so time derivatives
vanish there at these orders. With spatial pairs counted once,

    C = Q₂ Q₃ a₁² a₂² (a₂−a₁)/(96π²),
    F_sp = ε⁵ C d₃R₁∧d₃R₂ + O(ε⁶),       F_0i = O(ε⁶),
    F_μν F^μν = 2 ε¹⁰ C² |∇R₁×∇R₂|² + O(ε¹¹).

At the origin the cross product has magnitude `10⁻⁴`; it stays
nonzero throughout the indicated region, away from the line of centers.
The strict sign therefore holds for sufficiently small nonzero signed
ε on any compact subregion. Since F is simple, there is a frame with
zero electric part, and none eliminating the spatial part. This is
observer independent even though the lab cancellation is only leading
order. The [field cone](AST-WEDGE-CONE.md) matrix is `I+O(ε⁴)` here.

Reversal flips the leading wedge and preserves its squared sign.
Equal signed strengths kill C, not necessarily higher orders. One
patch kills the spatial wedge exactly by spherical symmetry for a
unique smooth response. Before the first light arrival both retarded
coefficients vanish. The temporary exterior plateau is compatible with
W1's static exclusion: the sources were mechanically supported at
earlier times. This proves neither generic production nor survival,
and does not establish the assumed smooth solution interval or supply
the missing [source channels](RELATIVITY.md).
