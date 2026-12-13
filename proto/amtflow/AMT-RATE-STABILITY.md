# Does exact planar agreement give stable local prediction?

## Freeze AT16

Test [AT15](AMT-PLANAR-RATES.md) for a locally uniform Lipschitz
estimate from finitely many derivatives of the reduced tensor
on a fixed disk to a later scale value strictly inside its cone.
Try an exponentially varying harmonic difference and a transported
probe. Require actual smooth local Clebsch lifts throughout the
cone, bounded derivatives of physical coefficients, a fixed time,
and controlled separation from the domain edge. Distinguish failure
of uniform estimates from nonuniqueness or discontinuity.

## Result · no uniform Lipschitz estimate near rest at any finite jet order

Within the free planar velocity-ledger class, for any fixed number
of spatial and temporal derivatives of `(e,b,D)` at the initial
time, there are pairs approaching rest in every fixed smooth norm
for which a later load contrast divided by the initial jet contrast
grows without bound. The later contrast itself tends to zero.
This tests stability on compatible data, not arbitrary violations
of the constraints.

### 1. An exact traveling probe

Use the bath units, plane and gauges of [AT15](AMT-PLANAR-RATES.md).
Let the initial disk be `x²+y²<1`, compare at `(t,x,y)=(1/2,0,0)`.
Take a fixed real smooth bump f supported in `|s|<1/16` with
`f(0)=1`, and F any smooth primitive. For integers n tending to
infinity set

    u_n=exp(n(x−2)) cos(ny)/n,        δ_n=exp(−5n),
    ψ±=±u_n+δ_n F(x+1/2−t),           r±=J grad ψ±.

The first term is harmonic and static, the second travels at the
light speed. These exact stream waves give identical e and b,
`e=−δ_n f′ ŷ`, `b=δ_n f′ ẑ`, throughout; the argument of f
is the displayed traveling coordinate. Thus `e·b=0`, `ṙ=e`,
`div r=0` and the matched curl pair holds. The physical domain
of dependence is the η cone at this order; the target's backward
disk has radius 1/2 and lies well inside the data. Transform the
whole bath, initial surface and waves together under a boost.

On the unit disk `|grad u_n|≥exp(−3n)`, so for sufficiently
large n the perturbation never cancels it. The local stream
construction of [the planar counterexample](AMT-NONAXIAL-RATE.md)
therefore supplies smooth Clebsch charts throughout. In fact a
single chart on the disk can be obtained as follows. On a slightly
larger disk of radius `5/4`, at fixed physical time, solve

    V·grad L = Δψ / |grad ψ|²,     V=grad ψ / |grad ψ|².

Here ψ denotes either stream. Since `V·grad ψ=1`, add an
auxiliary coordinate a and solve `∂a L+V·grad L=Δψ/|grad ψ|²`
with zero data at a fixed a below the minimum of ψ. Extend the
coefficients smoothly with compact support outside the unit disk,
using the larger disk where the gradients still do not vanish.
The characteristic flow exists for the finite a interval for
each n and depends smoothly on physical time. Restrict the result
to `a=ψ(x,y)` to obtain the required spatial equation. Then
`div(exp(−L) grad ψ)=0`, so `exp(−L)J grad ψ=grad β` on the
disk and `l=exp L` is the multiplier. No uniform estimate on
these auxiliary charts is needed or claimed. Orthogonality of
their gradients is not imposed.

### 2. No finite derivative loss repairs the estimate

All physical velocity coefficients and their derivatives of any
fixed order tend uniformly to zero on this cylinder, since the
largest exponential in their bounds is `exp(−n)` times a polynomial
in n. In particular the instantaneous load is admissibly small.
The entire tensor contrast at leading orders reduces to

    α³ [D] = 4 δ_n exp(n(x−2)) cos(ny) f(x+1/2−t).

At zero time every mixed derivative is supported in `x≤−7/16`.
The supremum of all differences through any fixed total order m
is at most `C_m (1+n)^m δ_n exp(−(2+7/16)n)`. At the target the
absolute load difference is exactly `4 δ_n exp(−2n)/α³`. Hence
the amplification is at least a fixed positive multiple of
`exp(7n/16)/(1+n)^m`. The same obstruction holds with any fixed
finite collection of initial Sobolev norms on the disk. It also
survives measuring the final contrast in spatial L²: a square
of side `1/n` centered on the target retains a fixed fraction
of the pointwise size and costs only one power of n in norm.

This is **not** growth of the underlying free wave. The hidden
harmonic difference is already present. Initially the probe
overlaps only its exponentially weak part; later it overlaps a
stronger part. Spatial inversion from the whole decaying slice,
evolution with signed velocity, or bounds away from degenerate
states change the test. The example does not exclude weaker
moduli of continuity, nor show nonlinear shock formation or
particle creation. The sequence is taken in the exact leading
coefficient system, not in a finite-amplitude approximation
uniform in n. Analytic deduction after `0814236`.
