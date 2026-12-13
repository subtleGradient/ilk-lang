# Independent audit of periodic helical creep

## Freeze · before independent calculation

Target: [helix](AMT-REFERENCE-HELIX.md) at `beb08439`, including its
stated result (visible before this freeze). Analytic falsifier of
[AT47](AMT-ENTROPY-COMMUTATOR.md) with [AT45 exchange](AMT-ENTROPY-EXCHANGE.md),
physical η, light speed one, both mass choices, fixed positive k and
fixed nonzero κ of either sign. Apply the [relativistic gate](../../.tasks/task-shatter-relativity.md).

1. Rebuild the map, rest gradient, lab constitutive signs, constraints,
   exchange and force. Reject an incompatible torus map, missing mode,
   spurious energy input or constraint on perturbations.
2. Bound errors uniformly over the full R⁴ interval including secular
   resonance. Require the claimed field, shape and heating orders, with
   fixed profile before R grows. Check rest and decoupling.
3. Recompute the null minor with error little-o of R⁻⁴ on the scaled
   test. Require a strict sign for some fixed profile, positive kinetic
   block and a physical constrained root beyond light, distinguishing
   first loss from continuation. A failed sufficient bound is inconclusive.

Exact identities and asymptotic bounds only. Mark gaps separately from
counterexamples. No trajectory computation, campaign or admission.

## Verdict after `a6f7ac5` · the constrained violation survives

