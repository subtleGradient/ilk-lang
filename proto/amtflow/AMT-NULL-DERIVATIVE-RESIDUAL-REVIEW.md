# Independent review of AT216: what does Gauss leave behind?

## Freeze

Reviewed target: [AT216](AMT-NULL-DERIVATIVE-RESIDUAL.md), working
blob `433da493ade0bfff9cbeb8747042e09b2af75c69`, read before freeze.
Exact analytic falsifier of an OURS action under [relativistic
admission](../../.tasks/task-shatter-relativity.md). No physical run.

Count contractions including the volume form. Vary the original
potential and clock independently before imposing Gauss. Check the
energy and compact initial data. For either residual sign require
regular evolution and finite support in the rest light cone. Test an
exterior scalar readout with a controlled remainder and test shell
instability with real finite-norm data. Reject any step needing an
extra invariant, an omitted constraint, noncompact input, a gauge-only
signal or an isolated Fourier mode. Controls: zero mixing and exact
completion. Distinguish cold necessity from nonlinear sufficiency.

## Verdict · passes for the specified quadratic sector

The coefficient is forced pointwise on the tested timelike interval.
Positive residual violates the signal test even for zero initial
clock momentum perturbation. Negative residual fails regular evolution
already at a finite spatial frequency.

### Which contractions survive?

Write `S=∇dφ`, `p=dφ`. Without orientation, contracting both indices
of F into S or both into p gives zero. A trace of S or `S(p,p)`
would leave no antisymmetric partner. Thus one F index must meet p
and the other `S·p`; extra pairs of p give functions of Y. With one
volume form replace F by its dual and reduce the resulting pair of
volume forms to metrics. This exhausts both parities since
`dY=−2S·p`. The dual coupling integrates to a boundary term:
`b(Y)F∧dY∧p=d(B F∧p)` for `B′=b`, using both closure identities.
It cannot supply a second bulk mixing coefficient.

### Variation in unshifted variables

In the rest chart take `E_i=F_i0`, `b=curl A`, `v=u_t`, `g=∇v`.
Then `δY=2sv`, `δK_i0=2s²g_i`. Set `a=2s²h`, `c=4s⁴b₂` at
`Y=s²`. The [matched pressure](AMT-NULL-EXCEPTIONAL.md) gives
`m=2P′`, `M=m+4s²P″=m/(1−2s²/3)`. Twice the quadratic Lagrangian is

    M v² − m |∇u|² + |E|² − |b|² + 2a E·g + c |g|².

Varying `A₀,A` gives `div D=0`, `D_t=curl b`, `D=E+a g`.
Closure gives `div b=0`, `b_t=−curl D`. Varying u at fixed A,
integrating the rate gradient by parts in space first, gives

    π = M v − div(a E+c g) = (M−αΔ)v − a div D,
    π_t = m Δu,                 α = c−a².

Thus propagated Gauss removes the mixed term even for nonzero
transverse data. The constrained energy integral has density

    (|D|²+|b|²+M v²+α |g|²+m |∇u|²)/2.

Its time derivative integrates to zero by the two curl equations
and the scalar equation paired with v. With h zero the original c
remains; completing the square instead sets α zero and recovers
speed `√(1−2s²/3)` alongside unit Maxwell speed.

### Compact launch and a clock measurement

Take smooth nonnegative compact `u(0)=f` not identically zero,
`v(0)=0`, `D=b=0`. Then E and π also vanish initially. No exterior
potential or momentum tail seeds the test. For positive α put
`λ=√(M/α)`. A compact acceleration w would imply, for any unit n,

    0 = ∫ w (M−αΔ) exp(λ n·x)
      = m λ² ∫ f exp(λ n·x) > 0.

In fact the decaying solution outside the support is
`w=(mM/α²) [exp(−λ|x|)/(4π|x|)] * f`, strictly positive.
For Fourier inversion with measure `d³k/(2π)³`, the sine remainder
and `ω²≤m/α` give the uniform bound

    |δ√Y(t,x) − t w(x)| ≤ C t³,
    C = (m/α)² ∫ |f̂(k)| d³k / [6(2π)³].

Here `δ√Y=v` is the first variation of a scalar on a constant
background. At exterior distance d choose
`0<t<min(d,√(w(x)/(2C)))`. The rate change exceeds `t w(x)/2`
outside the unit light front. This comparison survives a joint
boost of the launch slice, background and observation event.
Neither gauge choice nor a group velocity bound removes it.

### Negative residual

For `β=−α>0`, `k₀=√(M/β)`, a sufficiently small positive bump has
nonzero transform near a point on the sphere of radius k₀.
The squared acceleration integral there contains a divergent
`∫ dr/(r−k₀)²`. Independently, choose real even smooth Fourier
bumps in `k₀+ε<|k|<k₀+2ε`, normalized in any fixed Sobolev norm
of u, again with zero initial v and Maxwell data. At fixed `t>0`
the norm is at least

    cosh(t √[m(k₀+2ε)²/(β(k₀+2ε)²−M)]) → ∞.

Even excluding the sphere itself cannot restore continuous dependence.
These packets test stability, not compact support.

The conclusions concern the tangent problem. Transfer to nonlinear
causality requires differentiable evolution along admissible compact
launch families with common exterior data. Vanishing α alone says
nothing about loaded overlap terms; the [AT215 equivalence](AMT-NULL-DERIVATIVE.md)
uses the shift in the entire action. No broader admission follows.
