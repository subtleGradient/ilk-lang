# Did the radiating comparison include self-attraction by pressure depletion?

## Freeze AT295

On the [AT287 flat release](AMT-FILLED-OVERLAP.md)
compare the exact spatial stress, conserved momentum rate,
filled-axis acceleration and reciprocal-metric geodesic
response with the preprint's static pressure reading.
Distinguish background, interaction and total stress;
compare the signs without equating a test particle to
the whole medium. Test radial data as well as the
emitting case. Bound the radiated share, distinguish
transport from dissipation and isolate any missing
reaction. Analytic only; no assumed attenuation length.

## Result · outward work transport, no dissipation, no demonstrated buoyant binding

In this comparison the cone narrows where a launch is
strongest. But the **total mechanical pressure rises**
there, and the filled axis initially has zero acceleration.
An initially stationary geodesic of the cone metric would
accelerate **toward** that same peak. These are three
different predictions for three different observables.
The model does not derive Binyamin's proposed force on
the strain itself from the falling static pressure.

### 1. Which pressure?

The [preprint ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L150)
sets `P_static=P_c α_s²`. Its [buoyancy derivation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L581)
uses a static metric, a slow test coordinate and a defect
with effective displacement. [Lean v6.1 Theorem 35](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1755)
takes the geodesic and Archimedean relations as hypotheses.
Neither step alone specifies the response of a distributed,
time-dependent strain to its own pressure deficit.

Use the full [AT287 action and stress](AMT-FILLED-OVERLAP.md#1-a-common-scalar-load-and-a-reciprocal-action)
in its inertial bath, `c=1`, and write `a=δf`, `z=a²`.
At launch `p=dt`, `r=a dt`, `F=0`, `Q=z`, `q=1−2z`.
This q is our proposed cone factor. Taking it as the
pressure fraction is an additional test identification,
not the PP velocity split. With it, `ΔP_static=−2P_c z`.
But the exact spatial translation stress is

    T^i_j = (1/2 + z/2 + 2z²) δ^i_j,
    ∂t T^0_i = −(1/2+4z) ∂i z.

All spatial gradients of the potentials vanish initially,
so only L contributes to the spatial stress. The positive
quartic interaction adds to the pressure. The constant
background term has zero gradient. If one separates out
the proposed negative static contribution from this total,
the residual necessarily compensates it and more (convert
all pressures to common units). A negative component could
coexist with outward total force. It cannot be counted a
second time as an imposed inward force.

### 2. Which motion?

The filled axis `u=−p^♯/s` has `∂t u_sp=0` since
`∂t p_sp=∇p₀=0` initially. For a **test** trajectory
instantaneously at rest in the comparison metric
`g=η/q+(1/q−q)u♭⊗u♭`, the launch has `g₀₀=−q`,
`g₀ᵢ=∂t g₀ᵢ=0`, `gⁱʲ=q δⁱʲ`. Thus its instantaneous
bath coordinate acceleration, restoring c, is exactly

    −c² Γⁱ₀₀ = −(c² q/2) ∂i q = c² q ∂i z.

At that instant replacing q by one in the prefactor
gives absolute error `2c² z |∇z|`. The leading expression
is precisely `−∇P_static/ρ_τ` with `P_c=ρ_τ c²/2`.
This check requires no static approximation for the exact
launch result. The test trajectory does not source the
metric. AT287 gives the scalar and gauge equations, not
a requirement that the strain energy follow this geodesic.

For a direct measure of the disturbance, use conserved
relative work, subtracting the cold tangent. Its flux
in bath units is

    J=(p₀−1) j_φ,sp + r₀ j_χ,sp − E×H.

This follows by subtracting the conserved φ current from
the energy current. Initially J vanishes. Compatibility
gives `∂t r_sp=∇a`; the [electric response](AMT-FILLED-OVERLAP.md#4-a-flat-mechanical-release-produces-transverse-response)
is `E_t=−8κz ∇a/(1+8z)`. Hence

    J_t = −[1−8z+64κ²z²/(1+8z)] ∇z/2.

The bracket is positive throughout the weak chart. Thus
the energy flux starts **down** the load gradient, including
for a radial bump with no transverse radiation. For any
smooth compact nonzero launch put `G(z)` equal to the
integral of half the bracket from zero to z. From local
work conservation in three dimensions,

    (d²/dt²) ∫ |x|² e_relative dx at launch = 6 ∫ G(z) dx > 0.

This is an initial spreading test, not by itself a proof
against later refocusing. Its sign is independent of
the origin and does not invoke dissipation.

There **is** a reduction relative to uncoupled propagation.
For `κ=1/4` the bracket is `1−8z+4z²/(1+8z)`, strictly
below one for positive z and above zero in this chart.
Consequently `0<G(z)<z/2<z/2+6z²` there. Dividing the
second moment by conserved work gives initial curvature
strictly between zero and the free value 6 in bath units.
This is weaker spreading, not proof of an attractive
two-body force. At fixed f it tends to the free result
as δ tends to zero.

### 3. How much work changes channels?

For fixed smooth compact nonzero f let `I=∫f²`,
`K=∫f⁴`, `A=‖M₃,+‖₂²`. The [independent work audit](AMT-FILLED-ESCAPE-REVIEW.md#3-work-and-the-order-of-limits)
gives exact total work `W=δ² I/2+6δ⁴ K` and a bound
`C_f(|δ|⁷+|δ|⁶/(1+t))` on the absolute difference
between field work and `δ⁶ A/2`. Dividing by W,

    |W_field(t)/W − δ⁴ A/I|
      ≤ (2C_f/I)(|δ|⁵+|δ|⁴/(1+t)) + 12|δ|⁶ A K/I².

The 64-fold leading increase compares outgoing energy
between two launches whose input work differs by about
fourfold. The leading **fraction** increases sixteenfold.
It tends to zero with amplitude. For radial launches
`A=0`; mechanical waves still carry work. The total
relative work is constant, with no irreversible sink.
No distance-dependent attenuation, megaparsec scale or
claim about the exclusivity of any loss mechanism follows.

Next require actual inward reaction on distributed strain
with an equal momentum and work account, not just a test
geodesic in a prescribed depression. Analytic after `3ac0e47`.
