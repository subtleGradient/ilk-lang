# Can a weak pump texture translate relative to the exterior bath?

## Freeze AT186

Extend [AT185](AMT-NULL-STATIC.md) to a rigid profile at
velocity v relative to the exterior clocks. Use moving
coordinates without resetting the bath, the pulled-back
electric variable, and exact nonlinear remainders. Seek
a quantitative exclusion below the acoustic speed without
small total energy. At and above that speed test directional
dilations and identify a genuine sign loss or repair.
Keep the constraints and noncompact tails. Analytic only.

## Result · weak rigid profiles fail at every strictly sublight drift

Even **at sound speed**, a finite-energy texture of the
three-clock comparison cannot simply translate unchanged
in the domain below. Above sound speed a different spatial
dilation restores the missing sign. No total-energy
smallness or bound on the coupling κ is needed.

### 1. Moving chart and exact identities

Use bath time t and `y=x−v t`, `V=|v|<1`. Take all
clocks `t+ψ_i(y)`, `g_i=∇ψ_i`, with bath E,b also
profiles of y. Thus the actual rates are `1−v·g_i`.
The pulled-back two-form has electric entry `e=E−v×b`
and unchanged b. Closure is `curl e=0`, `div b=0`.
This is a shear of coordinates, not a new Minkowski
rest chart. Let `m=Σg_i/3`, `H²=|e|²+|b|²` and assume
smooth square-integrable profiles g_i,e,b with

    h=sup max_i (|g_i|, |e|, |b|) ≤ min(1/4096, √(1−V²)/128).

