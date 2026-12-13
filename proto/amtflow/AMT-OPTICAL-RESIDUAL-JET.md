# Can derivative sources cancel propagation to a symmetry-fixed node?

## Freeze AT131

Drop the canonical bracket of [AT130](AMT-OPTICAL-RESIDUAL-FIXED.md).
Test any closed quadratic scalar response with nonzero cold
wave speed, optional damping and mass, smooth constant-coefficient
finite-jet forcing from the leading free curl pair. Use large
circles for zero-frequency calibration and compact affine data
for the node. Require a controlled response limit, state the
necessary storage and identify an explicit escape. Analytic only.

## Result · instantaneous skew derivatives cannot replace the missing history

A closed scalar wave driven at quadratic order by any finite
jet of the free skew pair fails the two [AT130](AMT-OPTICAL-RESIDUAL-FIXED.md)
probes. The result includes signed derivative corrections,
both paired curl conventions, and scalar speeds strictly
below light. A time integral of the velocity effort changes
the conclusion in a specific, checkable way.

### 1. Response class

Use the inertial bath and [velocity ledger](AMT-CHANNELS.md#L77).
Start with `d=ε d₀`, other velocities and b zero, smooth
compact solenoidal d₀. Define the measured residual
`φ=1−q−a|d|²`, `a=α⁻³`. Exact equality for smooth velocities
requires `φ=φ_t=0` at release. Assume a regular response
on a fixed positive interval for each fixed profile:

    d=ε E+O(ε²),    b=ε B+O(ε²),    φ=ε² Φ+O(ε³),
    E_t=−σ curl B,    B_t=σ curl E,    σ=±1,
    Φ_tt+γ Φ_t+μ Φ−v² ΔΦ = Q(j^N E,j^N B).

Here `0<v≤1`, γ and μ are finite constants of either sign,
and Q is a translation-invariant, rotation-invariant real
quadratic form in all spacetime derivatives up to any fixed
finite N, including values. No sign, parity or variational
assumption on Q is used. Require smooth leading solutions
and remainders bounded in sup norm on each compact probe
domain by `C(profile,T)|ε|²` for the fields and
`C(profile,T)|ε|³` for φ, also through one time derivative
for b and two for φ. For instance these bounds follow by
Taylor's theorem given uniformly bounded corresponding
parameter derivatives of orders two and three. They are
hypotheses on candidate laws, not estimates for an unspecified
physical medium. The argument takes no simultaneous large
length and small amplitude limit.

As before require smooth rotation with the measured curl,
all extra velocity costs nonnegative, a cold exterior or
zero uniform background, and unique equivariant prediction
from these data with no hidden orientation. These are
necessary tests of such a prediction, not assumptions of
a particular algorithm for choosing a lift.

### 2. Calibrate the derivative-free term

For a locally constant static electric field and zero B
write Q as `k|E|²` by isotropy. On a circle of radius R
use `d₀=e_θ` on a toroidal collar with a smooth axisymmetric
cutoff away from the axis. Stokes on the fixed spanning disk
gives the mean tangential rotation rate at release as
`σ ε+O_R(ε²)` from the flux of `b_t`. Thus by the velocity
inequality and Cauchy–Schwarz,

    mean_circle Φ_tt(0) ≥ 2a

after passing to zero amplitude at fixed R. At release the
leading scalar and its rate are identically zero, so this
mean is the mean of Q. All positive-order spacetime jets
of the leading fields on the circle are `O(1/R)` or smaller
as R increases: each time derivative is a spatial curl,
and the angular unit vector is homogeneous of degree zero.
Therefore `k≥2a`. The argument does not assume that a curl
determines the constant part of a velocity on a local patch.

### 3. A stationary affine probe

Use the [compact affine extension](AMT-OPTICAL-RESIDUAL-FIXED.md#2-a-node-that-annihilates-every-vector)
with nonzero symmetric trace-free diagonal S. In a smaller
ball for a positive time the leading solution is exactly
`E=Sx,B=0` by unit-speed uniqueness: the affine pair has
zero curls and divergences. Thus the forcing is stationary
there and has the form

    Q(x)=k|Sx|²+linear(x)+constant.

Only the zeroth jet varies with x. No higher derivative
correction can change the quadratic coefficient. The
half-turn symmetries actually remove the linear term,
but only its zero Laplacian is needed.

At the origin all physical vector velocities vanish for
the entire symmetric history, so `φ(t,0)=0` and the
controlled limit requires `Φ(t,0)=0`. With zero scalar
initial data the equation first requires `Q(0)=0`.
Differentiating twice more at release then gives

    0=Φ_tttt(0,0)=v² ΔQ(0)=2v² k tr(SᵀS)>0.

The damping and mass terms vanish because the center
history is zero. Only the leading solution was differentiated
four times. In particular no fourth time derivative of a
small uncontrolled error was taken. If the constant term
is zero, the predicted leading center value is
`v² k tr(SᵀS)t⁴/12+o(t⁴)`; fixing a sufficiently small
positive time before shrinking ε makes the discrepancy
larger than the stipulated cubic remainder.

### 4. A precise escape and its cost

For a kinematic control integrate `R_t=σ E`, `R(0)=0`.
Then `curl R=B`, `div R=0`, `R_tt=ΔR`. The exact leading
choice `Φ=a|R|²` satisfies

    Φ_tt−ΔΦ=2a(|E|²−|∇R|²).

On the affine patch `R=σ t Sx`. The last source term
is `−2a t² tr(SᵀS)` and cancels the center Laplacian
exactly. It cannot be a constant-coefficient instantaneous
jet of the local E,B there: those jets are stationary.
Nor can `|∇R|²` be replaced pointwise by `|curl R|²`.
For these data R is replayable from the electric history;
one should not archive a duplicate gradient field. Online
Markov evolution needs a reconstruction or enough state
to supply the missing information. This example alone does
not prove that a new fundamental vector is necessary.

The control is not a reciprocal nonlinear law: the load
does not slow the free fields or react on the supplied
axis, and an arbitrary R need not be a PP single pair.
The conclusion also leaves open other scalar principal
systems, nonlocal or history-dependent sources, and
restricted preparations. The comparison is of proper rest
measurements, with the background, axes, profiles and
time slice boosted jointly. Analytic deduction after
`fe93670`.
