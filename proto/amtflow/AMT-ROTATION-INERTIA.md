# Can the free skew wave carry the inertia of its rotational velocity?

## Freeze AT49

Use dilations of [AT10's compact family](AMT-ORTHOGONAL-RADIATION.md)
from zero rotational velocity. Test a positive integrated energy
controlling the instantaneous PP rotation load and a bounded initial
cost for long waves. Allow arbitrary gradient lift rates and avoid
requiring the [AT48 mechanical identification](AMT-ENTROPY-VELOCITY.md).
Compare a reciprocal quadratic restoring term: derive dispersion,
energy, finite support and the source cost of a gap. Distinguish
bounded load per packet from a bound uniform over packets.

## Result · arbitrarily large rotational cost from unit initial slip

If the full rotation speed contributes positive energy at quadratic
order, the massless curl pair cannot propagate all these starts
with a uniformly bounded initial energy. This is independent of
which gradient is used to lift the wedge. Restoring the missing
reaction with a local rotational square gives a causal wave with
a frequency gap, rather than the printed free wave.

### 1. What is being tested

Use [the PP velocity normalization](AMT-CHANNELS.md#L49) in bath
coordinates `(ct,x)/ℓ`. At leading signed amplitude take `e=αV/c`,
`r=αR/c`, `b=curl r`. The [printed deviation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
assigns `P_c(|e|²+|r|²)/α³` from these velocities, before other
nonnegative loads. Test the weaker conditions on a quadratic packet
energy ℰ:

    ℰ(t) ≥ k ‖r(t)‖₂²,     ℰ(t) ≤ ℰ(0),     k>0,
    sup_{L≥1} ℰ_L(0) < ∞

for the unit-slip data below. These include the printed quadratic
velocity budget and positive regular finite-derivative additions
with bounded initial cost. They exclude cancellation by a negative
reservoir, separate initially loaded fields of diverging cost or
continued external work. No assumption about transverse stress or
the mechanical frame in AT48 is needed.

### 2. Dilation and the least possible lift

Take [AT10's smooth compact azimuthal datum](AMT-ORTHOGONAL-RADIATION.md#1-a-wave-with-no-imposed-rotational-velocity-at-release)
f normalized to unit L² norm, with no initial rotation or wedge.
Let R solve `R_tt=ΔR`, `R(0)=0`, `R_t(0)=f`, so `div R=0`.
Choose a fixed small positive time T with `‖R(T)‖₂>0` by the
nonzero initial rate. Set

    e_L(0,x)=L^(−3/2) f(x/L),     r_L(0,x)=b_L(0,x)=0,
    R_L(t,x)=L^(−1/2) R(t/L,x/L).

Then `e_L=∂t R_L`, `b_L=curl R_L` are the unique free evolution
in the matrix sign convention. For the other paired convention
negate R_L in the lift and b_L, keeping e_L unchanged. The
transverse rotation is not a freely chosen state: every finite
L² spatial lift of b_L on all space differs from the indicated
one by a field parallel to frequency in Fourier space. It is
orthogonal to the solenoidal lift. Consequently at `t=L T`,

    ‖r_L‖₂² ≥ ‖R_L‖₂²=L² ‖R(T)‖₂².

No choice of exact rate can reduce this lower bound. The
unmodified lift is available under AT10's azimuthal charts and
slip perpendicular to vorticity; maintained slip perpendicular
to rotation would already forbid these starts. The initial slip
norm is one, and each extra spatial derivative costs `1/L` in
norm. Free time derivatives of the wave entries obey the same
scaling. The contradiction follows as L grows.

There is no large local speed hidden in this test. On the indicated
interval the canonical lift has sup size `O(L^(−1/2))` and the
wave entries `O(L^(−3/2))`. Each individual support grows by at
most the baseline light travel. In a nonlinear-law application
take the amplitude derivative first for each **fixed** finite
L and time LT. The contradiction concerns necessary quadratic
identities of a smooth family around rest; it does not approximate
a single nonlinear evolution uniformly for arbitrarily long times.
The bath and its data transform together under joint boosts.

### 3. A local restoring comparison

On the solenoidal branch use a canonical vector potential r with
rate e and `b=curl r`. Consider the quadratic energy and equations

    H=N (|e|²+|b|²+λ²|r|²)/2,
    r_t=e,     e_t=−curl b−λ² r,      b_t=curl e.

Here N positive sets energy units. The divergence constraints
propagate from zero since `div r` solves a harmonic oscillator.
The term `−λ²r` is precisely minus the variation of its stored
square in these units. Directly

    ∂t H+div(−N e×b)=0,     |N e×b|≤H.

Integration on shrinking balls gives finite η support for this
local system. The equation `r_tt−Δr+λ²r=0` preserves the same
azimuthal family. For each Fourier mode the squared frequency
is `|k|²+λ²`, so `‖r(t)‖₂≤‖e(0)‖₂/λ` for zero initial r and
λ positive. The massless limit recovers the dilation obstruction.
This is a reversible store, not dissipation. The group speed is
below light for λ positive; the phase speed need not be.

Matching **both velocity squares** in the printed normalization
requires `N=2P_c/α³` and `λ²=1`. Thus the angular gap would be
`1/t_p` without a newly fitted scale. The price is substantial:
the added b square is missing from that velocity budget, the
[traction work normalization](AMT-OPTICAL-WORK.md) disagrees,
and the [weak wave equation](AMT-CHANNELS.md#L45) has no such
gap. For transverse b the prediction is `b_tt−Δb=−b`, a direct
signed disagreement. The potential itself can be recovered
from `r=−(e_t+curl b)/λ²` on this comparison; this neither
derives a PP potential rate nor proves generic Clebsch access.

More generally, for a diagonal transverse oscillator with
`r_t=e`, frequency ω(k) and arbitrary solenoidal initial slip,
uniform-in-time L² gain from zero r requires an essential lower
bound on `|ω|`. Indeed the multipliers are `sin(ωt)/ω` with
value t at zero. Taking the countable supremum over rational
positive t gives `1/|ω|` almost everywhere. This last necessity
does not cover extra mixing, a restricted spectrum or a
frequency-dependent slip-to-rate map. It explains why merely
changing the speed of a gapless free curl pair is insufficient.
Analytic deduction after `dba8249`.
