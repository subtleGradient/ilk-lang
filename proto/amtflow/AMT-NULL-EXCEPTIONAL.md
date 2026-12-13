# Is a nonsteepening clock possible without changing cold sound?

## Freeze AT179

After [AT178](AMT-NULL-BREAK.md) vary only the clock
function P(Y). Preserve its first two derivatives at
rest. Derive the entire linearly degenerate acoustic
class and test its coupled Hessian and cone, actual
overlap emission, spectrum and global outcome for the
same planar weak collision. Check both signs and the
cost of altering the pressure law. Analytic only.

## Result · a unique matched square-root pressure separates without breaking

Changing only the clock's nonlinear pressure gives the
same leading acoustic emission but a different long-time
prediction. After a sufficiently weak planar collision
of the [AT177 type](AMT-NULL-SOUND.md) the two light
and two acoustic profiles separate and translate forever
in the plane model. The scalar derivatives no longer
steepen. This is an **OURS** constitutive alternative,
not a continuation through the failure of the original law.

### 1. Derive the acoustic law from both characteristics

Keep the [AT175 action](AMT-NULL-CLOCK.md) except for
replacing `Y²/4` by P(Y). Write `s=√Y` and use the
rapidity θ and derivatives U,N of [AT178](AMT-NULL-BREAK.md#1-exact-propagation-once-the-light-strips-part).
Outside overlap the shift density is `n=2s P′(Y)`.
On a connected interval about `Y=1` require positive
`P′`, positive `P′+2Y P″`, and strictly sublight
positive sound speed

    c²=P′/(P′+2Y P″),         d log n/d log s=1/c².

Shift conservation and compatibility now read
`U log s+c² N θ=0`, `U θ+N log s=0`. Hence

    J_σ=θ+σ H(s),       H(s)=∫₁ˢ d log r/c(r),
    λ_σ=tanh(θ+σ atanh c).

Each J is transported at its corresponding speed. The
derivative of the characteristic rapidity with respect to
its own invariant at fixed opposite invariant is

    ½ [1+c (dc/d log s)/(1−c²)].

Linear degeneracy requires this to vanish, the same
condition for both signs. Integrating yields
`1−c²=k Y` with k constant. Substitution in the sound
law gives `P′=K/√(1−kY)`. The separate exactly luminal
case would give a linear pressure and cannot match the
chosen rest speed.

Match `P(1)=1/4`, `P′(1)=P″(1)=1/2` to the original
clock. This fixes

    k=2/3,     K=1/(2√3),
    P(Y)=1/4+(2K/k)[√(1−k)−√(1−kY)].

No adjustable nonlinear coefficient remains in this
class. The new law has `P‴(1)=3/2` instead of zero
and a singular boundary at `Y=3/2`. We do not extend
it there. In fact `atanh c=atanh c₀−H(s)`, so
`λ_σ=tanh(J_(−σ)+σ atanh c₀)`, `c₀=1/√3`.
Only the other invariant can change a simple wave's speed.

### 2. Verify the coupled law again

Restrict `9/10<Y<11/10`, `W<1/16`. The pure scalar
part of the [mixed Hessian](AMT-NULL-CLOCK.md#2-keep-the-moving-axis-hessian)
is now

    2P′ [ρ²/c²−|g|²].

Here `2P′=1/√(3−2Y)>0.9` and `c²≤2/5`. The negative
spatial and positive time block tests still pass: the
spatial coefficient is stronger than the lower bound
1/2 used in AT175, with unchanged estimates for all
moving-axis terms. On plane variations at `|v|>q`,
`q²=1−R≥255/256`, the scalar contribution is at least

    0.9 (5/2−256/255)ρ² > 1.34 ρ².

This exceeds the `0.99 ρ²` needed in the
[full ray test](AMT-NULL-CLOCK.md#3-the-surviving-speed-bound).
The tight frozen-axis cone still fails by the same
mixed probe at Y one, where the Hessian is unchanged.
The cold propagating speeds are ±1 for the transverse
polarizations and `±1/√3` for the scalar, with the
usual nonpropagating reduction constraints. The action
remains Lorentz scalar with a dynamical axis. In the
rest tetrad replace clock energy and pressure by
`2Y P′−P` and P; the mixed momentum cancellation in
AT175 is unchanged. No applied torque or damping enters.

### 3. Same emission, exact separation

The argument for the two one-sided support equations
of [AT177](AMT-NULL-SOUND.md#1-separation-in-the-nonlinear-system)
uses only the vanishing of the field correction and
clock forcing on null data. It still holds. The uniform
clock linearization and all leading forcing coefficients
are unchanged; the new nonlinear pure-clock terms are
quadratic or higher in the clock perturbation, hence
order twelve or higher in the fixed-window expansion.
The signed moments and `O_C¹(ε⁸)` clock-gradient error
of AT177 therefore persist, with constants for the
new smooth system. In particular this alteration does
not remove the acoustic emission.

For the exact planar history choose a finite common
interval long enough to separate the light supports
and then the compact scalar invariant supports. As in
[AT178](AMT-NULL-BREAK.md#2-first-breaking-time-from-the-fixed-time-detector),
the scalar speeds have opposite signs and magnitude
at least `c₀/2` for sufficiently small data. Existence
up to the fixed separation time follows by choosing
ε sufficiently small. Once separated, the opposite
invariant vanishes on each acoustic profile. The exact
speed formula in §1 then makes the two translations
rigid at `±c₀`, regardless of the detailed smooth shapes.
The light packets are separately null and travel at
`±1`. The reconstruction from the two invariants stays
smooth with s near one. The fields thus continue globally
forward with no encounter after separation. An additive
clock offset between packets need not vanish; only its
gradient is used.

In particular the late isolated pulses leave every
bounded stationary detector, and q is one throughout
the separated history despite nonzero clock compression.
This is not a compact three-dimensional particle or a
proof of global three-dimensional regularity. The compact
detector construction transfers any fixed finite window,
not infinite planar translation, to finite total data.
All speed comparisons use the same jointly transformed
apparatus. Analytic deduction after `4b5f3e2`.
