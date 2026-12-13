# Does the emitting interaction restore acoustic gradient failure?

## Freeze AT232

In [AT229](AMT-NULL-TWO-CONE.md) restrict to planar
longitudinal data at zero gauge displacement. Derive
the exact reduced clock action at fixed flux. Test
a simple characteristic family near constant unequal
rates for genuine steepening, the leading coefficient,
gradient failure time and actual field and metric
response. Distinguish a simple-wave reverse test from
coincident-rate launch and fixed-radius 3D data.
Analytic only.

## Result · a smooth weak simple wave breaks at order inverse amplitude squared

The exceptional pressure prevents steepening of its
isolated characteristics. That cancellation does not
survive the [emitting two-clock interaction](AMT-NULL-TWO-CONE.md).
At any fixed sufficiently close but unequal pair of
rest rates there is a small simple wave with bounded
fields and causal speeds but a finite gradient failure
time. This is a planar reverse test.

### 1. Exact zero-flux mechanics

Write `a_i=φ_it`, `g_i=φ_ix` with `φ₁=φ,φ₂=χ`,
and let `J=a₁ g₂−a₂ g₁`. Take all waves longitudinal,
no magnetic flux, F electric entry E along x. Then
the G electric entry is `E−h J`. Any first-clock
boost along x leaves W equal to `E²/2`. As in
[AT217](AMT-NULL-DERIVATIVE-LOADED.md#1-exact-longitudinal-restriction)
this sector is closed by axial symmetry. The gauge
equations set the displacement constant. Choose zero:

    E−h J+n′(E)=0,         n(E)=E⁴/[4(1−E²/2)].

The regular inverse near zero gives `E=h J−h³ J³+O(J⁵)`.
Substitute at this stationary value, with no extra
flux term at zero displacement. The scalar action is

    L=Σ P(a_i²−g_i²)+V(J),
    V(J)=(E−h J)²/2+n(E)=h⁴ J⁴/4+O(J⁶).

In particular `V″=h² n″/(1+n″)=3h⁴ J²+O(J⁴)`.
All remainders here and below are bounded by Taylor
derivatives on smaller regular neighborhoods of the
fixed state; the analytic inverse gives differentiated
estimates as well.

### 2. Follow the actual characteristic

Use a plane of speed λ with `δg_i=u_i`, `δa_i=−λ u_i`.
The characteristic pencil from the reduced Hessian is

    diag(B₁,B₂)+V″ l lᵀ,
    B_i=m_i [λ²−1+2m_i²(a_i λ+g_i)²],
    m_i=(3−2(a_i²−g_i²))^(−1/2),
    l=(−a₂−λ g₂, a₁+λ g₁).

Indeed the second variation of J vanishes on the plane.
The null vector gives both clock equations after gradient
compatibility; no characteristic is inferred merely
from a change of determinant sign.

At `a_i=s_i>0`, `g_i=0`, let
`c_i=√(1−2s_i²/3)` and `m_i⁰=(3−2s_i²)^(−1/2)`.
Take `s₁≠s₂` in the regular rate interval, so `+c₂`
is simple and `∂λ B₂=2m₂⁰/c₂` there. Follow its
smooth local eigenvector with `u₂=1`, parametrizing
the simple curve by `w=g₂`:

    dg_i/dw=u_i,          da_i/dw=−λ u_i.

Since `V″=O(w²)` and B₁ remains separated from
zero, `u₁=O(w²)`, `g₁=O(w³)`, `a₁=s₁+O(w³)`.
In particular `J=s₁ w+O(w³)`. For a pure second
clock the straight line `a₂=s₂−c₂ w` gives
`B₂(c₂)=0` identically, by substitution or
[AT179](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics).
Consequently λ has zero first derivative at zero
and `a₂=s₂−c₂ w+O(w³)` on the coupled curve.
In the second row the new quadratic term is
`3 h⁴ s₁⁴ w²`. Solving gives

    λ(w)=c₂−C w²+O(w³),
    C=3 h⁴ s₁⁴ c₂/(2m₂⁰)>0.

Constants may depend on the speed separation and h.
The result is not uniform as the two rates coincide.

### 3. Observable breakdown

Choose a smooth nonnegative compact bump f with
`A=max f f′>0`. Set `w(0,x)=ε f(x)` on this exact
curve. Integrating spatial gradients gives compatible
initial potentials; exterior constants need not match
on opposite ends. The simple-wave equation
`w_t+λ(w)w_x=0` solves the full longitudinal system
until the map `x=ξ+t λ(ε f(ξ))` first loses regularity.
Thus for sufficiently small positive ε

    T_break=−1/min_ξ [ε λ′(ε f) f′]
           =(2 C A ε²)⁻¹ [1+O(ε)].

Specifically if `|λ′(w)+2C w|≤M w²` on the range,
the error in the inverse time is at most
`M ε³ ‖f² f′‖∞`. The crossing has nonzero f and
f′, with `w_x=ε f′/(1+t ε λ′ f′)` diverging.
The range of states remains the initial weak range;
in particular the material and signal bounds of
AT229 hold up to breakdown.

Along the same curve the physical readout is

    E=h s₁ w+O(w³),     1−q=h⁴ s₁⁴ w⁴/8+O(w⁶)

since `q²=1−E⁴/4`. Both spatial derivatives diverge
at first crossing for each fixed small ε: the
derivative of the latter with respect to w is
`h⁴s₁⁴ w³/2+O(w⁵)` and the crossing amplitude
is bounded below by a positive multiple of ε.
No state leaves the interior by amplitude first.
At h zero the pure characteristic is exactly constant.

This family uses prepared correlated gradients, a
longitudinal electric field fixed by Gauss and unequal
background rates. It is not the [flat launch](AMT-NULL-TWO-EMISSION.md)
or a finite-radius counterexample to small compact
scattering. No shock continuation is chosen. The
time and speed refer to the same jointly transformed
exterior apparatus. Analytic deduction after `ce61206`.
