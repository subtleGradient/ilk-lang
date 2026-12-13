# Independent audit of light-ray recurrence (AT245)

## Freeze

Target: [AT245](AMT-NULL-TWO-LIGHT-ORBIT.md), working-tree blob
`241ece2f3f458de6988788272df3e8cf262e9f61`. Rebuild the relative
current and its null kernel for both actions from
[AT236](AMT-NULL-TWO-VIRIAL.md) and [AT243](AMT-NULL-TWO-LIGHT.md).
Check the moving slab sign, cone persistence and time selection.
Test the localized constraints, frequency axes, cutoff leakage and
order of limits; distinguish necessary tail failure from continuous
residence. Require uniform estimates without extra moments, scattering
or transverse regularity. Analytic candidate audit on bath slices only.

## Result · pass for both weak actions

The fixed-radius detector empties under the stated longitudinal
tail condition on **b of G**. Repeated returns force a nonvanishing
tail along selected late slices, not necessarily at every late time.
Assume the global smooth, constrained, uniformly small histories
with locally bounded finite work of AT236. The current below uses
the [improved clock variables](AMT-NULL-TWO-ESCAPE.md#1-canonical-chart-and-nonlinear-estimates);
local work comparisons transfer by quadratic equivalence, not by
discarding a divergence inside the detector.

### Current and degeneracy

Differentiating `e=Σ a_i π_i+E·D−ℓ` leaves
`Σ(a_i ∂tπ_i−j_i·∇a_i)+E·∂tD+H·∂tb`. The curls give
`−E·curl H+H·curl E=div(E×H)`. Hence the operator taking
an action term to its deficit is

    L_n = [Σ a_i(∂ai−n·∂gi) + E·∂E − (n×E)·∂b − 1] ℓ.

The gauge quadratic gives `r²/2` since the cross term is
`+n·(E×b)`. For each clock, `2|a n·g|≤(3a²+|g|²)/√3`.
The pure-clock remainder costs `O(d s²)` including differentiation
with the prefactors above; the optional quartic costs `O(d² s²)`.

For an independent check of the overlap, take the derivative part
of this operator as a variation δ. Then `δG=G+(0,−b−n×E)`
with correction of norm at most r, and the clock variation has
norm at most `√2 s`. Since the wedge K vanishes at rest and has
bounded derivative, `δF=F+O(r+s)` without using rigid transport.
For either quadratic invariant Q, comparison to `(n×b,b_T)` gives
`Q(F)=O(d(r+s))`, hence `δQ=2Q+O(d(r+s))`. The reciprocal
denominator and its variation are bounded on the weak chart.
Thus `(δ−1)N=O(d²(r+s)²)`; ordinary G differentiation likewise
gives `D−E=O(d²(r+s))`. Absorbing the factor two from squaring
the sum into C yields exactly the proposed k. At `r=s=0` all
corrections vanish, so the transverse null kernel is exact.

### Slab and backward cone

For the ramp w, `d∫we/dt=∫w′(n·f−e)`. The spatial cutoff error
over `[0,T]` is `O(A T 𝓔/ρ)` at cutoff radius ρ since testing
all n gives `|f|≤e`. Remove the cutoff at finite T, approximate
the ramp with bounded slopes (the faces have zero volume), then
send T to infinity. The available drop is at most `2A 𝓔`.

For a return at time t, fix the final center and use radius
`R+t−τ` at earlier time τ. Its work derivative in τ is
`−∫boundary(e+f·ν)≤0`. Recentering at `τn` costs another
`t−τ` in radius. Thus on the preceding unit interval the moving
ball of radius `R+2` retains at least the return work. The slab
integral on each such interval tends to zero by integrability,
even for overlapping intervals. Select one slice per interval
with slab norm `ε_j=‖(s,r)‖₂→0`.

### Direct frequency estimate

Translate these slices as in AT245. Put `U=χ b_T`, `V=D−n×b_T`
and choose `0≤χ≤1`. In the transverse plane let J denote rotation
by `n×`. The two divergences are

    div_T U    = −∂₁(χ b₁)+χ′ b₁,
    div_T(J U) = −div(χ V)+χ′ V₁.

Both have H⁻¹ norm at most `Cχ ε_j`. For complex Fourier
coefficients the sum of squared symbols is exactly
`|η|² |Û|²` by orthogonality. Neither constraint alone suffices.

In fact let `M=sup_t ‖b(t)‖₂`, `P_{>K}` the longitudinal
high-pass and `B_L` the ball of radius `L=R+2`. For fixed K, μ
positive, splitting into the three regions of AT245 gives

    ‖U‖_{L²(B_L)} ≤ ‖P_{>K/2} b_T‖₂
      + C M ∫_{|λ|>K/2} |χ̂(λ)| dλ
      + Cχ ε_j √(1+K²+μ²)/μ + C L μ M.

Indeed multiplication of high input by χ is contractive before
output projection. Low input reaching high output requires the
displayed convolution tail by Young's inequality. The middle
estimate uses the minimum symbol weight on the bounded longitudinal
band away from the transverse origin. The last term uses the square
root of the transverse frequency disk area and of the spatial disk
area, then integrates in the longitudinal coordinate.

Positive return work and `e≤C(|b_T|²+r²+s²)` give a fixed positive
lower bound for the left side eventually. Take liminf in j at
fixed K, μ, then send μ to zero. For every sufficiently large K
the first term therefore has liminf bounded below by the same
positive constant, since the cutoff tail vanishes. This contradicts
uniform longitudinal tightness. Translations commute with the
projections, whose strong convergence to zero is uniform on compact
sets by finite nets. A uniform positive-order Sobolev bound also
suffices by the Fourier weight. No rate of escape, production of a
cascade, or physical admission follows.
