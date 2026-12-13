# Does a weak uniform quartic rotation withstand transverse modulation?

## Freeze AT134

Linearize the [AT133](AMT-ROTATION-RESTORING.md) full-gradient
control about its exact small uniform orbit. Test transverse
spatial Fourier perturbations, accounting for the oscillating
clock and the difference between front speed and Floquet
growth. Seek an actual open instability interval at finite
amplitude, with a quantitative weak-amplitude wavelength
control and compatible compact probes. Analytic only.

## Result · an open transverse instability band on the exact orbit

For every sufficiently weak nonzero [quartic orbit](AMT-ROTATION-RESTORING.md)
there are exponentially growing linear perturbations at
arbitrarily small nonzero spatial wave number. In particular
the whole interval

    0 < |k|² < κ R_*²/4

is unstable under the explicit smallness condition below.
This is a parametric instability of a prepared uniform
solution, not superluminal propagation or proof of collapse.

### 1. Remove the oscillating clock exactly

Start the orbit at its positive turning point. For a spatial
mode with wave vector k take `δr=y f`, `δd=z f` times its
Fourier factor, where f is a fixed unit vector perpendicular
to the orbit axis e. It may also be taken perpendicular
to k. Since the background has zero spatial gradient and
`δZ=δm=0`, this is a closed linear subsystem:

    y_t=g z,      z_t=(a u²−κ R²−g|k|²)y.

Here R,u are the exact signed orbit coordinates. Change to
the increasing independent variable `dx/dt=√κ R_* g`,
`x=0` at the turn, and set `w=R/R_*`, `λ=|k|²/(κ R_*²)`.
Using primes for x derivatives gives

    y″+(λ+Q)y=0,       Q=(w²−η w′²)/g,     η=aR_*²,
    w″+Qw=0,           w′²=(1−w⁴)/(m+g).

Indeed `u=√κ R_*² w′`. Write L for the first zero of w,
one quarter period in x. Q is even about 0 and L and
periodic with period 2L by the symmetries of the orbit.
The change of clock is periodic in rate and bounded above
and below for each orbit. It is not a redefinition of
the physical time or of the front cone.

### 2. Separate the two mixed boundary eigenvalues

On `[0,L]` consider `−∂x²−Q`. Its lowest Neumann–Dirichlet
eigenvalue is zero, with eigenfunction w positive inside.
We need the opposite boundary order. Use [AT133's bounds](AMT-ROTATION-RESTORING.md#2-a-gapless-restoring-control-ours)
and additionally require

    g_min=√((1−η)²−ξ) ≥ 4/5,      ξ=4aE.

Compare with the fixed reference profile `W(θ)` decreasing
from one to zero with `W_θ²=(1−W⁴)/2`, `W_θθ=−W³`.
Change coordinates by `w(x)=W(θ)` on this quarter cycle.
The Jacobian `J=dx/dθ=√((m+g)/2)` extends continuously
to the turn and satisfies `0<J≤1`. For Dirichlet at zero
and natural Neumann at the other end the quadratic form
on a trial function h becomes

    ∫ (h_θ²/J−J Q h²) dθ
      ≥ ∫ (h_θ²−W² h²) dθ − (1/g_min−1) ∫ h² dθ.

The reference form has lowest eigenvalue `1/2`: the
positive interior eigenfunction `√(1−W²)` vanishes at
zero and has zero derivative at the far end, and satisfies
`−h_θθ−W²h=h/2` by differentiation. Thus the displayed
bound is at least `∫ h² dθ/4 ≥ ∫ h² dx/4`. The lowest
Dirichlet–Neumann eigenvalue is at least `1/4`. This
compares exact finite-amplitude operators, not merely
the spectrum after setting g equal to one.

### 3. From the mixed eigenvalues to growth

Let c,s be the solutions with initial columns `(1,0)`
and `(0,1)` in `(y,y′)`. For `0<λ<1/4`, `s′(L)>0`:
it starts positive at large negative spectral parameter
and has no zero below the first Dirichlet–Neumann value.
Also `c(L)<0`. Its first zero in λ is at zero and is
simple, by the separated Sturm problem. The next
Neumann–Dirichlet eigenvalue is at least the first
Dirichlet–Dirichlet value by the codimension-one
variational restriction, hence at least the first
Dirichlet–Neumann value. This fixes both signs throughout
the claimed interval.

If U is the transfer matrix to L, reflection about L
gives the next quarter transfer `D U⁻¹ D` with
`D=diag(1,−1)`. As `det U=1` the trace over 2L is

    tr(D U⁻¹ D U)=4 c(L)s′(L)−2 < −2.

The multipliers are reciprocal negative reals, one of
modulus larger than one. Over a full physical orbit they
are squared. The growth exponent in bath time is
`(2/T) arcosh(|trace|/2)` for the [exact period T](AMT-ROTATION-RESTORING.md).
The zero-wave-number endpoint retains the neutral rotation
of the orbit axis and is not included.

### 4. Observable and domain

Momentum perturbations change measured d and a transverse
coordinate perturbation changes `curl r` at nonzero k.
The accompanying gradient is exactly the derivative of
the Fourier mode. For a finite observation interval take
the real mode on a ball containing the backward unit-light
footprint and extend both vector variations by curls of
cut-off local potentials. This is possible since `f·k=0`.
Recompute derivative entries from the variations. Finite
propagation of the linearized symmetric system recovers
the same response there. For a fixed compact probe this
does not give infinitely many periods unaffected by the
cutoff, and the uniform background is not a finite-energy
particle. No nonlinear instability theorem or PP lift
for the perturbed fields is assumed. The loaded speed bound
holds along the orbit; the apparatus and rest bath transform
together under boosts. Analytic deduction after `bc6fbd3`.
