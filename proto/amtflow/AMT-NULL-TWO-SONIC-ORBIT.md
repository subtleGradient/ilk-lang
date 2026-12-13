# Can a deforming weak texture recur at sound speed?

## Freeze AT244

For [AT229](AMT-NULL-TWO-CONE.md) test compactness
modulo translation at sound speed without assuming
a stationary profile or zero total momentum. Use
the time-dependent [AT236 currents](AMT-NULL-TWO-VIRIAL.md)
including energy flux. Seek a coercive averaged
identity resolving the degenerate acoustic direction
and the sign of the nonlinear overlap, or record
the obstruction. Require control of spatial tails
and a distinction between tightness and compactness
in the energy norm. Analytic only.

## Result · a diffraction cost, not unconditional sonic exclusion

At sonic drift a time-dependent orbit localized in a
fixed radius must pay a minimum spatial frequency
cost growing as the inverse pointwise amplitude.
This rules out a uniformly resolved weak family at
fixed size. The direct positive virial argument fails
even for arbitrarily weak states. In particular the
[rigid theorem](AMT-NULL-TWO-SONIC.md) cannot simply
be averaged over a period.

### 1. What averages to zero

Use the bath chart and [AT236 notation](AMT-NULL-TWO-VIRIAL.md).
Take `y(t)=ct n`, `c=1/√3`, `n=e₁`. Assume smooth
finite positive work, `|X|≤d` in the original weak
chart and uniform tightness of e about y: the supremum
in time of exterior work goes to zero at large radii.
Write `⟨f⟩_T=T⁻¹∫₀ᵀ∫ f dx dt`. Then

    ⟨Z−c m₁⟩_T → 0,     ⟨e−flux₁/c⟩_T → 0.

For the first use the cutoff identity in AT236
before taking its lower bound. For the second use
`(x₁−ct)χ e` and the exact relative energy flux.
Both endpoint errors are at most `C R 𝓔/T` at
fixed aperture R. The annular errors after averaging
are bounded by a constant times the square root of
the product of total and maximal exterior work.
Send T to infinity first, then R. The same argument
works separately for the axial momentum moment,
transverse trace and the scalar potential correction.
No stationary reduction of the curl equations applies.

### 2. Why the sign fails, and how much can survive

Write `g_i=(l_i,t_i)`, `b_i^s=a_i+c l_i` for the
comoving derivatives (not magnetic entries), and
`Y=(b^s,t,E,b)` in G variables. The quadratic part is

    (Z−c m₁)₂ = (3|b^s|²+|t|²)/2 + W_G+c(E×b)₁
                ≥ k |Y|²,         k=(1−c)/2.

At `Y=0` the individual subtracted pressures vanish
exactly along the straight outgoing lines: their
square roots are `1+2c l_i` and `j_i¹=c π_i`.
Their corrected trace minus c times momentum vanishes
there as well. But the nonlinear overlap at this state
has leading value `U=h⁴(l₂−l₁)⁴/4`. In the comoving
variables its longitudinal scaling derivative is
`4U` to leading order. More explicitly the axial
momentum integral's density `T₁₁−c m₁` receives
`U−4U=−3U`, the transverse trace minus the scalar
correction receives `2U−4U=−2U`, and the relative
energy combination `e−flux₁/c` receives `+3U`:
here `a_i=−c l_i` makes its clock part
`Σ l_i(j_i¹−cπ_i)−ℓ`. Gauge products in those
expressions vanish for G zero. Errors are `O(|l|⁵)`
by smoothness. As the [independent review](AMT-NULL-TWO-SONIC-ORBIT-REVIEW.md)
found, the original `−3U` energy sign in `6a3d2fe`
was wrong: the displayed contraction gives `4U−U`.
Adding λ times this energy combination needs `λ≥5/3`
to avoid negativity at leading order. But on pure
outgoing Maxwell data the quadratic coefficient per
unit field energy becomes `1−c+λ(1−1/c)`, negative
for `λ>c`. Thus the combined positivity test still fails.
These are tests of a pointwise estimate, not claims
that constant states are finite-work orbits.

Nevertheless for `H=Z−c m₁` choose a chart constant
M bounding the following Taylor errors:

    |H(l,0)|≤M |l|⁴,   |H_Y(l,0)|≤M |l|²,
    ‖H_YY(l,Y)−H_YY(0,0)‖≤M d.

Such bounds follow from the preceding cancellation
and the absent mixed quadratic term, using suprema
of derivatives through fourth order. Take `Md≤k/2`.
Taylor and Young give

    H ≥ k |Y|²/2 − (M+M²/k)|l|⁴.

Hence with `C=2(M+M²/k)/k`,

    ⟨|Y|²⟩_T ≤ C d² ⟨|l|²⟩_T + o(1).

Only a thin nearly longitudinal acoustic pattern can
therefore recur. This uses no smallness of derivatives.

### 3. Localization forces fine structure

Write `e≤K(|l|²+|Y|²)` and `e≥(|l|²+|Y|²)/K`
on the fixed chart. Take `C d²≤1`. Then
`liminf ⟨|l|²⟩_T≥𝓔/(2K)`. Choose a fixed smooth
unit-ball cutoff χ supported in the doubled ball
and rescale to radius R about y. Let
`z=x−y`, `z_T` its transverse part. Spatial gradient
compatibility gives the exact slice identity

    ∫ div_T(χ z_T)|l|²
        = −2∫ χ Σ l_i z_T·∂₁ t_i
        =  2∫ Σ ∂₁(χ l_i) z_T·t_i.

Put `A=2+2‖∇χ_unit‖∞`, choosing `0≤χ≤1`.
The left side is at least `2∫|l|²−(2+A)K L_R`
with L_R exterior work. By tightness fix R with
`(2+A)K sup L_R≤𝓔/(2K)`. The time-averaged
left side has liminf at least `𝓔/(2K)`. The
absolute averaged right side is at most

    4 (R ⟨|∂₁l|²⟩_T^(1/2)
         + ‖∇χ_unit‖∞ ⟨|l|²⟩_T^(1/2)) ⟨|t|²⟩_T^(1/2).

Using §2 and `⟨|l|²⟩_T≤K𝓔` gives the necessary
condition

    R liminf (⟨|∂₁l|²⟩_T/𝓔)^(1/2)
      ≥ 1/(8 K √(C K) d) − ‖∇χ_unit‖∞ √K.

An infinite derivative cost satisfies this trivially.
For a periodic translated state this is an ordinary
period average. Tightness alone does not bound it;
even precompactness in the translated L² state norm
does not give an H¹ bound. Thus the unbounded
frequency regime and deformations meeting this price
remain open. This comparison uses the same bath,
trajectory and simultaneous spatial derivatives under
joint boosts. Analytic deduction after `38e5e09`.
