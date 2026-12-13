# Independent audit of the pressure quantile test

## Freeze · AT262

Review [AT262](AMT-CONE-QUANTILE.md), working-tree blob
`bb1ff0355acbb472bf20130113e6a1b26db69e52`. Recheck the weighted
layer balance and velocity split without relative pressure control.
Test rank ordering with gaps, ties and singular endpoints, the transfer
to spacetime volume, both tail examples and the scope of sharpness.
Analytic only.

## Verdict · passes as a sufficient open-cone test

The change of mass removes the relative pressure hypothesis. The
ordering bound is optimal given the distribution of the truncated
pressure variable Y under that mass. This does not establish a necessary
condition for cold support in terms of the patch tail F.

### What the ramp controls

Write `A=ρ+p=(e+p)γ²`. Since `ρ=e+(e+p)(γ²−1)` and `p=e/q`
with `0<q≤1`, the zero sets of A and ρ agree. Local integrability
of both ρ and p makes `μ=A dx dt` finite on the compact cap. The
highest loaded value H is therefore unchanged by the weighting.

For `d=H−f`, time substitution at fixed x gives `dt=dd/h`. Thus
the pushforwards of μ and `N dx dt` have densities `M′` and `W′`;
no mass sits at zero. Every `0<s<H` has `M(s)>0` by essential
supremum. In the [launch calculation](AMT-CONE-CONCENTRATION-REVIEW.md#coarea-and-launch)
the smoothed ramp still pairs only with initial energy and momentum
divergence, both zero on its base. The symmetric tensor is positive
semidefinite with Euclidean trace `3A−ρ−e`. Hence

    0 ≤ W′(s) = −∫_{d<s} S:∂²f ≤ 3 sup‖∂²f‖ M(s).

Integrate after division by M on `(ε,a)` and let ε decrease to zero
by monotone convergence. This gives (2) even if M starts arbitrarily
flat. No derivative of the pressure or inverse of M enters.

The lab formula `N=A(h−w·z)²−pD`, `D=h²−|z|²`, yields

    N/A = D e/A + D|w−v|² + ((w−v)·z)²,
    e/A = (1−|w|²)/(2+P),       v=z/h.

On `|w−v|<b`, `1−|w|²≥2b−b²≥b`, so the first term pays at
least `D₀ b/[2(1+P)]`. Elsewhere the second pays `D₀ b²`.
Consequently (3) follows with Y as defined in AT262. For `y≥0`,
`Y>y` always selects the bounded-boost region, where
`A≤P_c(1+P)/(2b−b²)`. This proves the tail comparison without
controlling A by pressure outside that region.

### Ranks, including ties

Put `m=M(a)`. For `0<u<m` take the last `s≤a` with `M(s)=u`.
Then `μ{d<a,M(d)≤u}=u`: flat intervals and their endpoints carry
zero μ. Thus `r=M(d)` has length measure on `(0,m)`. Pressure may
still have atoms or vary along a level.

At threshold y put `t=T(y)`. For `0<t<m`, the sets `E={Y≤y}`
and `B={r>t}` in the layer have equal mass. Pointwise,

    (1_E−1_B)(1/r−1/t) ≥ 0.

Integration gives `∫_E dμ/r ≥ log(m/t)` even for infinite left side.
At `t=m` the bound is zero; at `t=0` the full rank interval costs
infinity. Tonelli with `(1+y)⁻²` now gives the stated lower bound
on (3). Since `T≤C_K F_K`,

    log⁺(1/F_K) ≤ log(m/T) + log⁺(C_K/m).

The additive term is integrable against this kernel. In particular
neither normalization nor zero tails create an exception.

### Borderline, sparse and finite cases

For `g(y)=y/(log y log log y)` at large y, `log(1+y)=o(g(y))`.
An integrable `exp(αg(P))` therefore bounds F by `C exp(−αg(y)/2)`
using eventual monotonicity. The divergence is that of `log log log y`.
For a separate sparse check, assign weighted volume `exp(−2ⁿ/n)` to
`P=2ⁿ`, `n≥3` (ordinary volume divides this by `1+2ⁿ`). On
`[2ⁿ⁻¹,2ⁿ)` the tail is comparable to its first summand since
successive ratios tend to zero. Each interval contributes order
`1/n` to (1). These are distribution tests only.

On unit rank length, `x=log(1/r)` gives `Y=x²`, `T(y)=exp(−√y)`
and cost `∫₀^∞ dx/(1+x²)=π/2`. Every threshold attains equality
in the ordering bound. Explicitly `s=π/2−arctan x` gives
`M(s)=exp(−cot s)` on `(0,π/2)`, with `M′=M(1+Y)` and zero
initial limit. Thus even an immediately positive, flat onset fits
the normalized scalar inequality. This example specifies no conserved
PP current and gives no evidence of superluminal transport.

Finally the [slice argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
uses local integrability of the full flat current through launch.
It yields zero deviation energy on every interior slice in the weakly
continuous representative, not a value on the null boundary or
uniqueness for loaded data. The invariant tail uses rest pressure and
four-volume; the auxiliary lab ranks need not be invariant.
