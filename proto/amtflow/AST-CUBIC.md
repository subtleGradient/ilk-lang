# Can charging survive without modulating infinitesimal sound?

## Freeze C3 · constitutive discriminator

OURS. Keep the [Q1 doublet](AST-CHARGE.md), its potential and SC-1
with R1. Compare `H=φδ³/3+ψδ⁴/4` with a separate bounded interaction
`H=sin(φ)δ³/3+sin(ψ)δ⁴/4`, `δ=s−1`, added to the energy **before**
variation. Fields in the same dimensionless units as Q1; the latter
costs periodic response at a chosen field scale. No adjustment to
either field in evolution. No physical run.

Predict neutral signed charging survives, the linear pump vanishes
and both interactions evade [CF1](AST-CHARGE-FOCUS.md) at unit density.
Test whether a scalar-independent all-direction acoustic neighbourhood
survives for `|δ|<1/12`, shape trace below five, nonnegative heat,
`α=1/137`, both masses. Challenge the unbounded version off rest.
Specify a signed nonlinear measurement distinguishing absence of
feedback from absence of a linear shift. Preserve any loss of scope.

## Result · a common acoustic domain and a weaker source

**Both versions can charge without a linear acoustic pump. Only the
bounded version passes the specified uniform neighbourhood test.**
This comparison concerns the frozen mechanical symbol and smooth
onset, not long-time stability or a physically selected interaction.

### Reciprocity, clocks and the cost of the change

Write `H=P(φ)δ³/3+R(ψ)δ⁴/4` with P,R either both identity or both
sine. Replace Q1's interaction entirely. In flat η with light speed
one the material energy gains H, pressure gains `s H_s−H`, and
enthalpy gains `s H_s`. With `U=(φ,ψ)` the wave and force terms are

    □U = ∂_U V + ∂_U H,        ∂μ T_m^{μν} = f^ν − ∂_U H · ∂^νU.

The wave stress supplies exactly the opposite force and torque
exchange follows from symmetry. R1 loss is unchanged: H has neither
a memory nor a heat derivative. In particular sine **also** changes
the sources by cosine factors; applying it just to the sound speed
would break the constitutive calculation. Its global periodic response
is an extra hypothesis, not inferred from Binyamin or from the field's
internal phase. The fields themselves are noncompact.

At `s=1` the interaction and its first two density derivatives vanish
for all U. Every [resting or traveling Q1 field](AST-CHARGE.md)
therefore still solves the coupled equations with undisturbed bath.
On this branch the linearized material and field evolutions separate
even for time-dependent and spatially varying U. With relaxed memory
and cold uniform bath the [acoustic balance](AST-CHARGE-SOUND.md#where-the-work-comes-from)
now has `K=1`: the integrated acoustic energy derivative is exactly
`−∫σ:σ/(2ατ)` at zero exterior flux. There is no sound amplification
by the cycle at this order. The [CF1 pulse](AST-CHARGE-FOCUS.md) can
still focus, but the material tangent at unit density stays the same.
This does not guarantee that a nonlinear mechanical perturbation stays
near unit density.

### All directions, including anisotropic material

In the local material rest frame use the [SC-1 cone notation](SC1-CONE.md)
with T the elastic shape trace and `z=a·n` for polarization a and
unit direction n. Density varies as `s(1+tz)` in the rank-one
spatial test. The exact additions to acoustic stiffness and inertia are

    ΔQ/s² = H_ss z²,             ΔM/s² = (H_s/s) I,
    H_s = P δ²+R δ³,            H_ss = 2Pδ+3Rδ².

In the bounded version `|δ|<1/12` implies `|H_ss|≤3/16` and
`|H_s|/s≤13/1584`. The mixed shear square in the SC-1 lower bound
is unchanged and its remaining longitudinal coefficient is at least

    1−3α−25α/9−3/16 > 0.

At z zero the pure shear term is strictly positive for nonzero a.
The worst upper speed comparison for `T<5`, `χ≥0`, either mass is

    (aᵀM a−Q)/(s²|a|²)
      ≥ 6/13 − 280/1233 − 13/1584 − 3/16 > 0.

Thus the symmetric frozen acoustic problem has positive inertia and
all squared speeds strictly between zero and one, uniformly in field
values. Scalar fronts are luminal. Using field gradients as first-order
variables puts their appearance in the material force at lower order;
the field sources use no derivatives of density. Neither wave block
borrows a speed from the other. The bounds are in proper rest variables,
with the cones transformed together under boosts. They are not a
continuation or general constraint-propagation theorem.

For identity P,R the same bounds work at `|φ|,|ψ|≤1`. But even at
relaxed shape and zero heat, the longitudinal inertia minus stiffness
divided by `s²` is

    m/s−4α/3 + H_s/s−H_ss.

Set ψ zero and fix any small positive δ. The coefficient of φ is
`δ²/s−2δ<0`. Increasing positive φ makes this difference negative
while bulk stiffness and inertia are positive. This is a state test,
not a construction of mechanical access to that state.

### Signed generation and a nonlinear probe

Use the [compact radial drive](AST-CHARGE-DRIVE.md#a-compact-signed-drive)
from neutral rest. For the same smooth one-sided onset let
`δ=A t²+O(t³)` with `A=−(div a₀+|a₀|²)/2` including proper-density
conversion. Both response functions have derivative one at zero.
Twice integrating the first nonzero wave coefficients gives

    φ = −A³ t⁸/168 + O(t⁹),      ψ = −A⁴ t¹⁰/360 + O(t¹¹),
    Q_int(t) = t¹⁷ ∫A⁷/30240 + O(t¹⁸).

Here `Q_int=∫(φψ_t−ψφ_t)` on lab slices. Independently its source
`ψ P′δ³/3−φ R′δ⁴/4` has coefficient `1/672−1/1080=17/30240`
at order 16. For the same disjoint bump construction the seventh
moment of d is `∫b⁷−R_out^(−18)∫h⁷>0` for sufficiently large
outer scale `R_out`; weak signed force reversal therefore reverses
the leading total charge. Its onset has moved from order 13 to 17.
The charge is not exactly conserved off the resting branch. At a
preexisting cycle, exchange starts at cubic order in density error,
so the quadratic charge drain of [Q2](AST-CHARGE-GAIN.md) is absent.

For a local constitutive comparison use isotropic relaxed preparations
at the same field values and both signed proper density offsets ±d.
Subtract the SC-1 pressure to obtain

    Δp = P δ² + (2P/3+R)δ³ + 3R δ⁴/4.

The even half-sum divided by `d²` is `P+3R d²/4`; the odd half-difference
divided by `d³` is `2P/3+R`. The determinant `1−d²/2` stays positive
on this domain. These two measurements distinguish the two responses
without inferring zero coupling from a null linear probe. For sine
they identify responses, not unique noncompact field values. This
tests specified states, not a prescription to freeze fields during
evolution. Analytic result following `b11144a`.
