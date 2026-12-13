# Is a linear gap necessary to avoid uniform exhaustion?

## Freeze AT133

Generalize the [AT132](AMT-ROTATION-GAPLESS.md) homogeneous
test to convex kinetic energies without a homogeneous
rotation potential. Seek a time bound independent of clock
shape and state the required convexity domain. Compare a
quartic restoring potential on the full-gradient control,
including exact weak uniform recurrence, frequency scaling,
local front bound, and costs to the source reading. No
inference from a uniform return to particles. Analytic only.

## Result · restoring work matters, a linear frequency gap is optional

With no rotation potential and convex kinetic energy along
the momentum segment, the PP velocity budget alone bounds
the lifetime of the uniform canonical branch. A positive
quartic term removes that obstruction without changing the
cold linear spectrum. Its uniform oscillation frequency
tends to zero with amplitude.

### 1. A clock-independent bound

Consider translation- and rotation-invariant autonomous
canonical dynamics for r,d alone on spatially constant
data. No derivative terms contribute to the homogeneous
Hamiltonian h. Assume `h(r,0)=0` for all relevant r after
one constant energy subtraction. Release `r=0,d=δ e`
with unit e, δ positive and conserved energy density E
strictly positive. By the stabilizer of e and uniqueness
the solution is `r=R e,d=u e`. At each reached R require
convexity of `s↦h(R e,s e)` **on the whole segment from
zero to u**, not merely a positive Hessian at u.

Then u stays positive by energy conservation. The tangent
line inequality gives

    u R′=u ∂u h ≥ h(R e,u e)−h(R e,0)=E.

If the two velocity costs fit at all, `R²+u²≤1/a`,
even with extra nonnegative loads. Integrating as R
increases gives the upper time bound

    t ≤ E⁻¹ ∫₀^R √(1/a−s²) ds ≤ π/(4aE).

Reaching the final radius itself would require zero u.
Consequently a regular uniform branch cannot last forever
under these assumptions. This proves neither that q must
reach zero nor that a particular speed becomes imaginary.
It also applies to a compact plateau large enough to
contain the backward light cone of the test if unique
causal continuation is required, as in [AT132](AMT-ROTATION-GAPLESS.md#3-exhaustion-with-no-spatial-gradients).
Energy transfer to another homogeneous variable or a
nonconstant `h(r,0)` changes the inequality.

### 2. A gapless restoring control (OURS)

Use the full-gradient [AT132 law](AMT-ROTATION-GAPLESS.md)
with the sole addition `V=κ|r|⁴/4`, κ positive. The new
term in `d_t` is `−κ|r|²r`. The energy flux is unchanged,
the translation stress acquires `−V I` and the extra torque
vanishes. The principal Hessian is unchanged, so on
`m=1−a|r|²>6aZ` the complete symmetric front bound is
still `g=m−2aZ≤q≤1`. The cold spectrum remains
`ω²=|k|²` for all three polarizations. κ is an additional
constitutive choice, not a measured constant.

On the collinear homogeneous release the energy becomes

    E=m u²/2−a u⁴/4+κ R⁴/4,      R′=(m−a u²)u,
    u′=a R u²−κ R³.

Let `R_*=(4E/κ)^(1/4)`, `η=aR_*²`, `ξ=4aE`.
Take δ on the cold connected branch and small enough that
`η≤1/4`, `ξ≤1/8`. For `|R|≤R_*` write

    K=E−κ R⁴/4,       g=√(m²−4aK),
    u²=4K/(m+g).

Here `g²≥7/16` and `m−3a u²=3g−2m` is positive:
`g²/m²≥1−(1/8)/(3/4)²=7/9`. The whole orbit therefore
lies strictly inside the regular region. At the turning
points `u=0`, `u′=−κ R³≠0`. The two signs of u join
smoothly, giving an exact periodic orbit with period

    T=4 ∫₀^R_* √(m+g)/(2g√K) dR.

Only integrable inverse square-root endpoint singularities
occur. For `I=∫₀¹(1−s⁴)^(−1/2) ds` put
`T₀=4 I (κ E)^(−1/4)`. The integrand relative to that
obtained by setting m and g to one is `√((m+g)/2)/g`.
Since `g≤m≤1`, this gives the explicit bound

    1 ≤ T/T₀ ≤ [(1−η)²−ξ]^(−1/2).

Thus the angular frequency tends to zero as `E^(1/4)`
at fixed κ. This is amplitude-dependent recurrence with
no frequency selection independent of the initial data.
The times are proper bath times in the dimensionless
convention; boosts carry the oscillator and observer together.

### 3. Remaining tests

The potential is not the printed quadratic rotation energy.
The modified induction, independent primitive information
and lack of general transversality remain. In particular for
the [AT132 leakage patch](AMT-ROTATION-GAPLESS.md#2-exchange-and-propagation)
the new divergence contribution is `−κu ∂x(f²)`; choosing
`f=0` with `f′ f″≠0` at the detector retains the original
failure. An infinite homogeneous return costs infinite
total energy on three-space. No conclusion about stability
to spatial perturbations, localized periodic solutions or
mechanical launch follows. Analytic deduction after `0f756f3`.