This lies inside the [AT181 domain](AMT-NULL-PUMP.md#3-all-principal-modes):
clock drifts are at most `h/(1−h)`, and the bath
field norm squared is at most `3H²`. Work on all space
with no defects or boundary sources.

Use the reduced metric-dependent Lagrangian

    L=Σ [P((1−v·g_i)²−|g_i|²)−P(1)+v·g_i]
       + (|e+v×b|²−|b|²)/2 + R/(1−W).

The linear subtractions are divergences. I,J,R refer
to the **bath** fields E,b, and W to the actual first
clock. In this section indices i on g label the clocks;
spatial components use j. Put

    U=Σ g_i·L_gi,    N=m·Σ L_gi,    B=b·L_b,    D=e·L_e.

The common-clock representative of the [AT185 pump](AMT-NULL-STATIC.md#1-keep-both-parts-of-the-pump)
has exactly the same form in t,y. The two integrated
amplitude identities are therefore

    ∫(U−2B−3D)=0,          ∫(N−D)=0.

To test a diagonal spatial dilation with weights `w_j`
and `w=Σw_j`, pull back all scalar profiles and the
spatial vector potential as a one-form. The electric
gradient scales as a covector and each b component as
the complementary spatial area form. The four-form
interaction is invariant under this spatial pullback.
The resulting zero-integral density is

    F_w=w L−Σ_j [w_j (Σ_i g_ij L_gij + e_j L_ej)
                       +(w−w_j)b_j L_bj].

This follows first for compactly supported variations
of coordinates by the chain rule, then by cutting the
linear vector field off on a growing annulus. The
additional derivative of the cutoff times position is
bounded, so the error is controlled by the L¹ tails
of `|g|²+H²`, using the subtracted L. The amplitude
tests pass by the same homogeneous H¹ representatives
and L⁶ tail bounds as AT185. Equivalently one may take
stationary variations in this chart with a temporal
cutoff of integral one; all temporal momenta in the
chosen representative are stationary.

### 2. Change only the transverse dilation at sound speed

Align the last axis with v (arbitrary at rest). Take
`w_parallel=−2`, both `w_perp=b₀`, and set

    d=1−3V²,        b₀=−2 for d≥0,    b₀=3 for d<0,
    Q=F_w + (3/4)(U−2B−3D) − (15/4)(N−D).

Then `∫Q=0`. For the Maxwell quadratic term the mixed
`e·(v×b)` has zero dilation weight because it pairs
transverse components of complementary degrees. Its
amplitude coefficient also vanishes (`−5·3/4+15/4=0`).
The remaining gauge contribution is exactly

    (b₀+5/2)(|e_parallel|²+|b_parallel|²)
       + (|e_perp|²+(1−V²)|b_perp|²)/2.

For each scalar put `u_i=v·g_i`,
`Δ_i=|g_i,perp|²+d |g_i,parallel|²`,
`S_i=|g_i,perp|²+|d| |g_i,parallel|²`.
Replacing its L term for a moment by `−Δ_i/2`, the
total scalar contribution is

    Σ_i [ |g_i,perp|²/4 + (−7/4−b₀)d |g_i,parallel|² ]
       + (45/4)( |m_perp|²+d |m_parallel|² ).

For d nonnegative this is at least `Σ S_i/4`. For
d negative the mean term can cost at most `15/4`
times the parallel sum with |d|, leaving coefficient
`19/4−15/4=1`. Isotropic dilation alone would not
give this supersonic result.

### 3. Keep the sonic degeneracy in the exact pressure

The [AT179 pressure](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
gives the following exact subtracted term:

    −Δ_i / D_i,    D_i=√((1+2u_i)²+2Δ_i)+1+2u_i.

In particular there is no neglected pure parallel cubic
error at d zero. For the stated h, `D_i≥1.99`,
`|1/D_i−1/2|≤3h`, `|∇_gi(1/D_i)|≤3` by differentiation
using `|Δ_i|≤2h²`. The coefficient vector contracting
`L_gi` in Q is

    Z_ij=(3/4−w_j)g_ij−(15/4)m_j.

It satisfies `|Z_i|≤8h` and
`Σ|Z_i·∂gi Δ_i|≤16 Σ S_i` by Cauchy–Schwarz in
the weighted squared norm S and the mean inequality.
Since `|w|≤6`, replacing the quadratic clock terms
by the exact ones costs at most
`(18+48+24)h Σ S_i`. This controls even arbitrarily
small nonzero |d| without dividing by it.

For completeness write `N_f=R/(1−W)`. Uniformly on
the stated domain

    |N_f|≤4H⁴,   |∂_(e,b) N_f|≤20H³,   |∂g₁ N_f|≤64H⁶.

Indeed the linear map to E,b has norm at most √3;
`|(I,J)|≤3H²/2` and its derivative norm is at most
`3H` (the two invariant gradients in bath variables
are orthogonal with equal lengths). The boost to the
first clock gives `W≤3H²`, `|∂_(e,b)W|≤6H` by
quadratic positivity. Its velocity is `−g₁/(1−u₁)`,
with derivative norm below 1.01. The rapidity derivative
estimate of [AT185](AMT-NULL-STATIC.md#2-a-positive-combination-independent-of-κ)
then gives `|∂g₁ W|≤12H²`. The displayed bounds follow
by the quotient rule. The coefficient vectors multiplying
the field derivatives in Q have combined norm at most
`8H` from §1, so the correction costs at most `512H⁴`.

Combining the estimates and `H²≤2h²` gives

    Q ≥ (1/4−90h) Σ S_i + [ (1−V²)/2−1024h² ] H².

Both coefficients are positive. If d is nonzero, every
entry must vanish. At d zero the two transverse spatial
derivatives of each clock vanish; the parallel derivative
is therefore constant across every transverse plane.
Square integrability on three-space forces it to vanish
as well. The sonic plane pulses of AT179 have infinite
transverse energy and are not counterexamples.

This excludes a rigid profile with any fixed sublight
drift in its specified neighborhood. It does not
exclude oscillating interiors, motion changing shape,
finite strong cores, or a singular transition. The
apparatus and the chosen relative drift transform
together under observer changes. Analytic deduction
after `31b1fbf`.
