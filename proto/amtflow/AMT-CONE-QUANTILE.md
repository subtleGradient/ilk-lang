# Which local pressure distributions still protect the full light cone?

## Freeze AT262

Extend [AT261](AMT-CONE-CONCENTRATION.md) to arbitrary
locally integrable pressure and energy without a
bound on their ratio. Seek a sufficient condition
using the actual local pressure distribution and
no level-wise hypothesis. Include borderline tails
below exponential, arbitrarily sparse peaks, and
the limits of the resulting integral comparison.
Analytic only.

## Result · a logarithmic tail test without a pressure-to-energy bound

Keep the [AT146](AMT-CONE-HOLE.md) local flat PP
current, integrability and launch conditions. No
lower q margin and **no** `p≤Cρ` are required here.
In fixed dimensionless units write `P=p/P_c`. On
each compact spacetime patch K through launch let

    F_K(y)=∫_{K ∩ {P>y}} (1+P) dx dt.

The full open inner light cone is cold if on each
such patch

    ∫₁^∞ log⁺(1/F_K(y)) dy/(1+y)² = ∞.                 (1)

A zero tail gives infinite logarithm. Multiplying
the measure by any fixed positive conversion factor
does not affect divergence. The criterion includes
pressure tails slower than exponential and does
not impose a uniform pointwise speed margin on
the material. It is sufficient, not claimed necessary.

### 1. Change the mass used to order the layers

Use a strict cap, its normal and high-level coordinate
d from [AT261](AMT-CONE-CONCENTRATION.md). Let
`dμ=(ρ+p) dx dt` and `M(s)=μ{0≤d<s}` on the loaded
cap. This finite measure has exactly the same null
regions as the energy. It absorbs the curvature
cost directly: `tr_E S=2ρ+3p−e≤3(ρ+p)`. The same
smoothed ramp and cold launch thus give

    W′(s)≤C M(s),      W(s)=∫_{d<s} N dx dt,
    C=3 sup ‖∂²f‖.

Assume a nonempty intrusion in the sense of positive
spacetime energy, so M is continuous with M(0)=0
and positive at every s in the layer range. For
fixed interior thickness a, integration yields

    ∫_{d<a} [N/(ρ+p)] dμ/M(d) ≤ C a.                 (2)

The expression is only used μ-almost everywhere.
Indeed it is the integral of `W′/M` from zero to a.
The rank `r=M(d)` pushes the restricted measure μ
to ordinary length on `(0,M(a))` by continuity
of the cumulative distribution, even with empty
intermediate layers.

For timelike `df=(−h,z)`, `v=z/h`, the exact
completion of AT261 gives

    N/(ρ+p) ≥ D₀ [ q(1−|w|²)/(1+q) + |w−v|² ].

As there let `b=(1−1/σ)/2`. Off `|w−v|<b`
this is at least `D₀ b²`; inside it is at least
`D₀ b/[2(1+P)]`. Define Y=P inside that velocity
window, Y zero outside. Thus (2) requires

    ∫_{d<a} dμ / [r(1+Y)] < ∞.                        (3)

The high-Y part has bounded boost, so its μ tail
`T(y)=μ{d<a,Y>y}` is at most `C_K F_K(y)` for
any compact K containing the cap, since
`ρ+p=(e+p)γ²` and `e≤P_c`. This step does not
require an exponential moment of the lab energy.

### 2. Rank the pressure in the most favorable possible order

Use `1/(1+Y)=∫_Y^∞ (1+y)⁻² dy` and Tonelli.
For each y the set `Y≤y` has mass `M(a)−T(y)`.
The least possible integral of `1/r` over that
mass is achieved by using the largest ranks:

    ∫_{Y≤y,d<a} dμ/r ≥ ∫_{T(y)}^{M(a)} dr/r
                      = log(M(a)/T(y)).

For example, cut off the singular weight at finite
height for this rearrangement and take the monotone
limit. The inequality follows by exchanging equal
mass on opposite sides of the threshold rank; it
does not assume that pressure is a function of d.
Consequently (3) forces

    ∫₀^∞ log(M(a)/T(y)) dy/(1+y)² < ∞.

Since `T(y)≤C_K F_K(y)`, this contradicts (1).
The conclusion on all interior slices follows by
the [AT146 trace argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices).
The criterion involves rest pressure and spacetime
volume, invariant under joint Lorentz transformations
of the launch apparatus and patches.

### 3. Examples and the sharpness of this ordering argument

For large y it suffices that the tail be bounded by

    C exp[−a y/(log y log log y)],       a>0,

since the resulting integral dominates a constant
times `∫dy/(y log y log log y)` at infinity. Local
integrability of an exponential with this slower
growth in P implies the bound with a smaller a
by absorbing the factor `1+P` into the exponent.
Thus the ordinary exponential in AT261 is stronger
than needed. The test also tolerates gaps between
very high pressures: it integrates the actual
logarithmic tail rather than enforcing a smooth
pointwise majorant on every level.

By contrast a tail proportional to `exp(−√y)`
at large y gives a finite integral despite all
polynomial moments. This is a real limitation of
(3): on unit rank length arrange
`Y(r)=log²(1/r)`, giving exactly that tail and
`∫₀¹ dr/[r(1+Y)]=π/2`. One can even parameterize
the rank by `s=∫₀ʳ du/[u(1+Y(u))]`; then
`M(s)=r`, `M′/(1+Y)=M`. This saturates the scalar
layer inequality. It does **not** construct a PP
tensor, solve the full divergence system or show
propagation above light. Additional geometry or
dynamics is needed to settle the remaining case.
Analytic deduction after `0d30d15`.
