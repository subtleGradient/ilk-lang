# What is the sharp weak-gradient energy threshold of the periodic pump?

## Freeze AT195

Keep [AT193](AMT-NULL-PHASE.md), both exact shift charges,
zero momentum and angular momentum. Test `a=1/√2` and
both sides by compact alternating phase layers, solving
Gauss exactly. At equality retain quartic work and bound
taper, phase transition and charge compensation errors.
Distinguish a weak-gradient ground property from the
uniform-tilt instability and from dynamical access.
Analytic only.

## Result · rest loses the energy test already at equality

For the [periodic comparison](AMT-NULL-PHASE.md) a
positive weak-gradient neighborhood at arbitrary support
size exists exactly for `a<1/√2`. At and above this
threshold the energy difference at both rest charges
and zero momenta is unbounded below, even with arbitrarily
small pointwise derivative and field deviations. Thus
the [uniform tilt band](AMT-NULL-PHASE-BAND.md) cannot
be turned on while retaining this ground property.

### 1. The lower side and the exact constrained slice

Use the exterior bath and the two charges of AT193.
Write d for the Euclidean norm of the three rate
deviations, spatial gradients and laboratory E,b.
In a fixed small regular closed ball the tangent work
differs from

    [Σ(3(φ_it−1)²+|∇φ_i|²)+|E|²+|b|²]/2

by at most `C d³`, with C the supremum norm of its
third derivative divided by six there. The improvement
`−f(X)b·∇Y` costs at most `a d²/√2`. Thus for
`a<1/√2` take `C d≤(1−√2 a)/4`. No phase smallness is
needed. Subtracting the common charge leaves the actual
energy difference at fixed charges.

For the converse prescribe initial values

    φ=−Y/2,   σ=Y/2,   χ=X,   all rates one,   D=0.

Here D is the metric-dependent displacement. The
spatial charge vanishes identically by parallel gradients
of φ and σ. Choose b by a curl below. Solve the algebraic
displacement relation for E near zero; the electric
Hessian is positive there, so this is a regular local
inverse with E bounded by a constant times the gradient
and magnetic norms. In particular at fixed rates the
field Lagrangian is **minimized** at this E. For an
upper bound on `−L_wave(E)` one must include the cost
of that minimization. At zero electric field
`I=−|b|²/2, J=0`, and only the derivative of W in
`R/(1−W)` can contribute to D. It is bounded by
`C |b|⁵` since W is quadratic at fixed axis. Choosing
the ball so that `L_EE≥Id/2`, strong convexity gives

    −L_wave(E) ≤ |b|²/2 − |b|⁴/4 + C² |b|¹⁰.

Here C can be taken as the supremum of
`‖∂²_(E,b) W‖/[4(1−W)²]` in the ball. This accounts
for the actual moving first clock. With rates one and
D zero the tangent work is exactly minus the subtracted
metric Lagrangian. Each clock costs
`|∇φ_i|²/(1+√(1+2|∇φ_i|²))≤|∇φ_i|²/2`.
Consequently on a region with X constant, `f(X)=±a`
and `b=f(X)∇Y`, the improved work obeys

    H_rel ≤ (1/4−a²/2)|∇Y|² − |b|⁴/8

for sufficiently small fields. The strict quartic term
is essential at equality.

### 2. Realize the sign with closed compact fields

Use coordinates x,y,z. Fix a small positive ε. On a
unit circle choose a smooth function s equal to +1
and −1 on alternate half periods except on transition
intervals of total length τ, with half-period antisymmetry,
`|s|≤1`, `|s′|≤C/τ`. Put

    X=(π a/2κ) s(x/P),      Y=ε Z sin(z/Z),
    A_y=ε P H(x/P) cos(z/Z),    b=curl(A_y ŷ),
    H′(u)=a sin(π s(u)/2).

H exists periodically with zero mean and `|H|≤2a`.
Thus `b_z=f(X)Y_z` exactly and `|b_x|≤2a ε P/Z`.
Use the following explicit hierarchy as ε tends to zero:

    τ=ε⁴,     P=ε⁻⁸,     Z=ε⁻¹².

Then `|∇X|=O(ε⁴)` and `|b_x|=O(ε⁵)`. The extra
component costs at most `O(ε⁶)` in the work by the
bounded Hessian of tangent energy and the explicit
improvement (the constrained inverse is smooth).
On the transition fraction τ the entire density is
`O(ε²)`. Elsewhere §1 applies with b replaced first by
its z component. The mean of `cos⁴` is `3/8`. Hence
even at equality the mean density is at most

    −(1−τ) 3 a⁴ ε⁴/64 + O(ε⁶).

Constants here and below are independent of ε at fixed
a,κ and fixed cutoff shapes.

Choose a rectangular box with side lengths between
`B=ε⁻¹⁸` and `2B` containing whole periods in x,z.
Extend the periodic expressions outside and multiply
X,Y and the **potential** by a smooth cutoff equal to
one on the box and zero beyond a collar of width Z,
with first derivative `O(1/Z)`. Take the curl after
cutting off. All gradients and b remain `O(ε)` since
the original amplitudes are bounded by `O(1), ε Z`
and `2a ε P` respectively. The collar costs at most
`O(ε² Z/B)` per unit box volume. Neither Gauss equation
needs a projection. The total improved work is therefore
at most `−c ε⁴ B³` for some fixed positive c and all
sufficiently small ε at or above the threshold.

### 3. Restore the charges and momenta

Take four disjoint copies by the proper rotations
consisting of the identity and half turns around the
three coordinate axes, first translating the original
box center to `(10B,10B,10B)`. The sum of these rotation
matrices is zero. Total linear and angular momentum
about the origin vanish by covariance, including all
orbital terms from the displaced centers. The work and
both charge deviations add. Each charge deviation is
`O(ε² B³)`: the raw temporal currents have no linear
spatial or magnetic term at rest, and both improvements
are bounded coefficients times b dotted with a gradient.

In a disjoint radial annulus at scale `M=B/ε²` set
all gradients and field entries zero and vary only
the temporal momenta of φ and σ. For the common and
second shift the columns are `(1,0)` and `(1,1)`.
Multiply the solution of this two-by-two cancellation
system by a smooth radial bump of integral one scaled
to the annulus. The changes are `O(ε² B³/M³)` and
realized exactly by the rest clock inverse of slope
`1/3`. There is no momentum or torque cost. Tangent
work costs `O(ε⁴ B⁶/M³)=o(ε⁴ B³)`. With both charges
restored the actual energy difference thus tends to
minus infinity. All data are compact perturbations
strictly inside the regular causal domain for small ε.

This reverse test uses large clock excursions and a
prepared magnetic field. It does not show a transition
from exact rest or a loss of local hyperbolicity. The
comparison uses the same bath and slice carried under
joint boosts. Analytic deduction after `8381b9b`.
