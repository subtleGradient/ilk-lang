# Does thermal pressure remove the hidden quiet state?

## Freeze AT35

Challenge [AT34](AMT-MEMORY-HEAT.md) with an alternative heat
assignment obeying the same relaxed bulk slope `K=2p` but keeping
the coefficient of the conserved rest mass fixed. Derive work,
proper heating, inertia and causal rest speeds. Test the two-pulse
return, static states reachable with compact displacement, and
the sign of a common-force response at equal pressure. Do not
assume all static solutions can be reached from cold rest.

## Result · the same return now drives a pressure wave

The same exact shape reset can leave a nonzero pressure gradient
instead of a quiet heat spot. At equal pressure, hypothetical
static hot spots even reverse the sign of the inertial contrast
with cold material. The distinction is not settled by a cold
acoustic measurement or a measurement of the relaxed bulk slope.

### 1. Where stored heat enters the current

Use [SC-1 units and R1 geometry](SC1-RELAX.md#2-state-and-algebraic-rates)
in η. Test `K=s∂_s p=2p` at fixed specific entropy on relaxed
shapes, an extension of [the CM bulk relation](SC1-DOMAIN.md#1-what-the-source-caps-and-what-we-capped).
Using `p=s∂_s e−e` gives, at each entropy label ζ,

    p=A(ζ)s²,       e=B(ζ)s+A(ζ)s².

Thus the slope leaves **two** storage choices. R1 holds A fixed
at 1/2 and increases B above m. Here hold B fixed at `m=1/2`
or 1, and use `θ=A−1/2≥0` as the thermal coordinate increasing
with ζ. This is **OURS**, with no assigned temperature scale.
Extend to distortion without thermal softening:

    μ=α s²,     Φ=(tr Y−3)/2,      Y=γ⁻¹ C,
    b=s²(1/2+θ)+μ Φ,               e=ms+b,
    S=b I−μ dev B_shape,           B_shape=s^(2/3) F_rest γ⁻¹ F_restᵀ.

Here `F_rest` is the inverse spatial label gradient in the
instantaneous material rest frame. S is momentum flux, so the
tensile-positive deviator is `μ dev B_shape`. The isotropic addition
follows by varying the proper volume at fixed shape. Equivalently
the added stress-energy relative to the cold elastic law at the
same state is `s²θ(2u⊗u+η⁻¹)`; the factors of two matter.
Keep the R1 metric rate and choose

    τ Dγ=C−γ tr(Y)/3,       s² Dθ=Q=μ tr[(dev Y)²]/(2τ).

With `D=u·∂` and `Ds=−s div u`, the added comoving energy
balance is `D(s²θ)+2s²θ div u=s² Dθ`. This exactly cancels
the memory energy loss `−Q`; the full projected spatial divergence
of the current supplies the changed force. There is no conduction.
For any positive `dθ/dζ` the proper temperature is `s dθ/dζ`,
and entropy production is Q divided by that temperature. No choice
of this curve is inferred from the PP load.

### 2. Signals at relaxed rest

At constant isotropic rest let `p=s²(1/2+θ)`, `w=ms+2p`.
The proper heating rate has no linear term. In the principal
part `δp_t=−2p div v`, `σ_t=2μ dev sym grad v`,
`w v_t=−grad δp+div σ`; a thermal perturbation is stationary
in this tetrad with its pressure contribution included in δp.
Consequently

    c_T²=μ/w,       c_L²=(2p+4μ/3)/w.

The [AT28 flux estimate](AMT-SHEAR-RETURN.md#2-compact-load-and-reversal)
applies with `K=2p` and the compressional energy `δp²/(4p)`;
one can add a positive square of the stationary thermal perturbation.
It gives finite linear dependence. The longitudinal margin is
strict for `4α s/3<m`, including all `0<s≤1` for both masses.
These are η rest speeds, with clock, material and cone transformed
together under boosts. This does not establish a PP optical cone,
global invariance or unrestricted nonlinear support.

### 3. Repeat the exact return

Use precisely [AT34's prescribed profiles](AMT-MEMORY-HEAT.md#1-return-the-shape-exactly),
including the second pulse **computed under R1**. Under prescribed
motion the proper γ equation is unchanged, so `γ=C=I` still holds
at return. The required supporting force changes. Do not solve
for zero radial pressure excess using the new law; that would no
longer mean zero shape mismatch. The same strict-production argument
gives a compact nonnegative θ, positive somewhere, since
`θ(T)=∫ Q/(Γ s²) dt`. At return `s=1`, `S=(1/2+θ)I`.
The held state requires force `grad θ`. Removing it gives

    ∂t v(T+)=−grad θ/(m+1+2θ).

This is nonzero somewhere by compactness, directed toward lower
θ. The null drive gives zero. Net supporting work is `∫θ d³x`
at return; it need not equal AT34's `∫χ d³x`. This is an exact
acceleration and a pressure disturbance, not a late-time radiation
or decay theorem.

### 4. Static comparison and accessibility

A static unforced material at rest with stationary memory must
have `γ=C` by the metric equation and unit determinants. Momentum
balance forces constant p on the connected region. With the cold
exterior this requires

    s=(1+2θ)^(−1/2) ≤ 1.

On a simultaneous rest slice of a compact deformation of identity,
the integral of `s−1` vanishes by conserved label count. Thus
θ must vanish everywhere. This rules out any exact compact quiet
return with positive heat in this model, including a return with
permanent label rearrangement. It does not exclude an interior
isobaric region with an outgoing compensating shell.

If a label deficit is allowed, choose any smooth compact radial
θ and the indicated density. A static initial label map has
label radius `L(r)=[3∫₀ʳ s(x)x² dx]^(1/3)` in physical radius r,
with `γ=C`. It is regular for positive smooth radial s; it differs
from identity even outside the hot region when the deficit is
nonzero. These are constructed comparison states. At the same
pressure their inertia is `1+ms<m+1` wherever heated. A fixed
spatial force at rest accelerates this material **more**, versus
**less** for [AT34's pressureless heat](AMT-MEMORY-HEAT.md#4-read-out-the-difference).
This sign does not require choosing a temperature calibration.
It follows from the density deficit at equal pressure, not from
assigning negative energy to heat at fixed density.

Neither thermal law is selected by these tests. Both require
an entropy or equivalent history and a velocity-to-tensor bridge;
the force contrast is a discriminating prediction of these proposed
completions. Analytic deduction after `413db54`.
