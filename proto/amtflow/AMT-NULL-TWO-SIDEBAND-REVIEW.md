# AT251 · independent longitudinal Floquet audit

## Freeze

Target: [AT251](AMT-NULL-TWO-SIDEBAND.md), working blob
`3b11df1757ae717b6017425bbc6391d52b96e817` (draft visible before
freeze). Reconstruct from [AT250](AMT-NULL-TWO-LOCK.md) in the bath
frame. Check the signed exchange, both frequency conventions and mass
units. Project the first-order equations directly, retaining **both**
acoustic constants and all periodic complements. Require simple roots
with controlled errors on compact nondegenerate intervals and account
for the other longitudinal multipliers. Controls: suppress common
feedback; check the homogeneous limit separately. Reject a sign or
scale mismatch, missing solvability condition or uncontrolled division.

Analytic comparison only under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No physical run, full
material admission, front-speed inference or nonlinear survival claim.

## Verdict · pass on the stated open band

The mean charge perturbation contributes **−2** to the cosine
coefficient, overcoming **+7/6** from hardening. The growing pair
and the acoustic pair exhaust the four longitudinal multipliers.
The calculation below uses a rotating first-order pair rather than
eliminating the relative potential.

### Normalization and exchange

Multiply bath coordinates and potentials by m. Rates and momenta
stay fixed; write `q=k/m=AK` and `ν=λ/m`. With χ first, the
lock gives opposite momentum sources `∓3(χ−φ)/2` in these units:
their sum vanishes and their power cancels the derivative of
`3(χ−φ)²/4`. The [zero-displacement action](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics)
has no quadratic wedge contribution at zero gradients. Its pressure
gives spatial stiffness `S=2P′=π/a=√((1+2π²)/3)` and inverse
temporal inertia `T=da/dπ=√3/(1+2π²)^(3/2)`. Thus near π one,

    T(1+d)=1/3−2d/3+7d²/9+O(d³),    S(1+d)=1+2d/3+O(d²).

For half-sum momentum b and half-difference j the exact uniform
equation is `j_tt=−3[a(b+j)−a(b−j)]/2`. For `b−1=O(A²)` this gives
linear stiffness `1−2(b−1)+O(A⁴)` and cubic coefficient `7/9+O(A²)`
on the left. The fundamental of `cos³` gives
`ω=1−(b−1)+7A²/24+O(A⁴)` for peak j equal to A. Averaging a gives
`1+(b−1)/3−A²/6+O(A⁴)`, hence shift `−5A²/24` at unit mean rate.
Analyticity follows by scaling j by A in the ODE and continuing its
transverse first zero near a quarter period; reflection gives the
full period. Use b one below.

### Direct projection

Use AT251's `U,B,Z,J`, set `v=−3Z`, `D=ω∂θ+ν`, and write ±
subscripts for half-sum and half-difference evaluated at `1±j`.
The pressure flux contributes `−q²S` times each potential. Thus

    D U = T₊ B + T₋ J,           D B = −q²(S₊ U − S₋ v/3),
    D J = v + q²(S₊ v/3 − S₋ U), D v = −3(T₊ J + T₋ B).

Put `c=cos θ, s=sin θ`. The columns `(c,−s),(s,c)` form an
orthogonal matrix R. Set `(J,v)ᵀ=R w`, `C=RᵀR′`. Then exactly

    D w = (1−ω) C w + Rᵀ ( q²(S₊ v/3 − S₋ U),
                            (1−3T₊) J − 3T₋ B )ᵀ.

For `ν=A²σ` use `U=A u, B=A β`. At zero, w is constant `(x,y)`,
β constant, and `u′=β/3−2cJ/3`. Periodicity requires `β=x`,
with `u−⟨u⟩=−x sin(2θ)/6+y cos(2θ)/6`. Divide the β mean by
`A²` **before** setting A zero:

    σ x + K²(⟨u⟩−y/9)=0.

Here `⟨cv⟩=y/2`. This fixes the last constant, with no constraint
on x,y for nonzero K. The w mean divided by `A²` gives

    σ (x,y)ᵀ = −(7/24) C (x,y)ᵀ
                + ⟨Rᵀ (K² v/3, −7c² J/3 + 2c x)ᵀ⟩
              = (K² y/6, (5/12−K²/6)x)ᵀ.

Indeed `⟨c⁴⟩=3/8`, `⟨s²c²⟩=1/8`. Suppressing B feedback deletes
`+x` in the second component, giving `−(7/12+K²/6)x`, hence no
real growth on this scale. This control violates the common response.

Writing `p=K²/3`, the actual result is

    λ = m A² [ ±√(p(5/6−p))/2 + O(A²) ].

Thus `0<K²<5/2` gives growth, with leading maximum `5mA²/24`
at `K²=5/4`. Above the edge the leading pair is imaginary.

### Completeness and control of the limit

For the acoustic scale instead put `ν=Aρ, B=A β`, leaving U and w
unscaled. At zero all four unknowns are constant. Divide all four
means by A. The limiting rows are

    ρ U = (β−x)/3,    ρ β = −K² U,    ρ (x,y) = (0,0).

The nonzero roots are simple: `λ=m A [±i K/√3+O(A)]` for positive K.
These and the two slow roots give distinct multipliers
`exp(2πν/ω)` for sufficiently small positive A away from degeneracies.
No other longitudinal multiplier fits in the four-dimensional system.

For both reductions first solve every zero-mean row for the
oscillatory parts at fixed means. At zero the derivative on those
parts is invertible (periodic `H¹→L²`, inverse Fourier factors
`1/(in)` for `n≠0`); on the slow scale solve w and β before u.
All coefficients are analytic in A, even in A on the slow scale.
The inverse therefore persists in operator norm. The mean divisions
above are exact analytic cancellations; the slow common means then
eliminate `⟨β⟩,⟨u⟩` with nonzero pivots `1/3,K²` in magnitude.
Simple determinant roots continue analytically, and real simple
roots stay real. On any compact positive K interval excluding the
edge, each dimensional error is bounded by `m A⁴ sup|∂σ/∂(A²)|`
or `m A² sup|∂ρ/∂A|` respectively over smaller closed continuation
charts. These are asymptotic bounds, not numerical amplitude cutoffs.

At K zero, B is conserved, the fixed-B relative variational block
has a periodic phase derivative and determinant-one monodromy,
and U integrates the rates. Triangularity therefore gives four unit
multipliers, allowing secular drift. Neither this limit nor the
band edge licenses a uniform simple-root estimate. The result concerns
temporal growth on an extended orbit in the specified bath; the
background and observer must transform together.
