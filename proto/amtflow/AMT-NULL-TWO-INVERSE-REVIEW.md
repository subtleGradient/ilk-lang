# AT239 independent check: whole slice versus patch

## Freeze

The [inverse draft](AMT-NULL-TWO-INVERSE.md) was visible before
this freeze. Recompute from the [AT229 action](AMT-NULL-TWO-CONE.md)
on the same bath cut. Reject the estimate for a missing normal slot,
uncontrolled harmonic mode or nonlinear difference term, or an
unpaid derivative loss. Test the patch against exact rest: require
both constraints through a compact transition, smooth realizability,
identical visible first jets throughout a ball and a signed nonzero
second field derivative after including both clock reactions.
Exact analytic checks only; no PP identification or physical run.

## Verdict · both claims pass

Reviewed draft blob `756bbeaa4755959355580c59f0df77f19379d68e`.
The spatial trace determines the missing Hessian globally. On a ball
its harmonic part can instead change the next electric acceleration.
Use the original AT229 coupling range for the local existence argument;
the conditional estimate itself only needs fixed nonzero h.

### Reconstruct the missing derivatives

Write `p=(s,a), r=(w,c)` in lower components. The wedge contributes
`−h(sc−wa)` to E and `−h a×c` to b. Consequently at the bath the
linearized gauge efforts are `δD=δE−hδ(c−a), δH=δb`.
For each clock l the pressure current is `−m l^♯`,
`m=(3+2l²)^(−1/2)`. Its density varies by three times the lower
rate variation, its flux by minus the spatial variation. Indeed
`δm=2δl₀` there. In the full divergences the extra wedge terms
are `−h div(N_F)·r,+h div(N_F)·p` on shell: differentiating
the other clock gives zero by antisymmetry. These and `div N_p`
have no linear part since N starts at fourth field order.

Thus with `v=u_sp`, the bath rows solve in this order (equalities
here are for the linearized system):

    ∂δa = −∂δv,                 ∇δs = ∂tδa,
    3∂tδs = div δa,
    div δc = div δa + div δE/h,
    ∇δw = ∂tδc = ∂tδa + (∂tδE + curl δb)/h,
    3∂tδw = div δc.

For the remaining matrix, `curl δc=0` implies
`‖∇δc‖₂²=‖div δc‖₂²`. One can integrate the div-curl
identity on a cutoff of radius R: the cutoff derivative costs
at most `C‖δc‖₆` **on the outer annulus**, tending to zero.
This avoids assuming the gradients of the potentials themselves
are in L². Without the exterior condition even constant changes
in w on aligned uniform states would escape detection.

For actual differences let `X=‖∂δ(p,r)‖₂`, `Y=‖∂δ(F,v)‖₂`.
The same elimination with additive row errors e gives
`X≤C(1+|h|⁻¹)(Y+Σ‖e‖₂)`. For each coefficient A of a
first derivative of `Z=(p,r,F)`, the error is a sum of

    (A₁−A_bath) ∂δZ  and  (A₁−A₂) ∂Z₂.

Smoothness on a small closed bath neighborhood bounds the sum
of norms by `L_h d (1+C_S)(X+Y)` using spatial `6,3` Hölder
and homogeneous Sobolev. Taking the product of this coefficient
and the elimination constant below one half closes the estimate;
Sobolev then supplies the stated L⁶ term. No derivative of the
measured rates is required. Under dilation `Z(t,x)→Z(t/R,x/R)`
the derivative L² and state L⁶ norms grow as `R^(1/2)` while
state L² grows as `R^(3/2)` for compact perturbations. The small
norms are invariant. Thus the latter stronger bound would fail.

### Compact control and signed acceleration

Choose a smooth compact cutoff λ equal to one on a neighborhood
of the ball. With `x=x₁,y=x₂`, prescribe

    φ=0,  χ=λκ(x²−y²)/2,  s=w=1,  b=0,
    D=curl(0,0,−hκλxy).

This makes Gauss exact even in the transition. Inside, `D=−hg`
with `g=κ(x,−y,0)`. Everywhere solve
`E+N_E(E,0,dt)=D+h∇χ`; its derivative in E at zero is identity.
The small branch is smooth, zero inside and outside the transition,
and O(|κ|) in each fixed smooth norm. Magnetic divergence and
clock compatibility hold by construction. The scalar charge
densities follow from the currents, not extra freely set data.
The [AT229 symmetric system](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables)
therefore has a smooth local solution by local symmetric hyperbolic
existence for smooth compact perturbations. Its initial time
derivatives are smooth coefficient multiples of spatial derivatives,
so the required L² and L³ bounds also hold for sufficiently small
|κ| at fixed cutoff.

On the ball all derivatives through order two of the cubic field
effort and of `N_p` vanish at release. Thus the pure pressure
divergences and their first time derivatives apply there. For χ,
`∂t(mw)−div(mc)=0` gives

    (m+2m³)χ_tt + 2m³ κ³(x²−y²) = 0,
    m=(1+2κ²(x²+y²))^(−1/2).

For φ, `φ_tt=0` throughout the ball, then `φ_ttt=0` since
the first Hessian vanishes and `Δs=0`. In particular `u,∂u`
match rest. Both `a_t,c_t` vanish initially. From `b_t=curl E`,
`D_t=−curl H` and `H=b−h a×c−N_b`, we get `b_t=D_t=H_t=0`,
hence `D_tt=0`. The wedge electric combination `sc−wa` has
zero first derivative and second derivative `∇χ_tt` because
`a_tt=∇φ_tt=0`. Therefore `E_t=0` but at `y=0`

    (E_tt)₁ = h ∂xχ_tt = −12h κ³ x/(3+2κ²x²)².

For nonzero x this differs from exact rest even with every spatial
derivative of both visible rates supplied. The transition is
essential: a compact gradient harmonic everywhere would vanish.
The full local states already differ in c and D, so this loss of
local predictability for the visible subset requires no signal
from the transition. The inverse concerns compatible records on
the specified slice only, under the [source distinctions](RELATIVITY.md).
