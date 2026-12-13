# Can a reciprocal scale track the load of a traveling wave?

## Freeze AT20

For [AT19's separated family](AMT-OPTICAL-WORK.md), allow arbitrary
smooth scale potential, inertia and impedance. Test the leading
forced scale equation on lightlike pulses under the instantaneous
velocity ledger. Require a signed countertest which does not rely
on a static slip branch, energy normalization, degenerate radius
or fitted wavelength. Test if pulses can come from zero initial
rotation at the level of the leading skew subsystem. No runs.

## Result · even a short affine segment fails

A traveling pulse with a nonzero constant-slope segment contradicts
the instantaneous pure shear ledger in the common-cone family.
Neither varying the impedance nor introducing a scale potential
can fix the coefficient balance. The contradiction is local to the
segment, works for both directions of travel, and does not need
the absolute energy normalization.

### 1. The reaction is fixed on a null wave

Use the bath convention and [Hamiltonian of AT19](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead).
Write `c_b(q)=q²/a(q)` for the magnetic coefficient, not a
velocity. Cold equilibrium has `V′(1)=0`, `a(1)=c_b(1)=1`,
`A₀=A(1)>0`. On a smooth fixed-scale amplitude family with
the instantaneous ledger let

    q=1−ε²D+o(ε²),    d=ε e₁+o(ε),    b=ε b₁+o(ε).

Here `H_d` and d have the same first variation. Rates and
spatial derivatives are assumed expandable on the fixed test
patch. From `q_t=Aπ`, `π_t=div[(q²/A)grad q]−H_q` where
the partial derivative holds the gradient fixed, one obtains

    (∂tt−Δ)D + A₀ V″(1)D
       = A₀ [a′(1)|e₁|²+c_b′(1)|b₁|²]/2.

On a leading traveling transverse wave with `|e₁|=|b₁|`,
the right side is exactly `A₀ |e₁|²`: the derivative of
`a c_b=q²` at rest fixes the sum to two. This is reciprocal
work implied by **the slope of the speed**, not the value of
the impedance at higher orders. Prescribing the index externally
and omitting its reaction would remove this term.

### 2. One pulse and two incompatible residuals

Use a smooth compact one-dimensional profile f. With `σ=±1`,
`z=x−σt`, choose

    r₁=f(z) ŷ,    e₁=−σ f′(z) ŷ,    b₁=f′(z) ẑ.

These obey the matched initial curl equations, `ṙ₁=e₁`,
`b₁=curl r₁`, both divergences zero, and `e₁·b₁=0`.
The spatial potentials `l=f(z), β=y` obey gradient
orthogonality. On a segment with `f′≠0` the radius conversion
is regular. Slip is **not** perpendicular to rotational velocity;
this is the [AT10 reading](AMT-ORTHOGONAL-RADIATION.md).
The pulse is planar per transverse area. The inertial bath,
wave normal and data transform together under a joint boost;
the coefficient phase is η-null, not a finite-load extrapolation.

With no longitudinal or background loads, the PP velocity ledger
requires `α³D=f′²+f²`. Its wave operator vanishes. Hence

    V″(1)(f′²+f²)=α³ f′².

Choose f equal to `1+z` on an interval containing 0 and 1,
tapered smoothly outside. The scale-equation residual, multiplied
by `α³/A₀`, must be both `2V″(1)−α³=0` at 0 and
`5V″(1)−α³=0` at 1. Tuning to the first leaves `3α³/2` at
the second. Reversing f or σ changes neither failure. With the
restoring potential of AT19, `V″(1)=α³/2`, the first passes
and the second fails with that same positive residual. Zero f
passes. A nonzero exponential segment could match a fixed ratio
of slopes to amplitudes; it does not repair these two probes.

The skew histories are available from zero r without a persistent
source: `r₁=[f(x−t)−f(x+t)] ŷ` has initial slip `−2f′ ŷ`
and zero initial rotation and wedge. Once separated it reproduces
the right segment and the reversed left one. The compatibility
test concerns those regular events. The initial zero wedge uses
the velocity form, not a singular radius. This is not proof of
reachability under a coupled law; indeed the contradiction rules
out such an extension for that family. A potential acting only
on scale is not claimed to launch this polarization.

### 3. Which additional local terms could change the test?

Keep the same quadratic scale block and skew normalization.
Even allowing smooth **cubic** energy corrections linear in π
or `grad q` and quadratic in skew does not help on this segment.
Write them `π L(d,b)+grad q·M(d,b)`. At order two the former
adds `∂t L` to `q_tt` and the latter `A₀ div M`; both vanish
where the leading skew entries are constant. Products with
additional scale perturbations cost higher orders, and a
parity-even `(q−1)` times a quadratic in skew merely changes
the two slopes already tested if the common skew speed product
is retained. This extension assumes no additional **linear**
mixing or change of canonical brackets. It does not establish
that arbitrary cubic terms preserve the finite-load cone.

Different mechanisms remain distinguishable. If the speed product
is instead `v(q)²`, `v(1)=1`, the same right side acquires
`v′(1)`. The two events then force **both** `v′(1)=0` and
`V″(1)=0`. An independent gradient part in ṙ, a different load
assignment to radiation, different scale characteristics, or
motion of the bath may change the test. This is a scoped rejection
of the reciprocal optical comparison, not a rejection of a tensor
description. Analytic deduction after `16c4bdc`.