The periodic history falsifies a uniform η cone for AT47 under general
mechanical forcing. One qualification to [the force prescription](AMT-REFERENCE-HELIX.md#exact-reduction):
fix the **spatial** forcing, not four independent components in the
perturbed balance. This distinction does not change the root.

### Reconstruction and an invariant polarization

The inverse map is `(x,y⊥) ↦ (x,y⊥−p c(x))` modulo the periods.
Its spatial Jacobian has determinant one. Acting on the rest tetrad
`a, Γ(w,c), d₁` (spatial vectors with omitted time component have
zero time component), the label differentials give columns
`a−q d₁, c/Γ, d₁`. Thus det F is Γ, `s=1/Γ`, and the projected
derivatives of u along those axes are `Γkw d₁, Γ³w ẇ c, 0`.
The boosted c axis differentiates along u only into u. This recovers
`ΓM` without differentiating a rotating transverse basis along x as
if it were constant. Proper rates give `Z/Γ` and `Q/Θ` in lab time.
Both shape rates have zero inverse-weighted trace; the reconstructed
natural metric is positive unimodular as long as B is.

There is a smaller exact subsystem here. Split off c from the plane
`(a,d₁)`. A is block diagonal. If B is too, then L is, and

    J = j c,    j = κ h² s^(2/3) [q(B₁₁−B₃₃)+q² B₃₁]

in the ordered basis `(a,c,d₁)`. Take lab `e,g` parallel to c.
The two-form convention gives transverse boost terms `−Γw c×g`
and `+Γw c×e`; these vanish, as do their adjoints on parallel
intensities. With `ℓ=L₂₂`, lab fluxes and intensities obey

    e₂=ℓ D₂,    H₂=ℓ g₂+j,    ġ₂=−kℓ D₂,    Ḋ₂=k(ℓ g₂+j).

All other field components vanish: curl c is `−k c`, divergence
zero. For a purely off-block symmetric Y, `Dlog_B[Y]` is off-block
by conjugation with the block reflection, and `[A,Y]₃₁=0`.
Hence the full G_B has no off-block entry, and neither M nor Z
breaks the split. Local ODE uniqueness near positive invertible
blocks now proves invariance from cold data. This restriction is
only for constructing the background, never for its perturbations.

At fixed flux the derivatives of the quadratic energy give `L_n=C−2hI`
and `L_B[Y]` as printed; the linear energy contributes `b₂ δj`,
including the A derivative in stress. Contracting Z gives
`G_B:Z=−2 N:N/(μτ)` because N is trace free. Thus the
[exchange identity](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
gives `−Γ(f⁰−v·f_spatial)=0`; the torus integral of `v·f_spatial`
is the time derivative of lab energy. Tabulate `r=div T` on the
background and prescribe `div T_spatial=r_spatial` (spatial components
of the four-divergence), with power `v·r_spatial` at the actual v.
Equivalently project a prescribed four-source with `I+u⊗u♭`.
Either extension agrees on the path and is algebraic in fluid state.
Imposing all four fixed components instead would require `δu·r=0`
and needlessly constrain perturbations.

### Uniform estimates by a scalar phase

Use the target's X, X₀, H, β and bootstrap bounds. Write V for the
running supremum of `|g₂+iD₂|`. Then `h=O(R⁻²)`, `ℓ=1+O(R⁻⁴)`,
`Θ=m+1+O(R⁻²)`. For fixed profile the speed is `O(R⁻³)` and
`Γ̇=O(R⁻¹⁰)`. The bare Z is `−X/τ+O(|X|²)` by det B one.
The extra gradient is `O(R⁻²(V+V²))` since `h²|A|=O(R⁻²)`.
Subtracting X₀ cancels the leading shear rate; `M X=O(R⁻⁶)`
and `Ẋ₀=O(R⁻⁷)`. Convolution with `exp(−t/τ)` therefore gives

    |X−X₀| ≤ C(R⁻⁶+R⁻² V),
    N = μ X₀/2 + O(R⁻⁶+R⁻² V).

Initially this implies `Q=O(R⁻⁶)` and `ḣ=O(R⁻⁶)` from `n=sζ`.
Set `j₀=κ h² s^(2/3) q² τ q̇`. Then

    |j−j₀| ≤ C(R⁻⁸+R⁻⁴ V),    |j₀| ≤ C R⁻⁵,    |j̇₀| ≤ C R⁻⁹.

For `Y=g₂+iD₂` the exact equation is `Ẏ=ikℓY+ikj`.
Use the integrating factor `exp(−ikt)` and put `ik(ℓ−1)Y`
in the remainder. Integration by parts of the j₀ term costs
`2 sup|j₀|+∫|j̇₀|=O(R⁻⁵)` for the entire interval. Thus
`V(t)≤C R⁻⁴+C R⁻⁴∫₀ᵗ V`, giving `V=O(R⁻⁴)` even at shutdown.
Now X and N have errors `O(R⁻⁶)`. Since `S:S=2`,
`Q/Θ=ατ q̇²/(m+1)+O(R⁻⁹)` including the variation of μ and Θ.
Integration leaves `O(R⁻⁵)` in ζ. These estimates strictly improve
all bootstrap bounds for large R and keep the ODE in its regular
domain. No assumption of rapid field decay was needed. At κ zero
the oscillator stays empty, and with no drive the full cold state
is stationary.

### Full symbol, not a closed two-mode assumption

At shutdown `s=1`, so h is the accumulated entropy increment.
The plane block of A has determinant one and trace `2+R²`, hence
`t−1/t=R√(R²+4)` for the larger eigenvalue t. Rotate to the
target's ordered principal axes. For unit shear `P=e₂⊗e₁`,
`δn=0`, `δB=P+Pᵀ+O(R⁻⁶)`, and `[δA,B]=O(R⁻⁴)`.
Thus `δJ₃=κβ²/R²+o(R⁻²)` with positive commutator convention.
At speed one the unit potential contributes `e=e₂, g=e₃`.
The boost cross product of parallel velocity and electric test
vanishes. Since `log B=O(R⁻⁶)`, `L=(1−h²)I+O(R⁻⁸)`; the optical
entry is `2β²/R⁴+o(R⁻⁴)`. Derivatives of the nonvacuum quadratic
coefficient cost `O(R⁻²)` times background field in the mixed entry.

For arbitrary normalized displacement derivatives, each of the first
two variations of A costs at most `O(R²)`: the relative deformation
acts on both sides of A with bounded derivatives at identity. Along
the entire path `[A,B]=O(R⁻¹)` and its first two variations are
`O(R²)`. The product rule gives `j′=O(R⁻²), j″=O(1)` for the
[full projected coupling](AMT-ENTROPY-COMMUTATOR-MARGIN.md#1-differentiate-the-reference-too),
so its material Hessian times field vanishes uniformly. The bare
transverse null entry tends to `a₀=m+1−α>0` (inertia `n(m+n)`,
shear `αn²` at B identity). With shear amplitude `z/R²`, the
scaled minimum over fixed z of the limiting form is therefore

    min_z (a₀ z²−2κβ² z+2β²) = β²(2−κ²β²/a₀).

Compressing a smooth unit transition to width δ multiplies β by
`1/δ`. Fix δ first to make this negative for both masses, then
take R large. Changing the sign of κ reverses the minimizing shear.

The test vector need not itself satisfy electric Gauss. The full
symmetric temporal-gauge pencil is negative in that direction at
one and positive definite at large speed (kinetic block tends to
`diag((m+1)I,I)`). At a crossing λ>1 its kernel satisfies
`λ δD_lab=−l×δH_lab`, hence electric Gauss; the magnetic increment
is a curl. A longitudinal potential at nonzero λ produces electric
field, not a pure gauge. Both shape increments come from one label
gradient with stationary offsets zero. This is a genuine constrained
characteristic; torus wavevector quantization does not restrict the
local symbol.

The same small block errors preserve positivity after the
[rank-one spatial correction](AMT-ENTROPY-COMMUTATOR-MARGIN.md#3-constraints-and-support)
for each finite large R. Thus while both null signs are nonnegative
the frozen flux estimate applies; a negative minimum implies an
outside root. The minimum is continuous by compactness, so the
infimum of negative times marks a boundary, not necessarily a
strictly negative value there. Cold light contact is allowed.
This establishes failure somewhere on the forced identities, not
causal evolution through failure, a localized preparation, or a
prediction for free matter.
