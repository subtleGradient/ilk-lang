# Independent audit of AT169

## Analytic freeze

Target: [AT169](AMT-REACTION-COMPRESSION.md), working blob
`0c463dfe0cbce28bd93524479f99d398d3946e3e`. Exact release identities
in the prescribed bath; no physical admission or simulation.

1. Reconstruct the co-moving scalar jet and count work through fourth
   order, including nonlinear storage. Isolate the sign on compact data.
2. Eliminate the separated speeds directly and compare the mixing term
   with the prepared tangent. Test repeated speeds, nonsymmetric blocks
   and a merely continuous symmetrizer.
3. Test resonance before division, both amplitude signs and both light
   endpoints. Identify what fails for restricted data or other sources.

## Verdict

**Pass under the stated preparation and work assumptions.** The same
effective coefficients must satisfy `μC+νA=0` and
`μC+νA ≥ (μ/3+ν)/a > 0`. The prepared direction tests a quadratic
form; its speed need not be an individual characteristic.

### Which gap matters?

Write `P=P₀+δP₁+δ²P₂+O(δ³)` along the release, and split into the
entire cold `+1` space E and its complement D. For any fixed `x,y` in E,

    xᵀ H(P−I)y = δ xᵀ H₀P₁y + o(|δ|).

The left form is symmetric, and on the diagonal bounded above by
`O(δ²)` for either sign. Thus its linear coefficient vanishes by
polarization. Cold symmetry makes H₀ block diagonal across E and D,
so `P₁,EE=0` even for repeated roots. For `e=(h,0,0)` the scalar
entries of `P₁e` are `−d s` by differentiation in p at fixed s.
Taking nonzero s therefore kills d on every `Λ=+1` row. A `−1`
row has gap **two** for this test; the same conclusion about its
outgoing forcing does not follow from resonance.

### Independent elimination and sign check

Set `L=I−P₀,DD`. To cancel the D residual of `P−I` at order δ,
the correction to e must be `δt` with

    t = L⁻¹ P₁,DE e,
    (P−I)(e+δt)|E = δ²(P₂,EE + P₁,ED L⁻¹ P₁,DE)e + O(δ³).

Here t lives in D. The incoming entries vanish by half-turn symmetry;
the remaining entries are `−d_i s/(1−Λ_ii)`. This is exactly the
derivative of the compact preparation with zero exterior value. In
particular a two-block speed matrix with diagonal `1+δ²b, λ` and
off-diagonals `δr, δk` gives shift `b+rk/(1−λ)` by its determinant.
Dropping the tilt misses the product. No transpose relation between
the two off-diagonal blocks was used.

For `G=F(Y,Y′p)+Y′p`, the scalar quadratic residual is
`[(I−Λ)Z′+ds]p=0`; the transverse one vanishes by symmetry.
Since `Y′/δ=e+δt`, differentiation in p gives the **negative** of
the displayed E correction at cubic order in G. The full residual
of `I−P` on this tangent is already `O(δ²)`, so replacing H by H₀
in its pairing costs `o(δ²)`. Rotations make `H₀e` proportional to e
even with resonant scalars. The upper cone bound thus gives

    ∂p(h·G₃,out) = A s² + 2B s p + 3C p² ≥ (s²+p²)/a.

Compact cutoffs of affine profiles realize both axes. The assumed
cone coefficient matters: for longitudinal drift β the exact speed
change is `β(1−q²)/(1+βq)`, fourth order for `β=O(δ²)` and
`q=1−O(δ²)`. This checks the drift argument, not a load law.

### Work on the same release

Subtracting translation pairs the **whole** work variation with G.
For example, `∫z_i|u_x|²` has scalar variation `δ²p²`; its apparent
quartic contribution from the pressure is canceled by the relative
transport `(1−Λ_ii)δ²Z_i′p`. All scalar variations start at second
order by stationarity and rotations. At first order the incoming
variation vanishes by the [opposite-translation test](AMT-REACTION-BIDIRECTIONAL.md#3-why-the-other-modes-cannot-pay-at-this-order).
Thus only `∫(μs−νp_x)(j s³+A s²p+B s p²+C p³)` remains at fourth order.

Subtract its value on the reflected profile and halve. The j and B
terms cancel; `s³p` and `p_x p³` integrate to zero. Integration by
parts gives `−∫s²p p_x=∫s p³`, leaving `(μC+νA)∫s p³`. A unit tent
rising with slope 1 and falling with slope −2 gives `1/2−2=−3/2`;
compact mollification preserves a nonzero integral by bounded slopes
and almost-everywhere convergence. Fix the smooth profile before
taking δ small. This proves the contradiction without a wavelength
limit or a persistent simple wave.

The gap inverse is only for fixed separated speeds. A constraint
such as zero integral of a forced slow entry can forbid the entire
nontrivial preparation since `∫s²>0`. A `p²` source cannot be
canceled for all jets by `Z′(s)p`. Neither exception supplies a
conserving causal law; both remove a premise of this test.
