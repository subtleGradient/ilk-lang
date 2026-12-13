# Does the three-gradient pump send light outside the sound cone?

## Freeze AT182

Use compact rate data from [AT181](AMT-NULL-PUMP.md)
with no continuing force. Seek a nonzero transverse
radiation coefficient by a null-plane transform of the
two acoustic gradients. Require finite detector isolation,
control of retarded source tails, Gauss, signed amplitude,
energy order and nonlinear remainder. Distinguish a
detector result from global nonlinear scattering or
exact absence of all secondary compression. Analytic only.

## Result · a detached outgoing signal from compact rate data alone

For a specific pair of [AT181 mechanical starts](AMT-NULL-PUMP.md#4-exact-release-from-coincident-clock-slices)
the full nonlinear law gives nonzero transverse signal
and outward flux at a fixed detector strictly beyond the
linear acoustic support. The field amplitude is second
order in the disturbance and the outgoing energy flux
fourth order. There is no gauge forcing after or at launch.

### 1. The freely emitted coefficient

In bath coordinates take `c=1/√3`, nonzero κ, and a
smooth compact real f supported in a ball of radius L
with `∂x f` not identically zero. Set `h=∂x f` in
the initial clock rates, using dimensionless x. The
first perturbations of χ and σ are `u` and `u_x`,
where

    u_tt=c² Δu,        u(0)=0,      u_t(0)=f.

The φ perturbation and all skew entries vanish to first
order. The coefficient of δ² in `J_sp` is `−K`,
`K=∇u×∇u_x`. There is no order-two charge: the spatial
gradient of φ has zero first variation. Also `div K=0`.
The gauge efforts at this order are exactly linear, and
the second-order coefficient solves

    (E₂)_t=−curl b₂+κ K,       (b₂)_t=curl E₂

from zero data, with homogeneous Gauss. Equivalently
`E₂=κ V_t`, `b₂=κ curl V`, where
`V_tt−ΔV=K` with zero data. The representation uses
`div V=0`, not a physical instantaneous projection.

### 2. A null-plane integral with a fixed sign before differentiation

Extend K by zero to negative source time. It and its
first time derivative vanish at release. For direction
n and retarded time τ define

    A(n,τ)=∫ K(τ+n·y,y) d³y.

This is finite on every bounded τ interval. Indeed
source events obey `|y|≤L+c t`, `t≥0`. At the finite
detector `(r+τ,r n)` the retarded time at y is
`t=r+τ−|r n−y|≤τ+|y|`, so both the finite and limiting
integrals use only `|y|≤(L+c|τ|)/(1−c)`. No large-time
source tail is discarded. The retarded wave formula
then gives uniformly on compact τ intervals

    r E₂(r+τ,r n)=κ ∂τ A(n,τ)/(4π)+O(1/r),
    r b₂(r+τ,r n)=−κ n×∂τ A(n,τ)/(4π)+O(1/r).

Indeed the spatial gradient of the retarded argument
approaches −n, the denominator ratio approaches one,
and the extended first time derivative is locally
Lipschitz. The radial component of `∂τ A` vanishes by
integrating the divergence of `K(τ+n·y,y)` in y and
using the fixed-time solenoidal identity.

Take `n=ẑ`. At fixed time and z the y component of
the source has transverse integral

    ∫ (u_z u_xx−u_x u_xz) dx dy = −∂z ∫ u_x² dx dy.

Thus with source time t,

    A_y(ẑ,τ)=B′(τ),
    B(τ)=∫₀^∞ ∫ u_x(t,x,y,t−τ)² dx dy dt.

The integral and derivatives are smooth locally in τ
by the same support bound. B is nonnegative, zero for
`τ<−L`, and positive somewhere since `u_x=t f_x+O(t³)`
near launch. Therefore `B″` is not identically zero;
indeed it is positive somewhere, since otherwise a
concave B zero on that half-line could not become positive.
Choose such a τ. The signed leading electric y signal
there has the sign of κ. Interchanging the two extra
clock profiles reverses it. Equal profiles give no
signal even nonlinearly, as in AT181.

### 3. Return to one finite nonlinear detector

First fix r sufficiently large that `r>L+c(r+τ)` with
strict margin and the far-field errors preserve both
the electric sign and positive radial flux
`−n·(E₂×b₂)`. This is possible by transversality and
the nonzero coefficient in §2. Keep this detector and
time fixed. The entire argument to this point used
only linear acoustic coefficients and a forced linear
wave, not an infinite-time nonlinear limit.

The exact first-order system has smooth algebraic
sources and the positive symmetrizer of AT181 near
rest. Standard local energy estimates on this fixed
interval give a common small-data interval in δ;
differentiate the equations as in [AT177](AMT-NULL-SOUND.md#2-first-nonzero-clock-rate)
through third order with smooth compact data, allowing
one Sobolev derivative per differentiation and enough
remaining for pointwise estimates in three dimensions.
Thus on a fixed small detector patch

    |E−δ² E₂|+|b−δ² b₂| ≤ C_detector |δ|³.

In fact the first and second acoustic coefficients both
vanish there. The first is supported within the sound
cone. The second solves a linear acoustic equation
with quadratic self-sources in that same cone: a
clock source `F∧dφ_j∧dφ_k` needs an extra perturbation
because the two background gradients are parallel.
The metric-dependent clock forcing starts at higher
order as well. Thus all clock gradient perturbations
on the patch are `O_detector(|δ|³)`.

Use the positive relative energy with the uniform clock
tangents removed as in [AT176](AMT-NULL-RESIDENCE.md#1-subtract-the-clock-at-the-action-level).
Here the individual shift currents have sources, so
check the subtraction: the sum of the three raw clock
sources is proportional to
`F∧d(χ−φ)∧d(σ−φ)`, not generally zero. The corresponding
improved common shift current includes a topological
term. For the local measurement one can instead use
the gauge contribution alone:

    U_wave=δ⁴ (|E₂|²+|b₂|²)/2+O_detector(|δ|⁵),
    −n·(E×H)=−δ⁴ n·(E₂×b₂)+O_detector(|δ|⁵).

These are the field Legendre energy and flux with the
actual local clock held fixed in the field derivative.
The omitted mixed constitutive terms are higher order.
Both signs persist for sufficiently small nonzero δ,
including over an open detector patch. These quantities
are not separately conserved across the source. No
global relative-energy conservation is inferred by
subtracting three nonconserved charges.

This shows propagation beyond the primary mechanical
waves, not an exact vacuum of higher-order clock
perturbations. In particular the leading far signal
is null; its energy does not establish a static load
or a bound state. The source profiles, clock bath and
finite detector transform together under joint boosts.
Analytic deduction after `cc4377d`.
