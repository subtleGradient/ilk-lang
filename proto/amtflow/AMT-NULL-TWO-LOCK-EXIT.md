# Can vanishing flat modulations reach fixed nonzero optical load?

## Freeze AT253

At fixed weak oscillation amplitude in [AT251](AMT-NULL-TWO-SIDEBAND.md)
test nonlinear longitudinal departure on a spatial
period containing a growing harmonic. Control all
higher harmonics, time reversal, the largest growth
rate and visibility in the original field. Require a
uniform nonlinear error to logarithmic times, compatible
flat initial data and a fixed nonzero load threshold.
Distinguish the periodic result from the [AT252 compact
taper](AMT-NULL-TWO-LOCK-RELEASE.md) whose global
smooth window must not be assumed uniform. Analytic only.

## Result · a seed-independent field threshold at fixed pump amplitude

For each sufficiently small fixed positive A there
is a flat periodic rate modulation of arbitrarily
small amplitude ε reaching `|E_F|≥e_*(A,h)>0`
within `O_A(log(1/ε))` bath time in mass units.
The full nonlinear solution stays in the regular
chart up to the measurement. The maximizing harmonic
need not be the particular one used in [AT252](AMT-NULL-TWO-LOCK-RELEASE.md).
This is a departure theorem, not saturation or binding.

### 1. A fastest longitudinal exponent exists

Use the dimensionless units of [AT251](AMT-NULL-TWO-SIDEBAND.md)
and a spatial period `2π/(A√(5/4))`. Work in the
exact zero-displacement longitudinal action with
the [stationary wedge correction](AMT-NULL-TWO-STEEP.md)
and the lock. Use both gradients, both absolute
momenta and z, with `z_x=g_χ−g_φ`, `z_t=a_χ−a_φ`
(here a denotes absolute rate). This is a smooth
symmetric hyperbolic balance law on the weak chart
by restriction of the canonical system; potential
energy supplies the positive z block. No separate
gauge wave is dropped from this invariant sector.

At the uniform orbit the wedge correction starts at
fourth order in spatial gradients. For a nonzero
harmonic of wave number k write potential variations
as `f_i(t) cos(kx)` and define

    C_i=1/H″(π_i),     M_i=π_i/a_i.

The linear equations are exactly

    (C_i f_i′)′ + k² M_i f_i + (3/2)(f_i−f_other)=0.

The positive smooth coefficients have pump period P.
The monodromy spectral radii tend to one as `|k|→∞`.
Indeed put `x_i=|k| f_i`, `y_i=C_i f_i′` and
`b_i=(C_i M_i)^(1/4)`. In `(b_i x_i,y_i/b_i)`
the principal matrix is a skew rotation of angular
rate `|k|√(M_i/C_i)`. The remaining matrix is
`diag(b_i′/b_i,−b_i′/b_i)` in each block plus a
uniform `O(1/|k|)` coupling. In the rotating frame
each displayed diagonal term becomes a combination
of sine and cosine at twice the integrated phase.
Its primitive from zero is uniformly `O(1/|k|)`
over one period by integration by parts since the
phase derivative divided by |k| is bounded below.
The rotating fundamental matrix and derivative
are bounded there by Gronwall, so a second integration
by parts in the integral equation gives identity
plus `O(1/|k|)` at P. Undoing rotations and using
periodicity of b_i proves the claim in a uniformly
equivalent norm. No gap between clock speeds enters.

At zero frequency on the potential-compatible
subspace, varying the conserved diagonal momentum,
oscillator amplitude and phase gives at most linear
growth by the smooth family of homogeneous orbits.
Even if the first-order system allows constant
gradient perturbations, they are constant and do
not enter the linear temporal rows. At nonzero
frequency a compatibility defect is constant, so
can only add unit multipliers. Thus by AT251 a
largest **positive** exponent γ is attained at
some finite nonzero harmonic. Here exponent means
`log|multiplier|/P`. For each individual finite
collection of modes their linear propagators from
time s to t are bounded by `C exp(3γ(t−s)/2)`
for `t≥s`, by finite-dimensional Jordan form and
the bounded within-period maps. The constant can
depend on the collection. No claim of a uniform
spectral gap as A tends to zero is needed.

### 2. An expanding eigenmode cannot be optically dark

Choose a possibly complex eigenvector, not a
generalized eigenvector, at the maximal modulus ρ.
Write its multiplier as `ρ exp(iβ)`, `ρ=exp(γP)`.
The electric variation is

    −h k sin(kx) (a_φ f_χ−a_χ f_φ).

