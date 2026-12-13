# Can the leading torsion recoil carry a packet for even one short slab?

## Freeze AT147

Keep the [AT4](AMT-RECOIL-PULSE.md) quadratic coefficient
equations including free first skew and signed magnetic time
term. Add a conserved Maxwell stress as a test identity, not
a change of source energy. Seek a compact-slab exclusion
using directional spatial exponentials and a temporal bump.
Check mixed signs, both endpoint layers, pure magnetic
degeneracy and the need for the slip load. No physical runs.

## Result · no positive-duration compact coefficient packet

The uncorrected [AT4](AMT-RECOIL-PULSE.md) leading balances
already contradict a nonzero compact pulse on **any** open
time interval. The seven-radius argument is unnecessary
for these coefficients. One need not assume spherical
equipartition, any particular support speed, or a bound
on the magnetic entry by the rotational speed.

### 1. An auxiliary tensor with the same double divergence

Keep AT4's fixed-scale expansion from the cold inertial
bath, its four specified torsion and connection choices,
the raised stress deviation with no hyperelastic correction,
and its free leading skew. In dimensionless units write
`D` for the quadratic deficit, `e,b` for first skew entries,
`Z=(|b|²−|e|²)/2`, `W=(|b|²+|e|²)/2`. The necessary
coefficient equations are

    ∂tt(D−Z)+Δ(D+Z)=0,       D≥0,     |e|²≤α³ D,
    e_t=−σ curl b,    b_t=σ curl e,    div e=div b=0,

with `σ=1` for the matched matrix convention. The proof
also works if both curl signs are reversed. The argument
uses these equations exactly, not a lifetime extrapolation
of a truncated evolution at finite amplitude.

The free Maxwell stress has density W, mixed entries
`−σ e×b`, spatial block `W I−e⊗e−b⊗b`. Its divergence
vanishes by the curl equations and the two constraints.
Add this **zero double divergence** to the scalar balance.
The resulting symmetric test tensor has

    H=D+|e|²,    m=−σ e×b,    P=(D+|b|²)I−e⊗e−b⊗b.

This does not add Maxwell energy to the source ledger.
For each spatial unit n put `P_n=nᵀP n`, `m_n=m·n`,
`a=α³`, and let `b_⊥` denote the part perpendicular to n.
Then

    P_n ≥ (1−a)D+|b_⊥|² ≥ [(1−a)/(1+a)] H,
    m_n² ≤ |e|² |b_⊥|² ≤ a H P_n.

The mixed bound is essential near the temporal endpoints.
There is no uniform positive lower eigenvalue relative
to the full trace when b dominates the load.

### 2. An arbitrarily short test

Choose a closed subinterval `[t₀,t₁]` in the open slab and
assume the coefficients have a common spatial support ball
there. Let `ω=π/(t₁−t₀)`, `θ=ω(t−t₀)` and use

    ψ=exp(k n·x) f(t),     f=sin⁴ θ

on the subinterval, zero at other times. A spatial cutoff
is placed outside the support. The test is C² across the
two ends and allowed by approximation. Its Hessian
contraction, divided by the positive exponential, is

    H f″+2 k m_n f′+k² P_n f
      ≥ H [f″−2a f′²/f]+(k²/2) P_n f.

The inequality follows by completing a square in the
open interval; at a zero of H or P_n the mixed term is
zero as well. In the interior

    f″−2a f′²/f = ω² f [(12−32a)cot² θ−4].

Thus for `a=137⁻³`, choosing
`k²>16ω²(1+a)/(1−a)` leaves a nonnegative contraction
at least `(k²/4) P_n f`. There is no division at the
endpoints: `f′²/f` tends to zero on approach. This works
for every positive interval length; k is a test frequency,
not a physical wave number or an imposed length scale.

The integral must vanish by the double divergence. Thus
`P_n=0` almost everywhere in the interior wherever the
fields could be supported. It follows that D and e vanish
and b is parallel to n. Repeating with a second nonparallel
normal gives b zero. In particular the null direction of
the pure magnetic spatial stress was not silently discarded.
No use of the second-order skew correction was needed.

### 3. Decision

This rules out a **regular family** with the indicated
nonzero leading coefficients, not all finite-amplitude
torsion dynamics. Enough control to extract the AT4
coefficient equations is required. Without the slip bound
the directional pressure need not be positive, and without
free skew propagation the auxiliary stress need not be
conserved. The [AT5 hyperelastic coefficient](AMT-HYPER-PULSE.md)
changes the relative weights of D in the time and space
slots and needs its own endpoint test. A solution with
vanishing first skew and vanishing quadratic load is not
excluded at higher orders by this calculation. The test
uses proper rest coordinates with the slice, axes and
background carried jointly under boosts. Analytic deduction
after `df8b39e`.
