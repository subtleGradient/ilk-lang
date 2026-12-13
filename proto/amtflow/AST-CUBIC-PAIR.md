# Do two prepared cycles exchange momentum and internal charge?

## Freeze CI1 · reverse interaction test

Use [bounded C3](AST-CUBIC.md) at full material rest in flat η,
two identical positive-frequency radial minimizing waves separated
by distance D with relative phase θ. Constructed Cauchy data only.
Test the right half-space impulse and charge change, predicting
attraction for equal phases, repulsion for opposite phases and
signed transfer at quadrature. Require exact isolated controls,
the nonlinear evolution over nonzero time, the large-D coefficient,
and the residual force at quadrature. Distinguish initial flux,
near-core motion, signal propagation, and asymptotic scattering.
No superposition assumption for the dynamics or mechanical birth.

## Result · opposite impulses and a separate charge current

For large separation the leading rightward force and internal charge
flux into the right half have the same range, but differ by a quarter
cycle in phase. In particular **quadrature does not give exactly zero
force**. There is a smaller positive initial pressure there.

### 1. Actual Cauchy problem

Use `c=1`, `g=M²`, `λ=8M²` and the [positive radial profile](AST-CHARGE.md#existence-without-assuming-a-numerical-profile)
F of a [minimizer](AST-CHARGE-REVIEW.md) with angular frequency ω.
Set `κ²=M²−ω²`, `a=D/2`, `F_±=F(|x∓a e₁|)`. On one bath slice set

    u=φ+iψ=F_−+exp(iθ)F_+,       u_t=iωu.

These data have overlap from the start. Evolve the full nonlinear
wave, not two independent waves. At proper density one, v zero,
relaxed memory and zero heat, the interaction and its first two
density derivatives vanish. Both material masses stay on the same
strict acoustic branch; the scalar cone is the η light cone.
The material feels no force on this invariant branch. This isolates
the interaction of the **added fields**; it is not a PP torque or
material circulation. Smooth evolution on any fixed interval follows
from [the critical wave argument](AST-CUBIC-RELEASE.md#2-why-the-reference-lasts-for-arbitrary-fixed-h)
with scaled units and exponentially decaying data (outside a large
ball use small smooth tail data and finite propagation).

Write P,Q for the integrals on `x₁>0` of `−Re(u_t* ∂₁u)` and
`Im(u* u_t)` respectively, star denoting complex conjugation.
By stress and charge conservation their derivatives equal the
integrals over `x₁=0` of

    T¹¹=(|u_t|²+|∂₁u|²−|∇⊥u|²)/2−V(|u|),
    j¹=−Im(u* ∂₁u).

The other half gets the exact negatives. The energy flux at time
zero is `ω j¹`, so charge transfer also transports energy. Each
isolated rotating profile gives zero integrated pressure on **any**
such plane because its momentum density vanishes at all times and
its stress decays. Its charge flux vanishes pointwise.

### 2. Exact slice and asymptotic coefficients

On the plane let `r=√(a²+|x⊥|²)`, `f=F(r)`, `d=−aF′(r)/r`,
`cθ=cos θ`, `m=2(1+cθ)`. Then `u=(1+exp(iθ))f`,
`∂₁u=(exp(iθ)−1)d`. Subtract m times the zero integrated single
pressure. The normal-gradient term changes by `−2cθ d²`; the
mass, tangential and time terms cancel. With plane integrals,

    P′(0)=−2cθ ∫d² + (g/4)(m²−m)∫f⁴ − (λ/6)(m³−m)∫f⁶,
    Q′(0)=−2 sin θ ∫fd = −2π a F(a)² sin θ.

The last equality uses `d²x⊥=2πr dr`. At θ=π the pressure is
exactly `2∫d²>0`; at θ=0 it is negative for sufficiently large D.
At either quadrature it is `∫ f⁴(g/2−λ f²)>0` for large D, whereas
the two charge currents have opposite signs. Replacing θ by −θ at
fixed ω preserves initial pressure, not the full future solution.

Write `F(r)~A exp(−κr)/r`, `A>0`. To justify the coefficient, the
half-line Dirichlet equation for `rF` has source
`rF³(g−λF²)>0`, decaying faster than `exp(−κr)` by the profile
bound. Its Green kernel is
`sinh(κ min(r,s)) exp(−κ max(r,s))/κ`. Thus A is the integral of
that source against `sinh(κs)/κ`, and differentiating gives
`−F′/F=κ+1/r` up to exponentially small error. Consequently

    ∫d² = 2πa² ∫ₐ^∞ F′(r)² dr/r
         ~ πκ A² exp(−2κa)/a,
    ∫f⁴ ~ π A⁴ exp(−4κa)/(2κa³).

The leading pair of rates is therefore

    (P′,Q′) = −4π A² exp(−κD)/D (κ cos θ, sin θ)
               + o(exp(−κD)/D).

The length scale and coefficient come from the same isolated profile,
with no independent pair coupling.

### 3. A finite impulse, not just the initial derivative

For any **fixed** H the last expansion holds uniformly on `[0,H]`
as D grows. To see this, at each plane point use the backward light
cone of height at most H. Both individual waves and their first
derivatives there are bounded by `C_H f` for large a by the tail
formula and the triangle inequality. Their rotating sum has residual
and first spatial residual derivatives bounded by `C_H f³`, since
the first nonlinear term is cubic. The actual difference has zero
data. The retarded wave formula with mass treated as a source gives
an `O_H(f³)` difference by the bounded-value Volterra estimate on
that cone; differentiating in space gives the same gradient bound
by the product rule. Differentiating the spherical integral in time
uses only the source and its spatial gradient and gives the same
rate bound. Thus the stress and current errors at the plane are
`O_H(f⁴)`. Integration gives `O_H(exp(−4κa)/a³)` error relative
to the **exact initial rates**, since the rotating sum has
time-independent stress and current.

Integrating in time gives the displayed leading rates times H for
the actual changes. At quadrature the error competes with the
subleading pressure. For sufficiently short fixed H the sign still
holds: the zero-data difference and its first derivatives above
are `O(t f³)` for `0≤t≤1`, so the pressure error is at most
`Ct∫f⁴`. No sign is inferred at arbitrary times from that residual.

These are signed half-space transfers, not an acceleration law for
two identified centers. At fixed H and large D the plane has not
received a new signal from either center. The initial tails already
overlap; changing compact data outside the backward cone cannot
change this measurement. No collision outcome, long-range inverse
square law, or natural production of a pair follows. Analytic result
after `3d21c5c`.
