# Can the smooth heat law pay for an acoustic shock?

## Freeze CJ1

After [CR3](AST-CUBIC-STEEPEN.md), test a planar timelike
longitudinal discontinuity with nonzero material through-flow in
bounded C3, fixed positive proper R1 time, flat η. Use a unit-density
unstrained cold upstream trace and bounded one-sided states, no
surface inventory, external impulse or singular field source. Enforce
continuous labels and distributional currents for labels, memory,
stress and retained heat. Predict that the smooth R1 production
cannot pay the energy jump, with missing heat cubic in compression.
Test signs, weak front speed, scalar background dependence including
degeneracy, and a minimal proposed jump rule. Do not assume such a
front forms, or equate jump compatibility with a weak solution.

## Result · a missing surface production term

The smooth heat equation, continued as an equality of currents
with only the bounded R1 source, forbids the ordinary small acoustic
shock at cold rest. The energy required per passing label is
positive and cubic in compression there. The same coefficient
sets the direction of characteristic steepening. It is not fixed
by the frozen sound speed alone.

### 1. What can jump?

Work in the front rest frame with unit spacelike normal toward
downstream, positive label flux `j=s uⁿ>0` and no transverse motion.
For jumps `[·]` take downstream minus upstream. A timelike surface
is noncharacteristic for the canonical wave: a field jump would
give a derivative of a delta in its wave equation, and a jump in
normal derivative would give a delta. With continuous traces and
piecewise smooth data the tangential derivatives also match. Thus
U and its first derivatives agree across the front. The scalar
stress, charge current and bounded exchange supply no singular
impulse or heat. This does not set the common field value to zero.

Label conservation fixes j. A planar axial label with tangential
labels unchanged has `∂t label=−j`, `∂n label=√(s²+j²)` in
this frame, so continuity along the front is compatible. By label
conservation the [R1 memory equation](SC1-RELAX.md#L69) in smooth
regions is also an equation for `∂μ(su^μ γ)` on label components.
Its right hand side is bounded at either trace. Continuing that
current without an added impulse gives `j[γ]=0`; memory stays I.
Likewise `∂μ(sχu^μ)=R_loss` would imply `j[χ]=0`. These are
specific weak extensions, not consequences of a pointwise ODE at
a discontinuity. A finite R1 time gives no delta for bounded shape.

### 2. Energy and momentum require a different jump

With identity memory and transverse labels unchanged use the
[longitudinal energy](AST-CUBIC-SELF-HARMONIC.md#1-second-order-sound-in-the-bath-frame)
at the common value of U:

    e₀(s)=ms+s²/2+(α/2)(s^(2/3)+2s^(8/3)−3s²)
           + sin φ (s−1)³/3 + sin ψ (s−1)⁴/4,
    e=e₀+sχ,     h=e₀′+χ,      p=s e₀′−e₀.

Here p is **normal rest stress**, not the mean pressure. It
follows by varying axial proper density at fixed transverse labels;
the temporal-normal block of stress has enthalpy `e+p=sh`.
Thus `Tⁿ⁰=j h √(1+j²/s²)` and `Tⁿⁿ=p+j²h/s`.
The upstream has `s=1, χ=0, h=w=m+1`. Continuity of both fluxes
requires, with `P=p(s)−p(1)`,

    j²=P/(w−h/s),        h²−w²=P(h/s+w).

The second relation follows by squaring the energy equality and
using momentum. Positive enthalpy and j fix the unsquared sign.
Near rest the unique positive branch is

    h_req=P/(2s)+√(w²+wP+P²/(4s²)),      χ_req=h_req−e₀′(s).

There is no division at the zero jump: use the continuous speed
limit below. All quantities are rest scalars or contractions with
the surface normal, so a joint boost changes neither j nor this
heat cost. No material is removed at the front.

### 3. Weak shocks and the sign test

Let `x=s−1`, `K=1+4α/3`, `c²=K/w`, `C=28α/9+2 sin φ`,
`D=−4α/3+6 sin ψ` (third and fourth derivatives of e₀ at one),
`B=K−w`, `G=C−3Bc²`. Substitution of the cold enthalpy in the
unsquared-in-h polynomial `h²−w²−P(h/s+w)` gives zero through
second order, then

    −wG x³/6 + [−wD/12 + KC/4 − KB/2 + CB/6] x⁴ + O(x⁵).

Its h derivative at zero jump is `2w`, so

    χ_req=G x³/12+O(x⁴).

For zero fields G is strictly positive for both masses. For any
fixed trace with nonzero G the required jump is therefore nonzero
for either sign of a sufficiently small nontrivial x. This directly
contradicts the source-only heat continuation. On compression at
zero field, setting χ to zero while conserving momentum would
leave an uncompensated energy flux. This is not the smooth bulk
relaxation cost during a later downstream history.

For a check independent of pressure sign alone, the incoming and
outgoing squared material speeds in the front frame are
`V₁²=j²/(1+j²)`, `V₂²=j²/(s²+j²)`. The axial rest sound tangent
is `c_s²=s e₀″/h` with memory and heat frozen. Expanding gives

    V₁²−c² = G x/(2w)+O(x²),
    V₂²−c_s² = −G x/(2w)+O(x²).

For example `P=Kx+(K+C)x²/2+O(x³)` and
`w−h/s=−Bx+(B−C/2)x²+O(x³)`, giving the first line and
`j²→K/(w−K)>0`. Thus `Gx>0` gives supersonic inflow and
subsonic outflow relative to the longitudinal family, with both
material speeds strictly sublight. It is also exactly the weak
positive-heat side. The same G at zero fields occurs in the
[right-ray coefficient](AST-CUBIC-STEEPEN.md#4-characteristic-crossing)
`−G/(4wc²)`. The shock test uses velocities relative to the front,
not a lab-frame subtraction of speeds.

### 4. A change invisible to the linear probe

Although C3 has the same unit-density tangent at any field value,
`G(φ)=G(0)+2 sin φ`. For both masses `0<G(0)<2`. At
`φ=−π/2` a small compression instead requires *negative* heat
from a cold upstream, while the weak expansive jump has positive
heat and the compressive characteristic ordering. This is a trace
test, not evidence that a cold launch reaches that field. In
contrast the scaled CP4 minimizing profile has `|φ|<1/√8`,
which keeps G positive even in the lighter bath.

At `G=0` the cubic criterion is silent. The next term is

    χ_req=[D/24 + BK(4w−5K)/(8w²)] x⁴ + O(x⁵).

This follows from the displayed cold residual since the cubic
correction is zero. Choosing `sin ψ=±1` gives opposite signs
for both masses. If this term also vanishes use the exact root;
no sign or admissibility is inferred from a zero leading term.

### 5. Proposed repair and remaining stop

**OURS, not admitted:** keep the bounded memory current and allow
`∂μ(sχu^μ)=R_loss + j[χ] δ_Σ`, where the delta uses proper surface
measure and the coefficient is fixed by the conserved stress and
label jumps above. Require nonnegative singular production. The
new assumption is conversion to advected heat at an unresolved
front, without separate surface energy, memory impulse or scalar
source. It introduces no adjustable heat fraction. It is not
derived from the supplied AMT dynamics. In the [recoverable current](AST-CUBIC-APERTURE.md)
it appears with a minus sign; the full stress still conserves
energy. No instantaneous injection of doublet charge results.

These are trace conditions only. They do not solve onset, existence
or uniqueness of the balance-law continuation, relaxation behind
the front, oblique shear shocks, degenerate waves or contact.
In particular a constant strained downstream state would itself
relax. No rollout past the first unsupported event is authorized.
Analytic deduction after `08588ed`.
