# Independent audit of AT255 · broad near-gap cores

## Freeze

Target [AT255](AMT-NULL-TWO-LOCK-CORE.md), working-tree Git blob
`97067045d27d622fe824acc70f323b3d9d062124`. Analytic necessity test
of the [locked comparator](AMT-NULL-TWO-LOCK.md) in its bath frame;
no [physical admission](../../.tasks/task-shatter-relativity.md).

Reject or narrow the result if any check fails:

1. Account for every leading static mode and the common mean using
   only compatibility, constraints, diagonal conservation and isolation.
2. Reconstruct the resonance independently, retaining both quadratures.
   Check overlap orders, differentiated errors and the normalized
   residual in the stated norms. Compare fixed local charge.
3. Check both integral identities, boundary terms, strict detuning
   and both signs of the constrained variation.
4. Recover the work from the subtracted energy with a uniform integrated
   error. Separate profile conclusions from existence and stability.

## Decision · pass as a necessary condition

The frozen text (now `c95ae1e`) passes all four checks. The sign turns
on the **mean rate** being fixed by the exterior. The mean momentum
is free to change locally. The saddle is for the envelope functional,
not a stability verdict on a periodic orbit.

### 1. Which zero modes survive?

Work in the [G chart](AMT-NULL-TWO-ESCAPE.md#1-canonical-chart-and-nonlinear-estimates),
with mass one. Write `g_i` for the spatial gradients, `B` for magnetic
G and `q_i` for the full rates. At order one in ε the gauge efforts
are the free ones and the spatial clock currents are `−g_i`: the
overlap starts at fourth degree. The curl rows and `∂t g_i=ε∇_X q_i`
then make `D₁,B₁,g_i1` static. The difference of the gradients has
no first coefficient by `g_χ−g_φ=ε∇_X z`. Average the order-two curl
rows and diagonal continuity equation. They give zero curls for both
gauge coefficients and zero divergence for the common gradient.
Gauss, magnetic closure and gradient compatibility supply the other
halves. Each Fourier transform vanishes off zero and is in L², so all
these coefficients vanish. No small-divisor estimate at zero is needed.

Exactly, `∇_X⟨q_i−1⟩=0` by periodicity, and the deviations are in L².
Thus both averages vanish. Also `∂t b=O(ε³)` by the sum row, so
`b−⟨b⟩=O(ε³)` by integration over a bounded period.

From the [pressure](AMT-NULL-EXCEPTIONAL.md), ignoring overlap for a
moment, `π=q/√(3−2q²+2|g|²)`. Its inverse at `π=1+d` is

    q = √(1+2|g|²/3) [1+d/3−d²/3+7d³/27+O(d⁴)].

Indeed `G` is now order two by smooth inversion of `D=E_G+O(F³)`,
and so is `F=G−h p∧r` since the wedge contains a spatial gradient.
Differentiating the [overlap](AMT-NULL-TWO-CONE.md#1-action-and-accounting)
once costs at most one of four F factors. Hence omitted current and
inverse corrections are `O(ε⁶)` and the gradient factor costs `O(ε⁴)`.
The averaged sum first gives `b₁=0`, then `b=⟨j²⟩+O(ε³)`.
The difference and source rows at linear order give `J_θ=−3Z/2`,
`Z_θ=2J/3` for the first coefficients of j,z. Thus with
`J=a·(cos θ,sin θ)`, `b=ε²|a|²/2+O(ε³)` even for spatially varying phase.

### 2. Test the first-order system directly

For either `T=cos θ` or `sin θ`, put `[f,T]=2⟨fT⟩`. The spatial
current difference is `−ε∇_X z+O(ε³)` because the pressure multiplier
differs from one by order ε. Taking its divergence and differencing
the inverse rates gives

    j_t+3z/2 = ε² Δ_X z/2 + O(ε⁴),
    z_t−2j/3 = N + O(ε⁴),     N=−4bj/3+14j³/27.

Pair the first row with `2T_θ/3`, the second with T and add.
Integration by parts in θ gives

    (ω−1)(2[j,T]/3−[z,T_θ])
      = ε² Δ_X[z,T_θ]/3 + [N,T] + O(ε⁴).

For the corresponding component `a_i`, the parenthesis is
`4ε a_i/3+O(ε²)`. Since `[J³,T]=3|a|²a_i/4`, the right side divided
by ε³ is `−2Δ_X a_i/9+(−2/3+7/18)|a|²a_i+O(ε)`. Multiplying the
limiting right-minus-left residual by `3/2` yields

    −Δ_X a/3 + 2λa − (5/12)|a|²a = 0.

Setting b to zero instead leaves `+7/12` on the cubic. That control
violates the mean condition for any nonzero profile.

For precision, the undifferentiated inverse remainder is bounded by
`Cε⁴` in `C¹_θ H⁶_X` by smooth composition on the small chart and
the Sobolev product bound. The current error before divergence is
`O(ε³)` there, hence after divergence `O(ε⁴)` in `C¹_θ H⁵_X`.
This also pays for AT255's time differentiation and the Laplacian
on the rate row in `H³_X`. The harmonic tests are bounded, the
detuning error multiplies an `O(ε)` amplitude, and replacing
z by εZ under the scaled Laplacian costs `O(ε⁴)`. Thus the normalized
error is at most `C′ε` in `H³_X`, uniformly for the assumed family.
The argument needs fixed expansion coefficients as ε tends to zero.

### 3. Detuning and constrained size

Use AT255's K,M,Q. Testing against a gives `K+2λM−Q=0`. For the
dilation test `X·∇a`, the gradient pairing gives `(1−3/2)K`,
the mass term `−3λM` and the cubic `+3Q/4`, since
`4|a|²a·∂_k a=∂_k|a|⁴`. With cutoff `η(X/R)` the extra terms are
bounded by a constant times the annular tails of the three densities,
which vanish by H⁶ regularity and L² decay. Thus `Q=4K/3`,
`2λM=K/3`. A nonzero L² profile cannot be constant, so `λ>0`.

The fixed-M dilation gives `s²K/2−s³Q/4`, stationary at one with
curvature `K−3Q/2=−K`. This path comparison needs no weighted
derivative assumption. For the other sign take a compact smooth bump
times `cos(nX₁)` in one component, calling the result `f_n`. Choose
a compact smooth test w with `⟨a,w⟩₂≠0` and set
`δa=f_n−w⟨a,f_n⟩₂/⟨a,w⟩₂`. The correction tends to zero,
the L² norm stays bounded and the gradient norm grows like n.
Renormalizing `a+tδa` to fixed M gives curvature
`‖∇δa‖₂²/3+O(‖δa‖₂²)` since a is bounded. Hence there are nearby
profiles on both sides in functional value.

### 4. Whole-space work

Subtract the bath constant and diagonal charge **locally**, as in
[AT236](AMT-NULL-TWO-VIRIAL.md#1-subtract-before-taking-the-moment).
The quadratic work is

    (b²+j²)/3 + 3z²/4 + (Σ|g_i|²+|D|²+|B|²)/2.

Only j,z enter at leading order: `J²/3+3Z²/4=|a|²/3` at each phase.
For the canonical perturbation U including z, the integrated Taylor
error in X is at most `C‖U‖∞‖U‖₂²=O(ε³)`. Replacing U in the quadratic
by its first term costs another `O(ε³)` by Cauchy–Schwarz. Even the
chart improvement integrates to zero: `∫D·∇z=0` by Gauss and H¹
approximation of z. No L¹ assumption on b is necessary. The Jacobian
therefore gives `|𝓔−M/(3ε)|≤C` uniformly in phase in mass units.

This does not prove a family exists, exclude radiative obstructions,
or transfer the fixed-M variation to exact conserved dynamics.
