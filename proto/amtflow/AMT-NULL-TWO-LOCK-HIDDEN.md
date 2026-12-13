# Can a locked phase hide finite work from a tensor movie?

## Freeze AT259

For the [locked emitter](AMT-NULL-TWO-LOCK.md) test
uniform stability of the optical, axis and signed
energy observations of [AT241](AMT-NULL-TWO-ENERGY-INVERSE.md)
over a fixed positive duration and all of space.
Use compact flat launches of fixed nonzero work,
no initial hidden displacement or field, and resolve
frequency dependence, homogeneous negative-norm
rates and integrated charges. Distinguish an inverse
failure in specific norms from nonuniqueness.
Check if a signed relative scalar changes the result.
Analytic only.

## Result · finite work can vanish in every fixed-order local movie norm

There are compact flat releases with a prescribed
positive relative work and zero diagonal excess
charge for which F, the optical metric, the first
axis and the signed energy perturbation all tend to
zero relative to rest in spatial L², including any
fixed finite number of spacetime derivatives on
any fixed time window. The phase oscillator still
carries that work. At a quarter period even the
[AT241 rate norm](AMT-NULL-TWO-ENERGY-INVERSE.md)
can miss it. A spatial inverse derivative on the
field itself, or a signed relative value and its
rate, changes this particular test.

### 1. Launch and exact normalization

Use [AT250](AMT-NULL-TWO-LOCK.md) in mass units.
For a fixed nonzero real smooth compact f take
`X=x/L`, `δ=L^(−3/2)` and prepare

    π_χ,φ=1±δ b_L f(X),     φ=χ=0,     F=0.

Here and below the upper sign belongs to χ. Use
the exact inverse rates H′. Thus z and all spatial
gradients vanish, Gauss holds and both total spatial
momentum and excess diagonal charge are zero. The
signed translation energy above rest has the same
integral as relative work because the subtracted
charge vanishes. The latter is

    𝓔=b_L² ‖f‖₂²/3+O(L^(−3)).

The H sum is even in the deviation; Taylor after
changing volume gives the error also in the first
b derivative locally near any b positive. For
any fixed `𝓔>0` the implicit function theorem gives
`b_L=b+O(L^(−3))`, `b=√(3𝓔)/‖f‖₂`, matching
work exactly. Opposite deviations (negate f) give
the same work and charges. Thus adding these global
numbers to a record cannot distinguish that pair.

### 2. Uniform control for fixed bath duration

In `(t,X)` the symmetric balance law has its spatial
matrices multiplied by `l=1/L`; its smooth source
is unscaled. For fixed T and any finite derivative
order k, use initial regularity above `2k+8` in X.
Symmetric energy estimates near rest give existence
on `[0,T]` for L large, with state perturbation
bounded by `C_{T,k} δ` in those norms: the energy
growth coefficient is bounded on a fixed small
ball independently of `0≤l≤1`. Subtracting the
linearization, the source remainder and the flux
remainder after one spatial derivative cost at most
`C_{T,k} δ²` one order lower. Duhamel in these
scaled norms, followed by the equations for time
derivatives, bounds the error by `C_{T,k} δ²`
through k derivatives. The initial data in the
canonical relative entries are exactly linear.
The unit outer cone bounds X support uniformly
on this fixed interval. No estimate is being
extrapolated to times growing with L.

The linear common mode and G vanish. The relative
mode obeys the massive equation with spatial operator
`l² Δ_X/3`. Equivalently by the forced oscillator
formula, writing `f_L=b_L f`,

    j=δ f_L cos t+O(δ l²+δ²),
    z=(2/3) δ f_L sin t+O(δ l²+δ²).

The linear error of replacing the spatial equation
by the point oscillator is bounded by integrating
`l² Δ_X z_lin/3` against the bounded sine kernel,
with the same order for fixed derivatives by using
smooth f. The first spatial gradients are
`g_φ=−l ∇_X z_lin/2`, `g_χ=l ∇_X z_lin/2`
to linear order. Therefore

    E_F=(2h/3) δ l ∇_X f_L sin t+O(δ l³+δ²),
    b_F=O(δ²),     u_sp=(1/3) δ l ∇_X f_L sin t
                                      +O(δ l³+δ²).

The time entry of the normalized first axis has
no linear perturbation. Neither the actual energy
perturbation ρ nor the symmetric signed scalar
of [AT242](AMT-NULL-TWO-READOUT.md) has a first
variation on the differential mode. Both are
`O(δ²)` in scaled norms. The optical metric with
the original q is baseline up to fourth field
order. In physical L² the volume multiplier is
`L^(3/2)=1/δ` and spatial derivatives only gain
powers of l. Thus the entire specified record,
including its fixed-order derivatives, is
`O_{T,k}(l+δ)` relative to rest. This statement
is for an L²-based record, not an L¹ estimate
of the energy or a relative precision at each point.

### 3. Which measurements recover the lost size?

The oscillator norm in physical space satisfies

    ‖j‖₂²+(9/4) ‖z‖₂² = 3𝓔+O_T(l²+δ).

In particular opposite launches stay separated
by twice the leading oscillator norm. Their observed
records approach one another even though their work
and charge inputs are exactly the same. This defeats
uniform stable decoding in the indicated positive
Sobolev movie norms; the observation need not be
exactly equal at any finite L.

In the homogeneous spatial negative norm, scaling
instead multiplies by `L^(5/2)`. The X remainders
above obey the same bounds in that norm by uniform
support, Hölder and dual Sobolev. By Plancherel
`‖∇f‖_Ḣ⁻¹=‖f‖₂`. Consequently

    ‖E_F‖_Ḣ⁻¹=(2|h|/3)√(3𝓔) |sin t|+O_T(L^(−1/2)),
    ‖∂t E_F‖_Ḣ⁻¹=(2|h|/3)√(3𝓔) |cos t|+O_T(L^(−1/2)).

At release the negative-norm **rate** detects the
mode. At `t=π/2` it tends to zero, as do the other
listed rate entries in that norm, while the values
are small in L². Thus the old unweighted-value,
inverse-derivative-rate pairing cannot be uniform
on general locked slices. The field value itself
in the negative norm detects this quarter-cycle.
Alternatively z and `z_t` in L² see both quadratures
because `z_t=2j/3+O_L²(δ)` here. This is not a
proof that one signed scalar suffices for arbitrary
common and differential data. Nor is it a reason
to store z alongside gradients already determining
it under known exterior conditions.

The gap converts an initially visible differential
rate into a value with very little spatial gradient.
This explains the distinction from the unlocked law.
The frequency window and support refer to the jointly
specified bath, not a preferred numerical cutoff.
Analytic deduction after `c0c643a`.
