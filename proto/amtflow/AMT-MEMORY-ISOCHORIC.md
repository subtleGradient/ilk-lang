# Can the R1 curvature witness stay at or below reference density?

## Analytic freeze · 2026-12-13

Test the [compact cutoff caveat](AMT-MEMORY-CURVATURE-REVIEW.md#domain-and-attribution)
for the [closed excursion](AMT-MEMORY-CURVATURE.md). Replace the spatial
generator by the curl of a compact Eulerian potential. Require global
invertibility, timelike motion, exact return and `0<s≤1` everywhere.
Require the original motion on a fixed open core throughout the pulse,
including the proper clock, so both signed curvature tests transfer.
Check zero drive and a nonzero pulse with either sign allowed.

Independently vary proper volume at fixed shape, memory and heat per
label in [R1](SC1-RELAX.md). Test the full rest mean pressure against
`P_c=1/2` separately, including at release and for zero filtered mean
shear. A failure of either bound excludes that interpretation. Exact
prescribed histories only under [relativistic admission](../../.tasks/task-shatter-relativity.md);
no runs or free-evolution claim.

## Result · freeze `c4317fe`

**Density passes; a full mean-pressure ceiling fails.** The compression
in the old cutoff shell was avoidable. The excess mean pressure at
return is already forced by residual elastic mismatch in the core.

### Cut off the potential before taking the curl

Use inertial Eulerian coordinates `r=(x,y,z)`, `c=1`, and a smooth
compact cutoff `ζ` equal to one on a ball of radius `R` about zero.
In the original fixed units take

    H = x³/3 + xy² + x⁴/4,       f = ∂x H = x²+y²+x³,
    U = curl(ζ H e_y) = (−H ∂zζ, 0, ζ f + H ∂xζ),
    v(t,r) = a′(t) U(r).

The transverse return flow in the shell cancels the axial divergence
exactly. For any smooth pulse supported in `(0,T)` scale its amplitude
so `‖a′‖∞ ‖U‖∞ < 1`. The autonomous flow `φ_b` of `U` exists for
all parameters by boundedness and bounded derivative. The motion is
`r(t,X)=φ_{a(t)}(X)`, inverse `φ_{−a(t)}`. It fixes the exterior,
returns exactly to identity at rest, and for `F=∂X r` has
`∂t log det F=a′ div U=0`, hence `det F=1`.

With `v` evaluated along the motion, the inverse label gradients are
`F⁻¹(−v | I)`. Thus in signature `−+++`

    h = F⁻¹(I−vvᵀ)F⁻ᵀ,   λ = √(1−|v|²),   s = √det h = λ,
    D = λ⁻¹ ∂t|X,          C = s^(2/3) h⁻¹.

This preserves lab volume, not proper volume. In particular `0<s≤1`
even in the shell; no pressure projection or incompressible evolution
law is involved.

Choose `δ>0` with `δ+‖a‖∞(δ²+δ³)<R`. For `|X|<δ` the trial path
`X+a(t) f(X₁,X₂)e_z` stays in the ball and solves the exact ODE,
so uniqueness gives equality there for the whole history. All label
jets of `C,λ` coincide with the original ones. So do those of `γ,χ`
by local R1 evolution from `I,0` with the same constant `0<τ<∞`.
In particular the [audited jet identities](AMT-MEMORY-CURVATURE-REVIEW.md#direct-rate-check)
give, with `L=1+τ∂t`, `Lm=a`, `Ln=a²` from zero and `V=n−m²`,

    LV = (a−m)²,      K_xy(γ)(0,T) = 20V(T)/3,
    (∇x Pzz − ∇z Pzx)(γ)(0,T) = −6V(T).

Here `P` is Schouten. The positive exponential kernel gives `V(T)>0`
for any nonzero pulse: `a=m` identically would imply constant zero
`m`. The original two Euclidean encodings therefore still fail.

### Independent virtual compression

For one unit of labels write `J=1/s` for proper volume. Under a
uniform rest-frame dilation `h` scales as `J^(−2/3)` at fixed shape,
so `C` and `Φ=(tr(γ⁻¹ C)−3)/2` are fixed. From the energy alone,
with `m₀` the R1 mass coefficient and `α>0`,

    J e = m₀ + χ + (1/2 + α Φ)/J,
    b = −∂J(J e)|shape,γ,χ = s²(1/2 + α Φ).

This is compression-positive mean rest momentum flux; stored heat
does no dilation work. The ceiling requires `2α Φ ≤ |v|²/(1−|v|²)`
on this motion. At return `s=1,C=I` everywhere. The positive
eigenvalues of `γ⁻¹` have product one, so `b≤P_c` then requires
`γ=I` pointwise. In fact the core jet gives

    γzz(T) = 1 − V(T)|df|²/3 + O(|X|⁴).

Along `X=(x,0,0)` this is strictly below one for all sufficiently
small nonzero `x`, even if `m(T)=0`. Thus `b>P_c` arbitrarily close
to the center, and by continuity also before return at those labels.
At the center itself `b=P_c` throughout; a null pulse gives equality
everywhere and both curvature tests vanish.

More generally, at any simultaneous rest slice of a compact deformation
of identity, `s≤1` implies `det F≥1`. Its integral over a ball enclosing
the support equals the ball volume by change of variables, forcing
`det F=1` throughout. A simultaneous mean ceiling then forces `γ=C=FᵀF`,
flat on that slice. Changing the shell cannot rescue both bounds.

This tests the proposed R1 extension. With `sDχ=Q`, the
[supporting four-force](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter)
`div T` is orthogonal to `u` but may do lab work and be needed to hold
the return. No phase rule or physical admission follows.
