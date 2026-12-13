# Does the sixth-root bound survive moving labels and a shrinking cone?

## Independent analytic freeze · AT31

Review [AT31](AMT-MEMORY-PATH.md) (draft blob `ed7207b1`) on its stated
forced, compatible class. Require a uniform inverse through mixed loaded
and unloaded pairs, a two-path estimate with no extension through the tip,
and a check of the moving clock, label gradient and full current. Test
sharpness by computing a signed component at return and checking the
support of the force separately from the velocity. Try removing load
control and the uniform Hessian bound. Analytic only; no campaign.

## Verdict · passes on the stated class (freeze `aa953bc`)

The exponent is optimal for the full stress-energy array in a fixed
bath norm. The upper bound is uniform on the bounded class for fixed
duration; the lower bound needs only a spatial stress component. It
does not establish sharpness for heat, energy alone or free solutions.

### Two paths, one tip

Use [the symmetric form](AMT-FRAME-RECOVERY.md#1-exact-inverse-and-image-test)
with AT31's M covariant. Its entries are bounded by the speed and q
margins. The determinant difference is therefore `O(δ)` by multilinearity;
both raised determinants are at least one. Taking inverse square roots
and then forming g costs `O(δ)` without assuming interpolated matrices
are physical. Order the pair so `g₁≥g₂`. Then

    g₁(W₁−W₂)ᵢ = −ΔM₀ᵢ + (g₂−g₁)W₂ᵢ,
    DW = Γ² I + 2Γ⁴ vvᵀ ≥ I.

Integrate the second identity along the velocity segment and contract
with its displacement. Since `g₁≥κ|Δv|²/4`, this gives `|Δv|≤ε=Cδ^(1/3)`
even if one load vanishes. If both vanish both velocities are zero.

Write `d=T−t`. Backwards integration gives `|Xᵢ−x_*|≤Vd` and
`|X₁−X₂|≤ε d exp(Kd)` by the spatial Lipschitz bound on each convex
slice. Thus the velocity difference **on the paths** is at most
`ε+Kε d exp(Kd)`. For `r=δ^(1/6)` and `d≥r/(1−V)`, difference
quotients at X₁ stay inside the slice in every direction. Subtracting
the two Taylor remainders costs at most `Kr` after division. Moving the
second Jacobian to X₂ costs `Kε d exp(Kd)` independently. Hence

    ∫ |J₁(X₁)−J₂(X₂)| dt
      ≤ T(2ε/r + Kr) + Kε T² exp(KT) + 2K min(T,r/(1−V)).

No tip derivative is inferred from a singleton. For identical records
use equality on open slices for `t<T`; the value of J at T is immaterial.

### Transport and readout

The initial feet can differ. Both start with the same body basis and
constant initial state. For the forward flow derivative F along each
path, `Ḟ=JF`, so both F and its inverse have norm at most `exp(KT)`.
Variation of constants bounds the F difference by `exp(KT)∫|ΔJ|dt`.
The advected labels have spatial derivative `F⁻¹` and time derivative
`−F⁻¹v`; thus `s=1/(Γ det F)`, not simply inverse spatial volume.
For example, uniform time-dependent translation gives `F=I` but
`h=I−vvᵀ` and `s=1/Γ`. Using the rest-center formula would lose this
effect even with exact data.

In [R1](SC1-RELAX.md#2-state-and-algebraic-rates), `D=Γ d/dt` on
these paths. Both bath rates acquire exactly one inverse Γ, with
the additional `1/s` in the heat rate. Inversion on bounded invertible
matrices is Lipschitz by `Δ(A⁻¹)=−A₁⁻¹ ΔA A₂⁻¹`. Consequently the
rate differences are bounded by a constant times the path differences
in v, F and memory. Gronwall from the common initial data gives
`O(r)` for memory and heat. The [current](SC1-RELAX.md#L109) is
algebraic in those quantities and the label gradient, proving the same
bound for every component. No acceleration or frame rotation estimate
is needed.

### Saturation and failed controls

Take AT31's compact potential with a nonnegative nonzero time bump b.
The spatial gradient is evaluated before rescaling: the bath potential
is `±λ³ b′ φ(x/λ)`. The autonomous flow parameter returns to zero.
Speeds, Jacobians and Hessians scale as `λ², λ, 1`; the shrinking
support fits inside the cone while b varies for sufficiently small λ.
With `q=1−|v|²`, the mixed difference has magnitude
`2gΓ²|v|=4|v|³+O(|v|⁵)` and the other blocks cancel. Thus `δ=Θ(λ⁶)`.

At the center `F_±=exp(±λ b S₀)` and `s=Γ=1`. Linearize γ at zero
amplitude: the trace variation vanishes by unimodularity, giving

    γ_±(T) = I ± 2λ A S₀ + O(λ²),
    A = ∫₀ᵀ exp(−(T−t)/τ) b(t) dt/τ > 0.

At return the spatial **momentum flux** is `b_pressure I−α dev γ⁻¹`.
Therefore the plus-minus difference of `T¹¹−T²²` is
`8αλ A+O(λ²)`, with the opposite sign for tensile shear. Even a
fixed quiet interval leaves A positive. As in [AT29](AMT-MEMORY-CENTER.md),
`∂μ T^{μν}` supplies compact spatial support forces, orthogonal to u
by the heat balance. They may persist outside the shrinking cone after
velocity stops. The cone limits the observations, not the support of
the prescribed forcing. No density ceiling or force derivative budget
was imposed.

* Drop the uniform Hessian bound: replace `λ²` in velocity by `aλ`
  with a fixed sufficiently small positive a. Then J stays bounded,
  Hessians grow as `a/λ`, and `δ=Θ(λ³)` while the central contrast
  stays fixed and nonzero (replace λ by a in the central formula).
  There is no uniform vanishing modulus on that enlarged class.
* Drop the load inequality while retaining the algebraic axis form:
  set `q=1` on both motions. Then `M=η` identically despite different
  stresses. This control discards the velocity ledger identification;
  it is not a counterexample under the bridge.
