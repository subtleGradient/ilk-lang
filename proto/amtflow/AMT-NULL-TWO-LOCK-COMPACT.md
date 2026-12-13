# Can a compact pump reach the nonlinear threshold before its edge breaks?

## Freeze AT254

Transfer [AT253](AMT-NULL-TWO-LOCK-EXIT.md) to genuine
compact flat rates in three space dimensions. Control
both the pump edge and modulation edge throughout the
logarithmic time, including transverse radiation and
the full constraints. Give a sufficient radius and
work scaling, local integrated response and actual
dependence on the seed. No periodic boundary or
prescribed later input. Analytic reverse test only.

## Result · a compact threshold with globally vanishing modulation

At fixed weak A, fixed h and mass, let ε tend to
zero and fix **any** `0<α<2/3`. A pump radius of
order `ε^(−α)` in mass units suffices for a positive
load threshold independent of ε on a fixed detector
ball. The modulation tends to zero even in any fixed
global Sobolev norm at release. The **pump** does
not: its work grows like `ε^(−3α)`. These are
constructed instability tests, not localized survivors.

The issue with merely applying [AT252](AMT-NULL-TWO-LOCK-RELEASE.md)
is that its finite-window Gronwall constant could
require an enormous taper when the window grows.
Use a finite slow-spatial expansion in addition to
the [AT253 nonlinear expansion](AMT-NULL-TWO-LOCK-EXIT.md).
The slow pump edge has no fast spatial oscillation;
the fast modulation edge lies entirely on a constant
pump plateau.

### 1. Data and the two time scales

Keep AT253 units, selected harmonic k, exponent γ
and detector phase. Center the plateaus at the
detector, translating the fast cosine accordingly.
Put `δ=ε^α`, `X=δ x`, and take fixed smooth cutoffs
`0≤f,g≤1`, f one on the unit ball and supported
inside the double ball, g one through radius three
and zero beyond four. Initial momenta are

    (π_χ,π_φ)=(1,1)+A g(X)(1,−1)+ε f(X) v₀ cos(k x₁),

up to the specified translation. Here v₀ is the
bounded real pair from the symmetrized maximal
eigenmode. Both clock values, gradients, z and all
gauge fields are zero initially. Use the exact
inverse rates. The original and G momenta agree at
release. All constraints hold with no edge sources.

Write `b(t)=ε exp(γt)` and choose the detector
time T of AT253 with `η/ρ<b(T)≤η` for fixed small
η. Thus `T=γ⁻¹ log(1/ε)+O(1)` and `δ(T+2)→0`.
Throughout this window put `w=b^(α/2)`. In particular
`b≤w` and for every fixed power M,

    δ(1+t)^M ≤ C_M w,      0≤t≤T.

This follows directly by dividing the two sides,
using `ε^(α/2)(1+t)^M exp(−αγt/2)` bounded.

### 2. Build a comparison that includes the entire taper

Use the full three-dimensional symmetric balance law
in the G chart with both momentum deviations, both
spatial gradients, z, D and magnetic G. Its fluxes
and sources are smooth near the uniform orbit by
Legendre inversion. The curl and gradient equations
give the propagated constraints; for a comparison
with residual one may use the evolution rows on
unconstrained entries as well. Use the ansatz

    U_app(t,x)=Σ_{p+q≤J} ε^p δ^q U_pq(t,x₁,X),    X=δx,

where the fast argument is periodic with period
from AT253. Apply `∇=e₁∂fast+δ∇_X` before collecting
orders. `U_00` is the exact homogeneous orbit of
amplitude `A g(X)` at each X. Only `U_10` has
nonzero higher initial data, the f-weighted mode.
At each positive order solve the linearization about
`U_00` in t and the fast argument, forced by already
determined terms. A slow derivative carries one
extra q, so no new-order X derivative enters this
solve. Source and flux Taylor products with two or
more positive-order factors also use lower orders.

The following bounds hold with any fixed finite
number of X and fast derivatives, constants depending
on the order. They also hold for one time derivative
by the equations.

