# Does the immediate recoil obstruction survive hyperelasticity?

## Freeze AT148

Use the [AT5](AMT-HYPER-PULSE.md) coefficient balances with
constant nonnegative h. At and below the zero temporal load
coefficient test a spatially curved exponential, retaining
transverse pressure to control both endpoint layers. Above
it seek a short-slab control satisfying both balances and
compact support, and check what cone and extra source
conditions it violates. Analytic only.

## Result · the endpoint is excluded; above it a superlight control exists

For `0≤h=8C₁/P_c≤1` the [AT5 coefficients](AMT-HYPER-PULSE.md)
admit no nonzero first skew or quadratic load supported
in a common ball on any positive-duration slab. This
includes the exceptional value where the D coefficient
of the temporal balance vanishes. For `h>1` the reduced
balances alone permit a short compact example, but it
propagates faster than baseline light. Neither statement
is an admission of an intact physical law.

### 1. Retain the degeneracy instead of dividing by it

Divide the symmetric balance by `1+h` and write
`β=(1−h)/(1+h)`. Before the Maxwell addition the two
entries are `βD−Z,D+Z`. For `0≤β≤1` the
[AT147 test tensor](AMT-RECOIL-SLAB.md#1-an-auxiliary-tensor-with-the-same-double-divergence)
has entries

    H=βD+|e|²,     m=−σ e×b,     P=(D+|b|²)I−e⊗e−b⊗b.

It has zero double divergence. With `a=α³<1` and any
spatial unit n let `B=|b_⊥|²`, where the projection is
perpendicular to n. Then

    0≤H≤(1+a)D,     (n·m)²≤H B,
    P_n≥(1−a)D+B,   tr P≥(3−a)D+2|b|².

At β zero there is no fixed strict improvement in the
mixed bound if B is allowed arbitrarily large compared
with D. This is why the original one-direction proof
does not directly cover that endpoint.

### 2. Buy the missing fraction from spatial curvature

Take a compact time subinterval and the same θ and ω
as [AT147](AMT-RECOIL-SLAB.md#2-an-arbitrarily-short-test).
Choose a point outside the spatial support ball and write
y for displacement from it. On the support
`0<l≤r=|y|≤L`. Use

    ψ=exp(k r²/2) f(t),       f=sin^p θ

on the interval, zero otherwise, with a spatial cutoff
outside the support. Here k is positive, p an integer
at least four. The spatial Hessian divided by the
exponential and f is `k² y⊗y+k I`. Set `n=y/r`.
The mixed contraction is bounded in magnitude by

    2 k r |f′| √(H B)
       ≤ (k²r²+k) B f + λ H f′²/f,
    λ=k L²/(k L²+1).

Indeed the local coefficient `k r²/(k r²+1)` is at
most λ. The first term is paid by the directional B
and half or less of the magnetic trace. Choose
`p=max(4,ceil(k L²+1))`. Then

    f″−λ f′²/f
       = ω² f [p((1−λ)p−1)cot² θ−p] ≥ −p ω² f.

The endpoint extension is C². Thus the entire contraction
divided by the exponential is bounded below by

    f {[k² l²(1−a)−p ω²(1+a)]D + k|b|²}.

At fixed interval and fixed support geometry the bracket
coefficient becomes strictly positive as k increases,
since p grows only linearly. The zero integral now forces
D and b to vanish, hence also e. The proof uses no
ratio of measured entries at a node, and no bound on
the first magnetic field relative to the rotational speed.

### 3. A rejected control above the threshold

Let `h>1`, `c_*²=(1+h)/(h−1)>1`. Set the first skew
identically zero, so Z vanishes, and solve

    D_tt=c_*² ΔD,    D(0,x)=F(|x|),    D_t(0,x)=0,

where F is a nonnegative smooth bump supported on an
annulus `r₁≤|x|≤r₂`, strictly positive inside. For
`0≤t<r₁/c_*`, put `G(s)=s F(|s|)` and use

    D(t,r)=[G(r−c_*t)+G(r+c_*t)]/(2r).

The apparent quotient is identically zero near the center:
if the first argument is negative its magnitude is below
r₁. The solution is smooth, nonnegative and compact on
any closed shorter interval. The first-order balances
also hold with `H₀=(1−h)D`, `P₀=(1+h)D` and the raised
second-order skew

    A₂⁰ⁱ=−∂i ∫₀ᵗ P₀(s,x) ds,   A₂ⁱ⁰=−A₂⁰ⁱ,   A₂ⁱʲ=0.

Indeed `∂t A₂⁰ⁱ+∂i P₀=0` and
`∂t H₀+Δ∫₀ᵗ P₀ ds=0`. The [AT4 inequality](AMT-RECOIL-PULSE.md)
holds trivially. The total signed temporal entry is constant.
This only realizes the tested balances: the second skew
electric part generally has nonzero divergence, and no
full PP velocity or constitutive continuation is supplied.

The outer support radius grows as `r₂+c_*t`, so the
control violates the physical domain of dependence from
the actual launch support. It would fit an artificially
larger enclosing ball over a short enough time, which is
why a loose outer envelope alone cannot certify a front.
The test uses the same bath and launch under joint boosts.
It neither evades the [longer AT5 exclusion](AMT-HYPER-PULSE.md)
nor proves that all other `h>1` solutions have this front.
Analytic deduction after `9acdb97`.
