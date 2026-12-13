# What energy should be differentiated to recover the pair force?

## Freeze CI3

For the [CI1](AST-CUBIC-PAIR.md) family compare raw scalar energy,
energy minus frequency times charge, and a preparation with exactly
twice the isolated charge. Test whether the leading force and charge
current are recovered as separation and relative-phase derivatives.
Keep overlap contributions and derivatives of all remainders. Check
whether enforcing the charge constraint changes the actual Cauchy
flux and [local center](AST-CUBIC-PAIR-CORE.md) acceleration. Test
the first surviving term at quadrature. Analytic reverse control only.

## Result · fixed charge recovers the leading force, not an exact potential

Use the same flat rest branch and notation as CI1. Let L and F be
the left and right real profiles, `c=cos θ`, `u=L+exp(iθ)F`,
`N₀=∫F²`, `S=∫LF`, `N=2N₀+2cS`. Write E₀ and `q₀=ωN₀` for
single-wave energy and charge. All derivatives below are of the
specified family of initial data, not time evolution along a fitted
potential. The material contributes zero relative energy throughout
this invariant branch.

### 1. The large term in the wrong comparison

With `u_t=iωu`, define

    W=E−2E₀−ω(Q−2q₀),         Q−2q₀=2ωcS.

For **exactly** `Q=2q₀` at the same field values take
`u_t=iω_D u`, `ω_D=2q₀/N`. This is the least time kinetic energy
at that charge by orthogonal projection, not a new law parameter.
The adjusted energy difference is exactly

    W_fixed=W+(2ωcS)²/(2N).

In W the quadratic spatial overlap is
`c∫(∇L·∇F+κ²LF)=c∫L N_f(F)=cJ`, where
`N_f(F)=gF³−λF⁵`. The nonlinear potential terms linear in either
profile sum to `−2cJ` by reflection. Every remaining monomial
contains at least two powers of each profile. Hence

    W=−cJ+O(∫L²F²),       J ~ 4π A² exp(−κD)/D,
    S ~ (2π A²/κ) exp(−κD).

The extra factor D in S matters. To justify these comparisons
including derivatives, keep the right center fixed. For J use
`L/l_D→exp(−κy₁)` from [CI2](AST-CUBIC-PAIR-CORE.md) and
`∂D L/l_D→−κ exp(−κy₁)`, where `l_D=A exp(−κD)/D`.
Both ratios are dominated by `C(1+|y|)exp(κ|y|)` using the
triangle inequality and the smooth tail bound. The cubic decay of
`N_f` permits dominated convergence. Thus `J′~−κJ`.

For S use the two-focus integration formula, with distances r,s
to the two centers and `h(r)=rF(r)`:

    S=(2π/D)∫₀^∞ dz ∫_{z/2}^{D+z/2} h(r)h(D+z−r) dr.

Indeed the volume element is `2πrs dr ds/D` and `z=r+s−D`.
Write `h(r)=exp(−κr)B(r)`. B approaches A exponentially with
exponentially decaying derivative by the radial Green formula.
The inner integral after removing `exp(−κ(D+z))` is `A²D+O(1)`
uniformly in z, and its D derivative is bounded by endpoint and
`‖B′‖₁` bounds. Thus `S′~−κS`. Since `|F′|≤CF`, derivatives
of the nonlinear remainder cost at most `C∫L²F²`, also for θ.
This integral is `o(l_D)` already by `sup LF ≤ C l_D` and the
S estimate. All comparison errors are uniform in θ.

It follows that both W and W_fixed give the same leading generalized
forces on taking their negative gradients:

    (−∂D W_fixed, −∂θ W_fixed)
       = −4π A² exp(−κD)/D (κ cos θ, sin θ) + o(l_D),

exactly the leading rightward momentum and charge rates in CI1.
By contrast `E−2E₀=W+2ω²cS` at fixed initial frequency. For equal
phase its negative separation derivative is **positive** at large
D, the opposite of the measured force. It prices extra charge.

### 2. Does changing the initial rate change the measurement?

At the plane the pressure changes by `(ω_D²−ω²)|u|²/2`; its
integral is `O(exp(−κD) l_D)` by the tail bound. Charge flux
is unchanged. For fixed H the two solutions on each plane-point
backward cone differ in values and first derivatives by
`O_H(exp(−κD) f)` with f the CI1 plane profile, by the local
wave estimate on the changed initial rates. This preserves the
leading half-space rates.

Near a center the rate change is **larger** than `l_D`. One must
cancel the radial response, not neglect it. On a fixed enlarged
window of [CI2](AST-CUBIC-PAIR-CORE.md) compare four solutions:
with and without the distant profile, at both initial frequencies.
For smooth data on a fixed finite cone the mixed difference in
fields and first derivatives is `O_{R,H}(|ω_D−ω| l_D)`. Indeed
interpolate the distant amplitude from zero to one and the rate
between the two values. The two first variations solve linear
waves with bounded potential, of sizes `O_{R,H}(l_D)` and
`O_{R,H}(1)` per unit parameter. The mixed equation has initial
rate of size `O_{R,H}(l_D)` and source bounded by their product
times a bounded second derivative of the polynomial. These bounds
also follow in high spatial Sobolev norms by cutting off outside
the enlarged cone and continuous dependence around the smooth
isolated solution. They pass to stress and current by the product
rule. Either isolated evolution is radial, so its center numerator
and derivatives vanish identically. The changed isolated denominator
and its first two derivatives differ by `O_{R,H}(|ω_D−ω|)` only.
Thus CI2's acceleration limit survives the adjustment. For local
charge a radial breathing wave can carry current through a finite
window; the same cancellation applies to **excess over the matched
isolated control**, not necessarily to raw window charge at later
times.

### 3. A falsifier at quadrature

At `c=0` there is no frequency adjustment, but

    W_fixed=−(g/2)∫L²F²+(λ/2)∫(L⁴F²+L²F⁴).

Here `∫L²F² ~ (2π A⁴/κ) exp(−2κD) log(D)/D²`.
In the same two-focus formula replace B by `b(r)=B(r)²/r`
and κ in the outer exponential by 2κ. The inner convolution on
the indicated interval is

    2/(D+z) ∫_{z/2}^{D+z/2} b(r) B(D+z−r)² dr
      = [2A⁴ log D+O_z(1)]/(D+z).

The identity uses reflection and `r+s=D+z`; the logarithm comes
from the `A²/r` tail. The integral before the prefactor is bounded
by `C log(2+D)` uniformly in z. Its D derivative is bounded by
the endpoint and `‖(B²)′‖₁‖b‖∞`, so the leading derivative of
the full overlap is −2κ times itself. The sixth-order overlaps
and their derivatives are `O(exp(−2κD)/D²)`: on the side nearer
the fourth-power center bound the other squared tail by
`C exp(−2κD) exp(2κr)/D²` against the fourth power; on the
opposite side that fourth power supplies an extra exponential
relative to the squared overlap.

Thus `−∂D W_fixed` at quadrature is **inward**, while CI1 gives
an **outward** initial plane pressure of smaller order. The
preparation family is not an invariant two-body manifold. Energy
gradients along it correctly predict the first harmonic but fail
as an exact force law. No discrepancy with conservation follows:
changing D between preparations is not time evolution of the
overlapping fields. Analytic result after `3715c38`.
