# Can the optical tensor miss a future collision?

## Freeze AT240

For [AT239](AMT-NULL-TWO-INVERSE.md) omit the separately
supplied axis. Compare F and the optical metric with
rest speed `q²=1−R(F)` and undeformed baseline metric
at q one. Seek smooth compact flat releases with equal
whole-space visible histories on a positive interval
but different later F and invariant load. Control the
first distinguishing coefficient, reaction, aperture
and errors. Test equal global charges and momentum.
Analytic only; no identification with the PP tensor.

## Result · identical optical histories and charges can precede different loads

In the [two-clock emitter](AMT-NULL-TWO-CONE.md) a
common sound packet can be invisible even to a
whole-space movie of the optical metric and F.
Its subsequent collision with a one-rate disturbance
changes the **invariant** optical response. The
effect survives the reciprocal pressure reaction.
This costs a missing axis observation relative to
the [AT239 inverse](AMT-NULL-TWO-INVERSE.md).

### 1. Hide motion, not work

Choose a nonnegative smooth even bump f supported
in `|x|<1` with `f(0)=1`. Fix `a>2`, `c=1/√3`,
and multiply longitudinal translates of f by a smooth
compact transverse cutoff equal to one on a disk
of radius greater than `T=a/c` plus one. Put a probe
centered at `x=a` in the initial χ rate only. In
experiment I place another packet at `x=−a` in
**both** rates. In II move this common packet to
`x=−b`, `b>a+2T+2`. All rate deviations are δ times
the indicated profiles; the clock values are initially
zero, F zero. Thus the two charges, total relative
energy and linear momentum agree exactly by disjoint
support and translation; the initial spatial momenta
vanish pointwise. Gauss holds since K and G vanish.
Neither a matching center of energy nor equal local
stress is asserted.

Alone, the common packet evolves with `φ=χ` by the
pure scalar equation, `F=G=0`, an exact solution.
It has `q=1` so the optical metric is the baseline
irrespective of the moving axis. By the unit outer
cone and uniqueness, until `t<a−1` the common and
probe support cones are disjoint in both experiments.
The separate solutions glue across rest. Thus all
visible histories agree exactly on any closed interval
strictly inside this window. The common packet is
not a zero-energy gauge transformation.

### 2. A signed planar collision

At `(t,x,x_T)=(T,0,0)` the finite aperture includes
the entire backward unit cone of the event in its
plateau. The remote packet in II cannot reach it.
Use the exact longitudinal reduction at D zero from
[AT232](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics).
The wedge correction to the pressure equations starts
at cubic order. Through order two each clock evolves
by its own exceptional pressure; the gauge readout
is `E=h J+O(J³)`, `J=φ_t χ_x−χ_t φ_x`, magnetic
zero. Thus the quadratic cross effect in χ must be
computed, not dropped as an independent linear wave.

For a single clock write `u=φ_i−t`, `s=u_t,g=u_x`.
Expansion of `m=(1−4s−2s²+2g²)^(−1/2)` gives
the temporal and spatial currents

    m(1+s)=1+3s+9s²−g²+O₃,    −m g=−g−2s g+O₃.

In the backward acoustic triangle only the right-going
common wave and left-going probe can overlap. Indeed
`ξ=x−ct≥−a`, `η=x+ct≤a`, `ξ≤η`, and the two
outgoing away-going pieces cannot meet the opposite
packet. The approaching linear rate coefficients are

    A(ξ)=f(ξ+a)/2,      B(η)=f(η−a)/2,

with gradient coefficients `−A/c,B/c`. In χ the
mixed quadratic current is `24 AB` temporally and
zero spatially. Thus the displacement cross coefficient
U with zero initial data satisfies

    U_tt−c² U_xx=−8 ∂t(AB).

The purely common second coefficient cancels between
the clocks in J; the pure probe term is the same in
both experiments. By the interval wave formula

    U_x(T,0)=−4/c ∫₀ᵀ [∂t(AB)(s,c(T−s))
                              −∂t(AB)(s,−c(T−s))] ds.

The partial derivative is at fixed x. On the right
endpoint B is at its peak, `B′=0`, and integration
of `−c A′ B` gives `−A(−a)B(a)/2`. On the left
endpoint A is at its peak and integration of `c A B′`
gives `A(−a)B(a)/2`. Hence `U_x=4AB/c` at the
event. The determinant J contributes another
`A B/c−B(−A/c)=2AB/c` from the linear rates and
gradients. Writing A,B now for their peak values,

    E_II = δ h B/c+O_T(δ²),
    E_I−E_II = δ² 6h AB/c+O_T(|δ|³),
    R_I−R_II = δ⁵ 6h⁴ A B⁴/c⁴+O_T(|δ|⁶).

The last line uses the exact longitudinal invariant
`R=E⁴/4`. In particular positive small δ increases
the load in I for either sign of h. The metric
speed squares in the respective first rest frames
differ by minus this invariant difference.

For fixed geometry, the smooth symmetric problem on
`[0,T]` admits a uniform small-data interval in δ
by [AT229](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables).
Differentiate three times in amplitude with one
spatial derivative lost per differentiation and enough
remaining for point evaluation. The cubic E error
is at most `|δ|³/6` times the sum of the suprema
of the third amplitude derivatives on the interval;
the invariant error follows by factoring the fourth
powers. There is no infinite-aperture limit and no
claim of a uniform threshold for arbitrary separation.

Thus even the entire observed past from release for
a positive duration plus the specified total charges
does not determine the later optical record. This
does not contradict hyperbolicity or AT239: the common
clock motion differs locally and the normalized axis
is not read from a baseline optical metric. All slices,
profiles and the comparison event transform jointly;
R is a Lorentz scalar. This is a comparison-state
obstruction, not a statement that the PP tensor loses
the same information. Analytic deduction after `1abc172`.
