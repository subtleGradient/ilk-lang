# Is a positive amount of work permanently radiated as skew?

## Freeze AT184

Combine the [AT182 detector](AMT-NULL-RADIATION.md)
and [AT183 scattering tail](AMT-NULL-PUMP-DECAY.md).
Seek a nonzero asymptotic Maxwell energy with quantitative
amplitude dependence, justified exchange of limits and
cone separation from every acoustic branch. Test stability
under compact drive changes and the equal-profile control.
Analytic only.

## Result · the outgoing energy survives the infinite-time limit

For the compact rate drive of [AT182](AMT-NULL-RADIATION.md)
and sufficiently small nonzero amplitude δ, the full
[AT181](AMT-NULL-PUMP.md) history radiates a positive
amount of asymptotic Maxwell energy. This persists on
an open set of profiles. In fact radiating profiles are
dense among pairs of compact rates with fixed support
ball in the small-amplitude coefficient test. This says
nothing about discrete survivors.

### 1. A uniform error for the scattered field

Use launch radius L and a bounded set of smooth profiles
`(f,h)` in H²⁰, with the uniform clock φ, χ and σ rates
`1+δ f,1+δ h`, no spatial gradients and no initial
two-form. Take κ fixed nonzero. Let `S(t)` be the linear
group in [AT183](AMT-NULL-PUMP-DECAY.md), `S_M` its
Maxwell block, and `U₁(t)` the free first variation.
In the original D,b normalization write `M(t)=(D,b)`,
`M_∞` for its free scattering datum, and `M₂` for the
forced Maxwell solution of AT182 with h now arbitrary.
The quadratic source is `κ∇u_f×∇u_h` in the electric
slot, with `u_f,u_h` the free sound solutions with
zero initial displacements and the indicated rates.

The AT183 bound holds with `ε≤C |δ|`. In particular

    sup_t ‖U(t)−δ U₁(t)‖₂ ≤ C δ².

Indeed at zero time the scattering estimate places
`U_∞` within `C δ²` of `U(0)`, itself within `C δ²`
of `δ U₁(0)` by the smooth clock chart. Apply unitarity
and the tail estimate at every time. Both U and `δ U₁`
are bounded pointwise by `C |δ|/(1+t)`, the latter
by the free estimates. Hence the difference in the
bilinear source from the leading one is bounded in L²
by `C |δ|³/(1+t)`. There is **no** quadratic derivative
term in the Maxwell block; all remaining nonlinearities
there cost at most `C |δ|³/(1+t)²` by the uniform
first Sobolev norm and pointwise bounds. Thus

    ‖M(T)−δ² M₂(T)‖₂ ≤ C |δ|³ log(2+T).

The free acoustic cross product is integrable in time
in L², with tail `≤C(1+T)^(−1/2)`, by the interior L⁴
and exterior simultaneous-outgoing cancellation of
[AT183 §3](AMT-NULL-PUMP-DECAY.md#3-integrability-and-closure)
on free fields with bounded commuted norms. Therefore
`M₂,∞=lim S_M(−T)M₂(T)` exists. Combining both tails
at `T=|δ|⁻³`, for `0<|δ|<1` small enough, gives

    ‖M_∞−δ² M₂,∞‖₂ ≤ C |δ|³ log(2/|δ|).

This does not take a finite-time Taylor estimate to
infinity. The logarithmic loss comes from comparing
bilinear sources by an unweighted difference estimate.

### 2. Why later work cannot erase the coefficient

For `h=∂x f`, [AT182's null-plane calculation](AMT-NULL-RADIATION.md#2-a-null-plane-integral-with-a-fixed-sign-before-differentiation)
gave a nonzero `∂τ A` at an event `(n₀,τ₀)` on the
radiation cylinder. The integral and its derivative
depend continuously on direction and retarded time:
the source lies in a fixed compact region for τ in a
bounded set. Choose an open angular patch O and a
bounded interval I with the derivative bounded away
from zero on their closures. The same retarded proof
is uniform there. In the region

    Ω_T={x=r n : n∈O, T−r∈I}

the limit of the squared coefficient norm is

    lim ∫_{Ω_T} |M₂(T)|² dx
       = 2 (κ/4π)² ∫_{O×I} |∂τ A|² dω dτ =: b² > 0.

The volume factor cancels the inverse radius squared;
transversality gives the factor two. Since the difference
from the free scattering wave tends to zero in L²,
`‖M₂,∞‖₂≥b`. Applying §1 and the exact scattering
tail also gives

    liminf_{T→∞} ‖M(T)‖_{L²(Ω_T)}
       ≥ δ² b − C |δ|³ log(2/|δ|).

Thus for small fixed δ there is permanently escaping
work in a bounded interval of retarded time, not merely
a momentary field at one finite detector.

### 3. Energy allocation, perturbations and scope

The total asymptotic field energy is

    ½ ‖M_∞‖₂² = δ⁴ ‖M₂,∞‖₂²/2 + O(|δ|⁵ log(2/|δ|)).

This is also the limiting wave part of the conserved
relative work: higher Taylor terms in the tangent-plane
energy vanish in L¹ by pointwise decay and bounded L²
norm. The common-shift improvement has vanishing integral
in absolute value by the [AT183 Hölder bound](AMT-NULL-PUMP-DECAY.md#1-statement-and-common-shift-work)
using `‖b‖₃≤‖b‖₂^(2/3) ‖b‖∞^(1/3)`. The remaining
quadratic energy is the sum of three free acoustic
energies. For any fixed `c<ν<1`, `c=1/√3`, the
asymptotic energy outside `|x|≤νT` is precisely the
Maxwell part. Indeed free constrained components solve
scalar waves at their respective speeds. Compact smooth
constrained data give shell separation by the 3D sphere
formula; general L² data follow by density and unitarity.
For density one can first cut off Fourier frequencies
away from zero and infinity, approximate scalar potentials
or transverse vector potentials in H¹ by compact smooth
ones, then take gradients or curls. This argument does
not assume compact support of the scattering data.

The bilinear map `(f,h)↦M₂,∞` is continuous for fixed
L by the same uniform integrable product bound. Its
nonzero set is open. Along the line from any pair in
the direction of one known radiating pair the result
is a vector polynomial of degree two with nonzero
leading coefficient, hence has at most two zeros.
Arbitrarily small perturbations therefore suffice in
the coefficient test. For each such nonzero coefficient
the nonlinear conclusion holds below a profile-dependent
amplitude, not at a common amplitude for all near-zero
coefficients. Equal extra-clock profiles yield identically
zero skew by the exact symmetry control of AT181.

This is an escape of energy without a trapped particle
under the changed three-clock law, measured in the launch
bath carried with the experiment under joint boosts.
It does not restore PP's charge or justify choosing
three independent clocks as the fundamental medium.
Analytic deduction after `d1624d7`.
