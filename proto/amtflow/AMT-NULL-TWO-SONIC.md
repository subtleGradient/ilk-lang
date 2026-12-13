# Can a finite-work two-clock texture translate at sound speed?

## Freeze AT238

At the sonic endpoint of [AT237](AMT-NULL-TWO-RESIDENCE.md)
test exact rigid translation in [AT229](AMT-NULL-TWO-CONE.md)
for weak pointwise fields with arbitrary total finite
work. Use constrained Maxwell response and longitudinal
stress, including the nonlinear wedge. Require tail
control without compact support or symmetry. Check
whether the obstruction extends to nearby drift speeds
and identify where subtraction changes the argument.
Analytic comparison only.

## Result · no weak rigid translator through the sound threshold

For the original emitting action and any fixed
`1/√3<v_*<1`, sufficiently small pointwise state
(depending on v_*) excludes every nonzero smooth
finite-work rigid profile with `0≤v≤v_*`. This is
uniform **through** the acoustic degeneracy. The
proof does not need an exterior of exact rest.

### 1. Eliminate the independent light response in an estimate

Use [AT236 variables](AMT-NULL-TWO-VIRIAL.md#1-subtract-before-taking-the-moment)
in the bath. All state entries depend on `x−vt e₁`.
Write `g_i=(l_i,t_i)` separating longitudinal and
transverse gradients, with `l=(l₁,l₂)` and `t=(t₁,t₂)`.
Compatibility makes `a_i=−v l_i` since a spatially
constant error is not L². Write `G=(E,b)` in slot
notation, `F=G−hK`, and `d=sup |X|` small.

At spatial Fourier direction n the rigid curl and
constraint equations for `(D,b)` at nonzero frequency
are the free Maxwell symbol at speed `v n₁` forced
by the curls of `E−D,H−b` after division by frequency.
Both unknowns are transverse. The real symmetric
free symbol there has eigenvalues ±1, so Plancherel
gives

    ‖(D,b)‖₂ ≤ (1−v_*)⁻¹ ‖(E−D,H−b)‖₂.

No zero-frequency mass is possible for L² data.
The efforts on the right are derivatives of N and
bounded in norm by `C|F|³` by Taylor on the chart.
Write `J=l₂−l₁`. For t zero K has only the 01
component J, exactly, since the v terms cancel.
In general `|K|≤|J|+C|t|`. Consequently, with

    B=∫ (|t|²+h⁴ J⁴),

we have `‖G‖₂≤C_* d (‖G‖₂+B^(1/2))` by bounding
the cubes of G,t by their first powers times `O(d²)`
and that of hJ by `O(d)|hJ|²`. For `C_* d≤1/2`
this yields `‖G‖₂≤2 C_* d B^(1/2)`. The Fourier
inverse is an estimate on a putative exact traveling
history, not an instantaneous projection for evolution.

### 2. Two exact zero integrals

Let L denote the subtracted density ℓ evaluated at
`a_i=−v l_i`. Partial derivatives in l,t hold G
fixed. From [the translation law](AMT-NULL-TWO-VIRIAL.md)
the rigid spatial flux `T_k1−v δ_k1 m₁` is solenoidal.
It is integrable, so its first component integrates
to zero (test with the first coordinate times an
expanding cutoff, bounding the error by the annular
L¹ tail). Explicitly

    0=∫ [L−l·L_l + b·H−b₁H₁−D₁E₁+v(D×b)₁].

Both scalar fluxes `(L_li,L_ti)` are solenoidal too
by their shift equations. They are L² and orthogonal
to the L² gradients, so

    0=∫ [l·L_l+t·L_t].

This uses no boundary values of the potentials.
The gauge terms outside L in the first integral
cost at most `C_* d² B` by §1 and Cauchy–Schwarz,
as does the Maxwell square inside L.

### 3. Keep the exact longitudinal degeneracy

Put `Δ=1−3v²`, `A_i=1+2v l_i`. The subtracted
matched pressure per clock is exactly

    (A_i−√(A_i²+2Δ l_i²+2|t_i|²))/2
      = −(Δ l_i²+|t_i|²)/(A_i+√(A_i²+2Δ l_i²+2|t_i|²)).

Thus the leading term is `−(Δ l_i²+|t_i|²)/2`
with error bounded by `C d (|Δ| l_i²+|t_i|²)`
also after either radial derivative `l·∂l,t·∂t`.
Indeed the inverse denominator differs from 1/2
by at most its bounded first derivative times d,
and its radial derivatives obey the same estimate.
An unrestricted cubic error in l would not suffice.

For N the three expressions `N,l·N_l,t·N_t`
have leading values `U,4U,0` where `U=h⁴ J⁴/4`,
with **integrated absolute errors** at most `C_* d B`.
To see this, separate `N=I(F)²+J_F²+O(|F|⁶)`
where `J_F` is the pseudoscalar invariant. In the
quartic polynomial use the longitudinal field
`F₀=−h J dx⁰∧dx¹`. The difference `F−F₀` and
its two radial derivatives are bounded by
`C(|G|+|t|)`; `l·∂l F₀=F₀`. Thus all errors
from that polynomial are bounded by

    C (|G|+|t|)(|hJ|+|G|+|t|)³.

The mixed term with `|hJ|³` integrates to at most
`C d (‖G‖₂+‖t‖₂) ‖h²J²‖₂`; pure fourth powers
of G,t cost `O(d² B)`. The denominator correction
and its radial derivatives cost at most a constant
times the sixth power of the same sum by smoothness
of the clock axis and the quadratic W. This proves
the claimed uniform control including J zero.

### 4. Use the sign on each side

For Δ nonpositive use just the first zero integral.
Its leading integrand is

    Δ |l|²/2−|t|²/2−3U.

For Δ positive add **five eighths** of the second
zero integral. The leading integrand becomes

    −Δ |l|²/8−9|t|²/8−U/2.

In both cases it is bounded above by
`−(|Δ||l|²+|t|²+h⁴ J⁴)/8`. The combined integrated
error is bounded by `C′_* d (|Δ| ‖l‖₂²+B)` by
§§1–3. Choose `C′_* d<1/8`, with constants from
the fixed regular chart and speed gap to light,
not a gap to sound. Hence t vanishes and G vanishes.
Even at Δ zero every l_i must then vanish: a
curl-free gradient purely longitudinal is independent
of the transverse coordinates and cannot be nonzero
in L². This also eliminates the common acoustic plane
mode that survives without the finite-work requirement.

The [AT235 subtraction](AMT-NULL-TWO-SUBTRACTION.md)
cancels exactly U at leading order; the strict
quartic estimate used to absorb errors is lost.
This proof alone does not decide that variant at
sound speed. Neither does it rule out deforming
sonic cores, arbitrarily near-light drift at fixed
amplitude or strong states. The speed is relative
to the exterior clock pair, with both gradients
and fields carried under joint boosts. Analytic
deduction after `0d6eb19`.
