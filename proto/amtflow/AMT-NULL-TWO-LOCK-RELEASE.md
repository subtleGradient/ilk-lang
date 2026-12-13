# Can a flat compact rate launch excite the growing clock mode?

## Freeze AT252

For [AT251](AMT-NULL-TWO-SIDEBAND.md) require initially
flat equal clock values, zero F, compact temporal rate
deviations and no further forcing. Check Floquet phase
compatibility, detector sign and gain in E and invariant
load, nonlinear errors, and smooth existence including
the taper through each finite experiment. Distinguish
fixed gain from saturation and price the growing support.
Analytic reverse test, not a discovery campaign.

## Result · exact flat data project onto a growing and a decaying mode

Arbitrarily large **finite** gain relative to a rate
modulation is accessible in the locked comparison
from one simultaneous compact release. The initially
zero electric field and optical load become nonzero,
with a signed field test at integer pump periods.
This is not seed-independent output. The test uses
a deliberately prepared modulation and a broad
oscillating background, not spontaneous structure.

### 1. Reverse the perturbation at a turning point

Use the dimensionless m units of [AT251](AMT-NULL-TWO-SIDEBAND.md)
for coordinates and potentials. Take `K²=5/4`,
`k=A K`, period `P=2π/ω` and positive exponent
`s=A²(5/24+O(A²))` at small fixed positive A.
Set the background at `j=A`, z zero at release.
The periodic coefficients in the four sideband
rows are even in time since j is even. For any
growing solution `(U,Z,B,J)(t)` of those rows
including its exponential, the solution

    (−U,−Z,B,J)(−t)

decays forward. Take half their sum, times a spatial
factor `cos(kx)` along the first axis. Both potential
perturbations are exactly zero initially. Only the
two momentum entries must be prepared.

Normalize the growing mode by first cosine coefficient
one in its periodic J. From the second projected
row the sine coefficient tends to one at this K.
At phase zero its amplitudes satisfy

    J₀=1+O(A²),     B₀=A+O(A³),
    Z₀=−1/3+O(A²),  U₀=O(A).

The values follow by the analytic periodic inversion
and Sobolev evaluation in AT251, using its algebraic
equation for Z. At time `T=N P` with positive integer N,
the summed mode has potential amplitudes
`(U₀,Z₀) sinh(sT)` and momentum amplitudes
`(B₀,J₀) cosh(sT)`. There is no projection loss
growing with N.

### 2. Actual fields at a fixed phase

On the interior plateau set initial absolute clock
momenta

    π_χ=1+A+ε(B₀+J₀) cos(kx),
    π_φ=1−A+ε(B₀−J₀) cos(kx).

Choose the rates by the exact inverse H′, both
clock values constant zero and F zero. These are
the correct momenta since the wedge and overlap
vanish initially. No longitudinal field is inserted,
and both divergence constraints hold. The interior
plane evolution has zero displacement and magnetic
field by symmetry and the gauge equations.

At integer periods put `a_±=H′(1±A)`. The first
variation of `φ_t χ_x−χ_t φ_x` is the gradient
of `(a_−−a_+)U+(a_−+a_+)Z` there. At `kx=π/2`
the nonlinear electric field therefore obeys

    E_F(T)=ε h k L_A sinh(sT)+O_T(ε²),
    L_A=−[(a_−−a_+)U₀+(a_−+a_+)Z₀]=2/3+O(A²).

Indeed the zero-flux inverse has derivative h at
zero wedge. The sign for ε positive is that of h.
The actual invariant `R=E_F⁴/4` has leading term
`ε⁴ [h k L_A sinh(sT)]⁴/4` with error `O_T(|ε|⁵)`.
The optical speed square decreases by R. This is
a longitudinal response, not a transverse light
flux. At fixed A both `|E_F|/|ε|` and `R/ε⁴`
can exceed any prescribed finite thresholds by
choosing N first and ε sufficiently small afterward.
This avoids a ratio to zero initial electric work.

### 3. The preparation can be smooth over the entire experiment

For fixed A,T use a smooth compact cutoff η equal
to one on a ball about the detector of radius
`T+2` or larger. Multiply **all deviations from one**
in the momentum data by η before inverting to rates.
All momenta then stay in a fixed weak interval.
Choose the plateau radius and taper width of order
D, with `D>T+2`, by rescaling a fixed unit bump
centered at the detector. The same data are flat
and zero-field throughout. At ε zero compare in
each initial ball of radius `T+2` to the spatially
uniform solution with A replaced by A times the
cutoff at its center. Those reference solutions
have fixed diagonal charge and small oscillator
energy uniformly in `[0,A]`; for small A the entire
orbits stay strictly inside the regular chart.

Here are details ensuring that the outer taper
does not invalidate the inner test. Extend each
local difference from its constant initial reference
to zero outside radius `T+3` using a smooth cutoff.
This can be done directly on momenta, with all
initial spatial gradients and gauge fields zero.
For any fixed integer `l≥7` the Hˡ difference is
bounded by `C_{T,l,A}(1/D+|ε|)` uniformly in the
center, by the derivative bounds on the scaled bump
and the mean value theorem. The symmetric first-order
system of [AT250](AMT-NULL-TWO-LOCK.md) about each
uniform reference has a small Hˡ neighborhood on
`[0,T]`: the differentiated symmetric energy estimate
there has `d‖difference‖/dt≤C_{T,l,A}‖difference‖`
while inside a fixed small Sobolev ball, by smooth
coefficients, the regular time inverse and Sobolev
embedding. Constants are uniform on the compact
family of references. Gronwall and continuation
give the desired window by taking D large and
|ε| small. Local solutions agree on overlapping
backward domains by the unit outer cone, so they
give a smooth solution everywhere through T.

In the plateau domain the solution equals that
of the periodic plane problem by the same uniqueness.
On this fixed interval the plane solution is twice
differentiable in ε in a lower Sobolev norm by
differentiating the symmetric system with one
derivative to spare per differentiation. The
electric error in §2 is bounded by `ε²/2` times
the supremum of the absolute second derivative
at the event on that small parameter interval.
For strict signs take this error below half the
linear magnitude. No uniform remainder as T grows
has been asserted.

For `|ε|≪A` the launch work is bounded above and
below by fixed multiples of `A² D³` in dimensionless
coordinates by positive relative energy and the
plateau. Restoring physical lengths gives volume
factor `m⁻³`; times scale by `m⁻¹`. This preparation
cost grows at least cubically in the chosen duration
at fixed A. Both the seed response and the aperture
are specified in the bath carried under joint boosts.
There is no late forcing, damping or continuation
past a singularity. Analytic deduction after `b15af37`.