If it vanished throughout a period then `f_i=a_i u`
for one common u. The pair a_i itself solves the
zero-spatial-frequency variational equation by time
translation. Substitution therefore gives

    u″+(C_i′/C_i+2a_i′/a_i)u′+k²(M_i/C_i)u=0

for each i. At the turning point t zero the first
derivative coefficients vanish. The ratios
`M_i/C_i=1−2a_i²/3` are distinct at `π_i=1±A`.
Hence `u(0)=0`. Since the coefficients C_i,M_i
are even, a solution with zero initial potentials
is odd in time. Such a solution cannot grow by
modulus ρ every period forward while decaying by
that factor backward: compare its derivatives at
`±P`. This contradiction proves visibility. Fix
`t₀∈[0,P)` and a position where the complex
electric variation has magnitude `b>0`.

As in AT252 average the eigenmode and its reversed
solution with potentials negated. This sets both
initial potential variations to zero and retains
their momenta. Take the real part after a phase
rotation chosen for the detector time `T=N P+t₀`
so the growing contribution is positive. Then the
linear electric variation there is at least

    b ρ^N/2 − C ρ^(−N).

All initial amplitudes are bounded uniformly in
this phase. A fixed phase also works on a subsequence
by compactness of the multiplier phases. The linear
state and all fixed spatial derivatives are bounded
by constants times `exp(γt)` at positive time.

### 3. A nonlinear approximation with a controlled exit window

Prepare absolute momenta equal to the uniform data
plus ε times these real momentum entries. Set both
gradients and z zero and use exact inverse rates;
then F and G are zero. No higher initial corrections
are needed in the first-order variables. Write
the approximation in those variables as

    U_app=U₀+Σ_{j=1}^J ε^j U_j.

U₁ is the preceding symmetrized solution. For j
above one solve the linearized system with zero
initial data and the order-j Taylor forcing from
the earlier terms. Each such forcing is supported
in finitely many harmonics, at most j times the
selected spatial frequency. Products and spatial
derivatives have the bound `C_j exp(jγt)` in every
fixed Sobolev order by induction, with order-dependent
constants. The finite-mode propagator estimate of
§1 and `jγ>3γ/2` give the same bound on U_j.
The constraint equations are linear identities
in these variables and are preserved order by order.

For clarity fix integer `s≥4`, write `b_t=ε exp(γt)`
here just for the size parameter, and choose a fixed
small Hˢ neighborhood of the smooth orbit. The
symmetric difference estimate for an exact solution
and a smooth comparison in that neighborhood is

    d‖U−U_app‖_sym/dt ≤ C₀ ‖U−U_app‖_sym+C₀ ‖residual‖_Hˢ.

The norm is the sum in quadrature of spatial
derivative energies through s with the exact state
symmetrizer. Integration by parts of the principal
terms, the smooth source and the product estimate
in Hˢ give C₀ depending only on that neighborhood
and a fixed H^(s+1) bound for the comparison.
Time derivatives of the symmetrizer are controlled
by the first-order law. Fix these bounds **before**
choosing J, for example a unit extra comparison
bound above the orbit. Choose `(J+1)γ>C₀`. For
this finite J, shrink the allowed upper value η of
b_t to meet those fixed bounds by the coefficient
estimates. Taylor with integral remainder on the
regular chart yields residual at most `C_J b_t^(J+1)`
in Hˢ: each nonlinear term uses at most one spatial
derivative, controlled above. Starting at zero error,
integration gives a bound

    C₀ C_J b_t^(J+1)/[(J+1)γ−C₀]

in the energy norm. Shrinking η again closes the
neighborhood bootstrap by continuation. In particular
the true field differs from ε times its linear
variation by at most `C_* b_t²` pointwise, by smooth
electric inversion and Sobolev embedding. The constants
may be very large but are independent of N and ε.

### 4. Fixed threshold

Take `ε_N=η exp(−γ T)`. For N sufficiently large,
the linear contribution at the chosen detector
exceeds `η b exp(−γt₀)/3`. Choose η also satisfying
`C_* η≤b exp(−γt₀)/12`. Then

    E_F(T) ≥ η b exp(−γt₀)/4 = e_*,
    R(T) ≥ e_*⁴/4.

The same proof for any small positive ε takes
the largest integer N with `ε exp(γ T)≤η`, giving
the lower bound with one additional factor `1/ρ`
in E. These are actual nonlinear values on a smooth
window, not extrapolations of the linear mode to
order-one fields. Restoring units multiplies times
by `1/m`. All measurements use the jointly specified
bath, orbit and detector. The periodic preparation
has infinite total work in space. No assertion is
made here about a uniformly smooth compact taper
on these growing time intervals, trapping, subsequent
breakdown or PP admission. Analytic deduction after
`8df9278`.
