# Independent audit of sonic recurrence (AT244)

## Freeze

Target: [AT244](AMT-NULL-TWO-SONIC-ORBIT.md), working-tree blob
`a78280384b38d86e34db24ca8261b5be5463bdd7`. Analytic check of
the candidate in the simultaneous bath chart only; no physical
admission or run. Reconstruct both moving moments from the
[currents](AMT-NULL-TWO-VIRIAL.md), including potential tails.
Test the acoustic kernel with equal and unequal slopes, tracking
the signed axial, corrected transverse and energy terms separately.
Check the transverse eigenvalue, Taylor remainder, localization
constants and liminf without exchanging limits. Reject any inference
requiring rigidity, a finite first moment or derivative control
from energy compactness. Use exact identities and uniform chart
bounds; flag any missing hypothesis or failed coefficient.

## Result · energy sign fails; obstruction and frequency bound pass at `d32a15e`

The sign obstruction and the stated lower bound both hold. The
frequency is an energy-normalized RMS axial derivative, not a
minimum Fourier support or a count of oscillations in the core.

### Moving moments

Write `q=Σ a_i j_i−E×H_field` and `S=Σ(a_i π_i+g_i·j_i)`
in the subtracted G chart of [AT236](AMT-NULL-TWO-VIRIAL.md).
With `z=x−ct e₁`, the moments of `z₁m₁`, `z_T·m_T−B` and
`−z₁e/c` have respective interior derivatives

    A₁=T₁₁−c m₁,    A_T=T₂₂+T₃₃−S,    Q=e−q₁/c.

Indeed each spatial weight differentiates against the flux minus
the transport velocity times the density; `∂t B=S−div J`.
Thus `A₁+A_T=Z−c m₁`. Insert a moving cutoff of radius ρ.
The weighted quadratic densities cost `O(ρ𝓔)` at endpoints.
For B use `‖ψ‖₆≲‖g‖₂` in the homogeneous representative and
`‖1_ball‖₃=O(ρ)`. On the annulus the same volume factor cancels
`1/ρ` for J and the moving cutoff times B, leaving
`O(√(𝓔 L_ρ))` since the current factor there is bounded in L²
by `O(√L_ρ)`. Other cutoff and discarded exterior terms cost
`O(L_ρ)`. Uniform tightness therefore kills all three averages
after `T→∞` then `ρ→∞`. The later frequency aperture R is fixed
independently of this limit.

### Exact kernel test

At `Y=0`, put `s_i=(1−c l_i)²−l_i²`. The
[pressure](AMT-NULL-EXCEPTIONAL.md) contributes
`(1−√(3−2s_i))/2+c l_i=0` since the positive root is
`1+2c l_i` in the chart. Differentiating along this line gives
`j_i¹−cπ_i=0` for that contribution.

For [AT229](AMT-NULL-TWO-CONE.md), `G=0` leaves
`F₀₁=−h[(1−c l₁)l₂−(1−c l₂)l₁]=−h(l₂−l₁)` alone.
The first-clock boost is parallel to this electric field, so
[its energy](AMT-NULL-CLOCK.md) is `w=h²(l₂−l₁)²/2` also
in that frame. Thus on the line the full subtracted action is
`N=w²/(1−w)` and

    S=Σ l_i(j_i¹−cπ_i)=2w dN/dw=4N+2wN/(1−w).

Gauge products vanish because their field factors are G slots,
even if their efforts do not vanish. Substitution gives

    A₁=N−S,    A_T=2N−S,    Q=S−N.

In particular the energy sign needs care: `a=−cl` gives
`a·π−Σ a_i j_i¹/c=S`, so **Q is positive**, with leading
coefficient `+3`, opposite to the `−3` printed in AT244.
The other two coefficients are `−3,−2`; all three vanish for
equal slopes. The corrected trace is still negative (`−5w²`
at leading order), but adding `λQ` with `λ>5/3` reverses
that kernel sign. It fails a separate gauge test.

### Why a positive energy multiplier still fails

Write `H=A₁+A_T`, `W_G=(|E|²+|b|²)/2`, `P=(E×b)₁`.
Completing squares with `3c²=1` gives

    H₂=(3|a+c l|²+|t|²)/2 + W_G+cP,
    Q₂=(3|a+c l|²+|t|²)/2 + W_G+P/c.

Take zero clock perturbations and `E=ε e₂, b=−ε e₃`.
Then `P=−W_G`, saturating `|P|≤W_G`. Nonnegativity of
`H₂+λQ₂` requires `1−c+λ(1−1/c)≥0`, i.e. `λ≤c`.
The unequal-slope test requires `λ≥5/3`. These incompatible
conditions rule out this pointwise repair, not other identities
or estimates using the equations. Neither test is an orbit.

### Frequency estimate without Q

The same square completion gives `H₂≥k|Y|²`, `k=(1−c)/2`.
The exact restriction above is quartic at zero, and the missing
mixed quadratic gives `H_Y(l,0)=O(|l|²)`. Take AT244's M on
a chart containing the Taylor segments (enlarge the original
ball by a fixed coordinate norm factor if necessary). For
`Md≤k/2` the integrated Hessian error costs at most `k|Y|²/4`;
`M|l|²|Y|≤k|Y|²/4+M²|l|⁴/k` gives the other quarter.
Since `|l|≤d` and the H average vanishes, writing
`L=⟨|l|²⟩_T`, `V=⟨|Y|²⟩_T` yields

    V ≤ C d² L + o(1),     C=2(M+M²/k)/k.
    𝓔 ≤ K(L+V),            L ≤ K𝓔.

Hence `liminf L≥𝓔/(2K)` for `Cd²≤1`. Put
`D=‖∇χ_unit‖∞`. The divergence `div_T(χ z_T)` is 2 inside
R and bounded in magnitude by `2+2D` elsewhere. Its integral
against `|l|²`, time averaged, is at least
`2L−(4+2D)K sup L_R`, with liminf at least `𝓔/(2K)`
for AT244's tail choice.

Integrate first transversely, replace `∇_T l_i` by `∂₁t_i`,
then integrate axially. The two minus signs give
`2∫Σ ∂₁(χ l_i) z_T·t_i`. By `|z_T|≤2R` on the support
and space-time Cauchy–Schwarz, divide the averaged bound by
𝓔 to obtain, with `f_T²=⟨|∂₁l|²⟩_T/𝓔`,

    1/(2K) − o(1) ≤ 4(R f_T + D√K) √(V/𝓔).

Along a subsequence realizing finite `liminf f_T` use
`limsup √(V/𝓔)≤d√(CK)`; infinite liminf is automatic. Thus

    R liminf f_T ≥ 1/(8K d√(CK)) − D√K.

This excludes bounded RMS cost as `d→0` with common chart and
common relative-tail radius. Tightness for each orbit need not
give that common radius. Even a compact L² set can contain
oscillations of amplitude `n⁻¹/²` and frequency n on a fixed
smooth envelope converging to zero with diverging derivative
norm. No exclusion of all deforming sonic orbits follows.
