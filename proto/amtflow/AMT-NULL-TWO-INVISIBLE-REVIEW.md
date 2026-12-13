# AT240 independent check: hidden packet and collision

## Freeze

The [AT240 draft](AMT-NULL-TWO-INVISIBLE.md) was visible before
freeze. Check exact constrained releases, global charges and momentum,
whole-space hiding and finite aperture against the [AT229 law](AMT-NULL-TWO-CONE.md).
Recompute the signed collision by characteristic transport including
reciprocal reaction. Reject a missing overlap, uncontrolled remainder,
or a metric distinction attributable only to a change of observer.
Analytic comparison only; no physical run or PP identification.

## Verdict · passes for the stated optical observation

Reviewed draft blob `aef0cd612e8af26ac1b30ac96a945a67d445b134`.
At the specified event the leading differences I minus II are
`(3√3/2)h δ²` in longitudinal E and `(27/16)h⁴ δ⁵` in R.
The latter distinguishes even the optical cones on the same background.

### Exact support and accounting

At release both covectors are temporal, so K, F, G, D and magnetic
flux vanish, including through the transverse taper. The gradient
constraints hold and the [AT229 currents](AMT-NULL-TWO-CONE.md#1-action-and-accounting)
give zero momentum density. For each rate z the **excess** shift
density and relative energy density are respectively

    j(z)−1,                    (z−1)j(z)−P(z²)+P(1),
    j(z)=z/√(3−2z²).

The second density has derivative `(z−1)j′(z)` with `j′>0`.
The common packet therefore costs positive energy. Each integral
splits exactly into disjoint contributions, one translated and one
fixed. Conservation and finite propagation preserve equality; raw
uniform-bath charges on all space would diverge.

For equal clocks and F zero all extra currents vanish and the two
pressure equations coincide, even off the plateau. This solution is
optically baseline. Each packet's x projection expands by at most
t on either side: the smaller initial gap is at least `2a−2`.
Before `a−1` a rest strip thus separates the exact solutions, so
uniqueness gives equality of both movies everywhere. At T the unit
backward ball sees only plateau data and misses II's common packet
since `b−1>T`. Planar comparison uses this ball, not a sound-speed
bound on the full system.

### Independent mixed solution

In the [longitudinal sector](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics)
zero initial D stays zero. Stationarity gives `E−hJ=−n′(E)=O(E³)`;
the reduced reaction `V′=−h(E−hJ)` is cubic in J. Thus neither
clock has a quadratic wedge source. For rate deviation s and gradient
g the pressure action through degree three, up to a constant, is

    s + (3s²−g²)/2 + 3s³−s g².

Only χ has a mixed term. On `ξ=x−ct ≤ η=x+ct`, a common and probe
factor with the same argument have disjoint supports; a probe at ξ
and common at η would reverse their spatial order. This leaves just
`A=f(ξ+a)/2`, `B=f(η−a)/2`. In the temporal current the cross
coefficient is `(18+2/c²)AB`; in the spatial current the two terms
cancel. For the mixed displacement coefficient U, compatibility
and current conservation then give

    −4c² Uξη = −8c(−A′B+AB′).

Set `L(ξ)=∫_{+∞}^ξ A`, `H(η)=∫_{−∞}^η B` (oriented integrals).
An exact solution is

    U=(2/c)(L B−A H).

Both products vanish in a neighborhood of the initial diagonal, so
no homogeneous correction is needed. At `ξ=−a, η=a` evenness gives
`A′=B′=0`, hence `U_x=4AB/c`. Only stationarity, not maximality
of f at zero, is needed. The pure common second gradients subtract
in J and the pure probe cancels across trials. The determinant of
the linear perturbations adds `2AB/c`. Therefore

    E_II = δ h B/c + O(δ²),
    ΔE   = δ² 6h AB/c + O(|δ|³),
    ΔR   = E_II³ ΔE + O(δ⁶) = δ⁵ 6h⁴ AB⁴/c⁴ + O(δ⁶).

Here `R=E⁴/4`, `A=B=1/2`. For fixed T smooth compact data can
be made small in, for example, H⁸ of the first-order deviations.
The symmetric energy estimate about constant rest keeps that norm
small through T; successive linearized estimates through three
amplitude derivatives leave at least H⁵ for point evaluation.
Taylor's bound by the third derivative then suffices for ΔE:
its cubic error multiplies three order-δ factors in ΔR. No
long-time uniformity is required.

### Metric versus frame

For signature `−+++` a covariant representative is
`g=η_flat+R u♭⊗u♭`. Relative to the background its mixed eigenvalues
are `1−R,1,1,1`; their ratio is independent of conformal normalization
and of any joint boost. Thus a change of axis cannot erase ΔR, while
at R zero the metric carries no axis information at all. This tests
the prescribed optical readout, not equality with the full principal
symbol or failure of [recovery with an observed axis](AMT-NULL-TWO-INVERSE.md).
