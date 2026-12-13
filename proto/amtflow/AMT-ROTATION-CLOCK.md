# Can an infinite periodic spectrum keep the loaded clock breathing?

## Freeze AT86

Drop the finite frequency hypothesis of [AT85](AMT-ROTATION-BAND.md).
Test periodic smooth finite-energy motion using the stationary
axis response and the nonlinear work flux. Include possible
escaping streamlines, vanishing energy, unbounded inverse
coefficients near vacuum, and exact phase transport. Distinguish
stationarity of energy from stationarity of the vectors and
from a spectral cutoff. Analytic only.

## Result · finite energy prevents periodic breathing of g

For any smooth periodic solution in the [AT85](AMT-ROTATION-BAND.md)
stationary cold transverse class with finite integrated energy,
g is independent of time. No upper harmonic number, small
frequency, radial symmetry or uniform lower bound on the
amplitude is needed. This statement alone does not exclude
an infinite set of harmonics sharing the same stationary g.

### 1. Two fluxes and one scalar transport equation

Use the material rest foliation and the regular branch
`2/3<g≤1`. The one-form is spatial because `p=0`. Denote the
stationary axis response and the field work flux by

    P=(1/g−g) E×b,      F=−g E×b,      H=(1−g²)/(4a).

Indeed `E=g d` and the [AT64 energy equation](AMT-ROTATION-MASS.md#1-assumed-identification-and-canonical-signs)
gives `H_t+div F=0`. The [material label equation](AMT-ROTATION-HARMONIC.md#1-what-the-material-actually-measures)
gives `P_t=0`. The energy flux has `|F|≤c H` by the
positive quadratic energy bound. Thus the time mean `W=⟨F⟩`
over a period is smooth, bounded, divergence free and in
spatial L¹. Finite energy on one slice suffices by the work
equation integrated over shrinking balls.

On the open set `P≠0`, H is strictly positive throughout
the period and

    F=−f(H)P,     f(H)=1/(4aH)−1>0,
    M(x)=⟨f(H)⟩,     W=−M P,     y=f(H)/M.

These are smooth there by compactness of a single time period
locally in x. Where P vanishes, F vanishes pointwise also
at g one since all fields then vanish. Hence the open set
is exactly `W≠0`. No inverse energy is evaluated on its
boundary. Since `F=W y` on the open set, conservation gives

    W·∇y + c(x,y) ∂t y=0,
    c=−M/[4a(1+M y)²],      c_y=M²/[2a(1+M y)³]>0.

Here c is the phase transport coefficient along a stationary
spatial vector field, not a physical wave speed.

### 2. Why escape to infinity cannot sustain an open set of phases

The spatial flow Φ_s of W is complete by bounded speed, smooth
and volume preserving. It stays in `W≠0` for finite s if
started there, by uniqueness. Almost every starting point
there returns arbitrarily near itself along unbounded positive
integer times. The infinite volume of space requires an argument.

For any bounded open ball take the set D of points of that
ball in `W≠0` that never revisit the ball at a strictly positive
integer time. The sets `Φ_j D`, j nonnegative integers, are
disjoint. For `L(x)=∫₀¹ |W(Φ_s x)| ds`, volume preservation
gives `∫ L=∫ |W|<∞`. Therefore

    ∫_D Σ_{j≥0} L(Φ_j x) dx ≤ ∫ L.

For almost every x in D the forward path has finite total
length and converges to a finite point, necessarily a zero
of W. This is incompatible with D of positive measure:
restrict to a positive-measure subset whose entire paths stay
in a fixed bounded ball (possible by countable exhaustion).
The integer images of that subset would be infinitely many
disjoint sets of equal positive volume in this ball. Thus
D is null. Taking the last visit also excludes almost every
point with finitely many visits. A countable base of balls
gives the asserted recurrence. This is a statement about
the mean flux, not material worldlines.

### 3. Smooth periodic phase cannot steepen indefinitely

At a recurrent x and any initial phase t₀ follow `x(s)=Φ_s x`
and `t′(s)=c(x(s),y₀)` with `y₀=y(x,t₀)`. The transport
equation ensures y remains y₀ along this path. For any finite
s the coefficients are regular along the compact path inside
the open set; t can be read modulo the period. Differentiating
the equation in t shows that `z=∂t y` satisfies

    z′=−c_y(x(s),y₀) z².

If `z(0)<0`, its reciprocal evolves from a negative value with
positive derivative c_y. The integral of c_y diverges in the
forward direction: take a closed neighbourhood of x inside
`W≠0` where c_y at y₀ has a positive lower bound. Infinitely
many visits to a smaller neighbourhood and bounded spatial
speed give disjoint intervals of a common positive duration
in the larger one. The reciprocal would reach zero at finite
s, impossible for a smooth solution. Thus every phase at a
recurrent point has nonnegative derivative. Periodicity forces
the derivative to vanish identically. Density of those points
and continuity give `H_t=0` on `P≠0`. On the interior of its
complement use `F=0` and conservation; continuity covers the
boundary. Since g is positive it is stationary too.

The proof does not assert that the flux lines close, or
replace time evolution by a spatial flow. It uses the physical
energy equation in its reference frame, transformed together
with the bath under joint boosts. A moving material response,
nonzero longitudinal potential, an infinite-energy sheet or
a different ratio of work flux to axis derivative may evade
the argument. Analytic deduction after `e7701b4`.