* At `p=0` all profiles are independent of the fast
  argument and grow at most polynomially in time.
  At leading order this follows by differentiating
  the smooth family of periodic orbits in amplitude,
  including zero by the turning-point expansion of
  [AT251](AMT-NULL-TWO-SIDEBAND.md#1-two-different-mean-conditions).
  For higher q, the homogeneous linear propagator
  is polynomially bounded uniformly for amplitude
  between zero and A. Indeed the mean momentum is
  constant and the relative oscillator in `(j,z)`
  at fixed mean has a two-by-two monodromy with
  both eigenvalues one: time shift and determinant
  one, including the linear oscillator limit at
  zero amplitude over its limiting period. The
  mean momentum adds a triangular constant mode;
  the spatial gradients and gauge entries at zero
  frequency are constant. Hence a fixed power of
  monodromy minus identity vanishes by Cayley–Hamilton,
  with bounded entries and uniformly bounded periods
  bounded away from zero. Iteration and bounded
  partial periods give the polynomial bound from
  any starting time. Forced integration and
  differentiation in X preserve polynomial growth
  by induction. All pure slow corrections of positive
  q vanish locally where g is constant.
* At `p>0` the profiles are supported within
  `supp f` in X, where the homogeneous background
  is exactly the A orbit. Their fast Fourier indices
  have magnitude at most p times the selected index,
  by addition of indices. The full linearized fast
  system there is the longitudinal oscillator pair
  plus free Maxwell and constant transverse gradient
  entries: N starts at fourth order about F zero,
  and the pressure Hessians at zero spatial gradient
  have no rate-gradient cross terms. The free and
  constraint modes add no exponential growth.
  For `q=0` the AT253 estimates give `C_p exp(pγt)`,
  since the first mode is an actual eigenmode plus
  its reverse. For `q>0` allow a polynomial in t
  times `exp(pγt)`. Indeed on each finite harmonic
  collection the propagator is bounded by a polynomial
  in elapsed time times `exp(γ(t−s))` by Jordan form,
  even for resonant forcing. Integration, products
  and slow derivatives preserve the claimed bound.
  This step includes transverse edge fields; the
  taper is not treated as a plane solution.

It follows that each weighted positive-order term
and its fixed derivatives are bounded by `C_J w^(p+q)`.
For q positive use the spare polynomial allowance
in §1; for q zero there is no polynomial loss.
The leading profile stays small; its physical spatial
derivatives of positive order are uniformly bounded
since each slow derivative brings δ. Thus for fixed
J and sufficiently small η the comparison stays
in a fixed regular chart with fixed bounds on any
prescribed finite number of physical derivatives.
By Taylor with integral remainder its residual and
its first s spatial derivatives are pointwise bounded
by `C_J w^(J+1)`: the omitted slow derivative of
the last order carries another δ, and each other
uncancelled monomial has total degree at least J+1.
These are finite-order estimates, not convergence
of a two-parameter series.

### 3. Uniform local stability through the growing window

Take an integer `s≥5`. Compare to the exact compact
solution in Hˢ uniformly over space, using the supremum
of the square-root symmetric energies with weights
`exp(−√(1+|x−y|²))` over centers y. This norm is
equivalent to the supremum of local unit-ball Hˢ
norms by a bounded-overlap cover and summable
exponential tails. The weight derivative is bounded
by the weight. For each center the differentiated
symmetric energy estimate has the usual bounded
additional flux term from that derivative. In the
commutators take low factors in uniform local
Sobolev embedding and high factors in weighted L²,
or sum unit-ball product estimates with comparable
weights on doubled balls. Consequently, in a fixed
small difference neighborhood, the supremum error
obeys the integral Gronwall bound with kernel
`C₀ exp(C₀(t−s′))` against the uniform local Hˢ
residual and zero initial difference. Equivalently
integrate the squared inequality before taking the
supremum and enlarge C₀. Constants depend on the
chart and a fixed comparison derivative bound through
`s+1`, not the volume or T.

Fix these bounds first. Choose finite J with
`(J+1)αγ/2>C₀`, then η small enough for §2 to
respect them. The error is bounded by
`C′_J w(t)^(J+1)` by integration. Shrinking η
closes the bootstrap and gives continuation through
T: the chart and Lipschitz bounds are uniform and
the exact smooth compact data have finite higher
norms for each ε. This argument needs neither exact
constraint satisfaction by the truncated comparison
nor a correction projection; the true initial data
satisfy the constraints and the exact evolution
preserves them.

### 4. A finite volume sees the load

The detector's backward unit cone through T is
strictly inside both plateaus for small ε. Hence
by uniqueness the actual solution there is exactly
the AT253 periodic plane solution. In particular
`E_F(T)≥e_*>0` at the chosen point with the reduced
threshold for arbitrary ε. The plane solution has
a uniform bound M on the spatial derivative of E_F
through this interval by the same Sobolev estimates.
On a fixed ball of radius `r₀≤1` with `M r₀≤e_*/2`
the field has the same sign and `R≥e_*⁴/64`.
The spatial integral of R there is therefore at
least `4π r₀³ e_*⁴/192`. This is optical response,
not a second count of independent Maxwell energy.

The initial rate modulation relative to the same
taper without a seed has Hˡ norm at most
`C_l ε δ^(−3/2)` for every fixed integer l, by
product differentiation and smooth inversion. It
tends to zero. The unmodulated preparation has
exactly zero field on the detector cone by homogeneous
uniqueness. Total initial work in either experiment
is comparable to `A² δ^(−3)` by positivity at
release; the **fraction** in a fixed ball at T
need not be appreciable. Lengths and times above
are in `1/m` units; profiles, bath and detector
transform together under boosts. This construction
neither bounds the optimum aperture nor establishes
an isolated product after pump removal. Analytic
deduction after `2ca7d4f`.
