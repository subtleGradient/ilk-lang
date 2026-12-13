# Does the common acoustic degree reverse the hardening prediction?

## Freeze AT251

For [AT250](AMT-NULL-TWO-LOCK.md) distinguish fixed
diagonal charge from fixed mean exterior clock rate.
Test infinitesimal spatial sidebands of the exact
uniform periodic solution with longitudinal displacement
zero. Keep both clocks dynamical. Resolve frequencies
of order amplitude and growth rates of order amplitude
squared by a controlled Floquet calculation, including
the acoustic zero harmonic. Require the sign, band
and error away from degeneracies. No inference of
nonlinear saturation or particle selection. Analytic only.

## Result · the uniform hardening oscillator has a growing long-wave band

The common charge response reverses the sign relevant
to spatial concentration. In the [locked comparison](AMT-NULL-TWO-LOCK.md)
with peak differential momentum A and fixed background
diagonal charge two, take bath wave number `m A K`.
For K in a compact subinterval of `0<K<√(5/2)`
there is a real growing Floquet exponent

    λ=m A² [ ½ √((K²/3)(5/6−K²/3)) + O(A²) ].

The leading maximum is `5m A²/24` at `K²=5/4`.
This is a temporal instability of an extended prepared
oscillation. It neither demonstrates binding nor
requires a change to the physical propagation cone.

### 1. Two different mean conditions

Use dimensionless time and space rescaled by m and
potentials multiplied by m, so the gradient entries
are unchanged. Write `H` for the single-clock
Hamiltonian of AT250. On a uniform orbit let
`π_χ=b+j`, `π_φ=b−j`. At b one,

    H″=1/3,    H‴=−2/3,    H⁗=14/9.

Take the turning point `j=A` at time zero. At
`b=1+O(A²)`, the orbit has `j=A cos θ+O(A³)`
in periodic phase `θ=ωt` and

    ω=1−(b−1)+7 A²/24+O(A⁴).

Indeed the zero-amplitude frequency is `√(3H″(b))`
and the quarter-period integral in AT250 is analytic
in b and A² near this orbit. Smooth analytic ODE
dependence over one normalized period gives the
profile expansion with fixed finite derivatives.
The mean of the common temporal rate is

    ⟨[H′(b+j)+H′(b−j)]/2⟩
       =1+(b−1)/3−A²/6+O(A⁴).

Thus choosing mean rate one instead requires
`b=1+A²/2+O(A⁴)` by the implicit function theorem,
and gives `ω=1−5A²/24+O(A⁴)`. This is a family
of homogeneous solutions, not yet a prescription to
equilibrate the mean instantaneously.

### 2. Keep the actual spatial response

Return to b one. For a longitudinal Fourier mode at
zero displacement the [stationary wedge work](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics)
is quartic in the longitudinal wedge, which vanishes
on the entire homogeneous history. It contributes
no quadratic variation. The potential contributes
the relative restoring force. Let U,Z denote the
half-sum and χ-minus-φ half-difference of potential
perturbations, and B,J the corresponding momentum
perturbations. For each of the functions

    H″(π),       M(π)=π/H′(π)

take the half-sum and half-difference at `1±j`,
denoted `(L,M₁)` and `(N,Q)` respectively. The
second function is the absolute spatial stiffness
at fixed momentum since the rate-gradient Hessian
cross term vanishes at zero spatial gradient. The
exact linearized system in dimensionless time is

    U̇=L B+M₁ J,             Ż=M₁ B+L J,
    Ḃ=−A² K²(N U+Q Z),     J̇=−3 Z−A² K²(Q U+N Z).

Here the factor three is twice the restoring
coefficient in mass units. The expansions at b one are

    L=1/3+(7/9) A² cos²θ+O(A⁴),   M₁=−(2/3)A cos θ+O(A³),
    N=1+O(A²),                    Q=(2/3)A cos θ+O(A³).

No term in the common momentum equation has been
replaced by a static pressure constraint.

### 3. Resolve the slow acoustic mean

Seek a Floquet mode with periodic amplitudes and
replace each dot by `D=ω∂θ+A² σ`. Set `U=A u`,
`B=A b₁` in those amplitudes. Eliminate Z via

    Z=−(D J+A³ K² Q u)/(3+A² K² N).

The exact common rows become

    D u=L b₁+(M₁/A) J,
    D b₁=−A² K²(N u+(Q/A) Z).

The quotients are analytic at zero by parity.
Retain the mean of the second equation **divided
by A²** before taking the limit. At zero set
`J=x cos θ+y sin θ`, `Z=−J′/3`. The nonconstant
part of b₁ vanishes. The first mean equation fixes
`b₁=x` since `⟨cos θ J⟩=x/2`. The other mean
equation is

    σ x + K² (⟨u⟩+(2/3)⟨cos θ Z⟩)=0.

It fixes the mean potential for K nonzero. The
nonconstant part of u follows by periodic integration.
In particular the slowly varying common momentum
is not zero even though the *background* has fixed
charge. Setting it to zero would lose the instability.

Substitute Z in its evolution equation and multiply
by minus three. Through order A² the equation,
using the leading `J″=−J` in the correction, is

    J″+J + A²[2σ J′+(7/12)J″
         +(7 cos²θ/3+K²/3)J−2 cos θ b₁]=O(A⁴).

The `7/12` term is the period change. The spatial
stiffness correction comes from the denominator
of Z. Project onto the first harmonic and divide by
A². The limiting two rows are

    (K²/3−5/6) x + 2σ y=0,
    −2σ x + (K²/3) y=0.

The negative cosine entry comes from
`−7/12+7/4−2=−5/6`; the sine correction cancels.
The determinant yields the stated pair. Above
`K²=5/2` the two leading exponents on this scale
are imaginary; this calculation alone is not a
stability theorem for every band.

### 4. Why the exponent is an actual root

For fixed x,y,σ solve the two common rows with
the second mean rescaled as above, and the complement
of the first harmonic of the Z equation, for u,b₁
and the complementary part of J. These are bounded
linear maps from periodic `H¹,H¹,H²` to L² rows
with the indicated projections. At A zero the
complementary second derivative plus identity is
invertible off the first harmonic. Next the zero-mean
derivative fixes the nonconstant b₁, the first common
mean fixes its constant, the first oscillatory row
fixes the oscillatory u and the second mean fixes
the last constant with coefficient K². These inverses
are bounded uniformly for K in the stated compact
set and σ near the indicated roots. The substituted
equations are analytic in A² there. A bounded inverse
persists by a Neumann series. The remaining two
projections vanish identically at A zero before
division, so their divided matrix has an analytic
extension and differs from the displayed limit by
`O(A²)` in operator norm.

The determinant has simple real roots in the open
band; real analytic continuation gives actual real
exponents. The error inside the brackets in the
result is bounded by A² times the supremum of the
continued root derivative in A² on a smaller compact
chart. No bound uniform at K zero or the band edge
is claimed. Restoring m gives the bath rates above.
The longitudinal field perturbation is observable:
the first electric variation is h times the wedge
variation, with leading spatial factor `2 i m A K Z`
if potentials are in original units. It is not an
independent free light wave.

This test uses the causal longitudinal subsystem
of the reciprocal action, not superluminal transport
from a temporal exponent. Its periodic background
has infinite spatial work. Compact preparation,
nonlinear growth and retention are separate questions.
The apparatus and background are carried together
under boosts. Analytic deduction after `ea4ccae`.
