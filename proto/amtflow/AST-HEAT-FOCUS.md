# Can a weak incoming pulse exhaust the thermal response?

**Yes for the proposed heat metric with a positive initial slope.**
This is an analytic counterexample to forward invariance, not a
discovery launch. It needs an independent Maxwell pulse. A mechanically
driven field-free start cannot produce this pulse under [the proposed
equations](AST-HEAT.md).

## Exact cold sector

Take the notation of [the heat balance](AST-HEAT.md#2-reciprocal-work-not-a-passive-optical-display).
Let `c(0)=0`, `c′(0)=a>0`, `κ>0`. Set `ψ=x`, `γ=I`, `χ=0` and the
material at rest on all of space. Then `s=1`, `m=η`, `J=A=0`.
The field stress is the usual conserved Maxwell stress, the interaction
in the label momentum vanishes identically and the heating numerator
is zero. The rest-frame spatial trace of Maxwell stress equals W by
tracelessness. Thus

    W=κ(|E|²+|B|²)/2,     d=1−a W/2.

Until `d=0`, any smooth free Maxwell wave in this sector solves the
coupled equations. The mechanical correction `B_c` is zero, so both
SC-1 masses retain their resting characteristic margins. On each closed
subinterval with `d>0` the advected rates are regular. No pressure
projection, imposed restraint or instantaneous stress adjustment is used.

## First contact from compact data

Use the [compact backward Maxwell construction](LAW-G1-FOCUS.md)
without its G1 constitutive coefficients. At time zero choose smooth
compact divergence-free E nonzero at the origin, B zero. Rescale E
so `W(0,0)>2/a`. The free backward solution is smooth with compact
support on each slice. Its components satisfy the three-dimensional
wave equation with smooth compact Cauchy data; the spherical means
formula gives uniform `O(1/T)` field amplitudes at `−T`. Both Gauss
constraints propagate. At sufficiently large T, every point starts
below any prescribed positive amplitude bound.

The spatial maximum of W is continuous on this finite time interval
by finite propagation and compactness. It therefore first reaches
`2/a` at some time before zero. Use the solution only up to that
first contact. The formal free focus selected the incident data; it
is not an evolution of the admitted law past the thermal exit.
Rescaling the incident solution as `F(t/ℓ,x/ℓ)` preserves peak and
threshold while multiplying total excess energy by `ℓ³`. Thus even
arbitrarily small total energy **and** pointwise launch amplitude do
not suffice together without a length or regularity restriction.
Derivatives are not uniformly controlled by this rescaling.

## Is zero divided by zero removable?

On the strictly cold unstrained path one can formally continue the
free solution with zero heat. The rate has **no continuous extension
on the full state domain** at a first contact. To see this, vary the
spatial label matrix P by a small nonzero simple shear, keeping
`γ=I, χ=0, s=1`. Write `Y=(PPᵀ)⁻¹` and

    N=2 tr(A²)/(μτ)=μ tr[(dev Y)²]/(2τ)>0.

At zero heat J remains zero. Use the contact field scaled by b. Then
`d=1−b² U(P)` where `U(P)=a tr(PᵀP T_f^spatial)/2` uses the unscaled
field. It tends to one, so for any fixed positive rate R choose
`b²=(1−N/R)/U(P)` for sufficiently small shear. Now `d=N/R>0`,
the field tends to the original field, and `Dχ=R`. The unstrained
approach instead has `Dχ=0`. These are locally compatible constant
states, not a claim that every such path is dynamically reachable.
The mechanical margin persists by continuity at `c=0`. Assigning zero
at contact would therefore add a branch selection, not cancel a common
factor. This is not a proof of nonuniqueness of smooth solutions.

For `c′(0)=0` this particular cold obstruction disappears. That does
not establish invariance after heating or supply a physical reason for
a zero slope. A bounded operating domain needs its own preparation
and first-exit rule.
