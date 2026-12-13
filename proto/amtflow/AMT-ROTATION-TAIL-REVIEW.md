# Independent check of the AT93 angular obstruction

## Freeze

Review [AT93](AMT-ROTATION-TAIL.md), working blob
`be7e1de01915d7ecc1046806a2269224bd7ad354`, against
[AT89](AMT-ROTATION-LONGITUDINAL.md) and the local part of
[AT84](AMT-ROTATION-HARMONIC.md). Use the material rest slice,
`exp(iωt)`, `0<ω<1`, and the stated expansion, decay and regularity
hypotheses. Analytic falsifier only. Whether the expansion is necessary
is outside this review.

Reject the deduction if any of these checks fails:

1. Recover the signed leading axis equation and both recurrences,
   controlling derivatives of the errors.
2. Obtain the null estimate on all three parts of the spatial domain:
   nonzero W, interior zeros, and boundary zeros. Do not apply a
   single-frequency constitutive identity to the full field.
3. Recompute the second-order angular coefficient with ambient normal
   derivatives included.
4. Test the quotient at arbitrary analytic zero germs, including
   common factors and possible poles, before assigning zero indices.
5. Compute both chart windings with their own positive orientations.

## Verdict · all five checks pass under the stated tail assumptions

The result excludes a **nonzero real analytic leading amplitude**.
It does not exclude an identically zero leading coefficient with this
argument alone. The top energy equation is not needed.

### 1. Leading sign and error control

Read the asymptotic bounds locally uniformly in angle. To avoid
differentiating a big-O estimate in angle, use the transformed AT89
unknown `U=(√g Z,W/√g)`. It has the same coefficients and radial
error bounds as `(Z,W)` since the changes are exponentially smaller.
Write `P=u(P₀+P₁/R+P₂/R²)` for its displayed terms. AT89 gives
`(Δ−κ²)U=O(u exp(−δR))` for some δ positive. Directly,

    (Δ−κ²)(u q)/u = q_RR − 2κ q_R + R⁻² Δ_S q.

For `q=(U−P)/u`, the first two terms on the right together are
`O(R⁻⁴)`. Against a fixed smooth angular test function the last is
`O(R⁻⁵)` by moving Δ_S to the test function. Thus at orders two and
three the smooth coefficients satisfy pointwise

    2κ P₁ = −Δ_S P₀,      4κ P₂ = −(Δ_S+2)P₁.

Now `(Δ−κ²)(U−P)=O(u R⁻⁴)` pointwise by subtraction. On unit balls
at large R the weight varies by a bounded factor. The interior Poisson
gradient bound (supremum of the function plus supremum of its Laplacian
on the ball controls the gradient at its center) gives
`∇(U−P)=O(u R⁻³)`. Undoing the weights preserves this estimate.

Set `a=n·A`. The divergence equation gives `iω F=−κa`, so
`e₀=iω A+κFn` has `n·e₀=i a/ω`. Expanding the signed axis row gives

    e₀×(−κ n×A)+F A = −κ n(e₀·A)+(κ n·e₀+F)A.

The parenthesis is `2iκa/ω`. For nonzero a the tangential projection
forces A radial, leaving `F A=0`, a contradiction. Thus F vanishes,
the normal row gives `A·A=0`, and the scalar recurrence kills G and J.
In particular `∇W=O(u R⁻³)`.

### 2. No division across spatial zeros

Dot the axis row with e on `W≠0`: `iω Z·Z=Z·∇W`. This equality
continues to the boundary even if W has a nonzero derivative there.
Inside the zero set, `e=iω Z` and the two divergences give
`div(g Z)=div(Z/g)=0`, hence `Z·∇g=0`. The axis and electric rows give

    Z×curl Z=0,     curl(g curl Z)=(ω²/g−g)Z.

If `Z·Z≠0` locally, write `g curl Z=m Z` by a nonzero component.
Substitution and contraction with Z give `m²=ω²−g²` and then
`∇m×Z=0`. Differentiation gives `g∇g=−m∇m`, parallel to Z and
orthogonal to Z, hence zero since Z is non-null. This includes `m=0`.
It contradicts eventual radial regularity on each nonzero A patch.
Thus `Z·Z=O(u² R⁻³)` throughout those patches, without a lower
bound on W or any relation between g and the selected mode alone.

### 3. Ambient versus intrinsic derivatives

In a geodesic orthonormal frame at the point, ambient differentiation
of a tangent field T gives `∂ᵢT=∇ᵢT−Tᵢ n` and `∂ᵢn=eᵢ`.
Tracing twice gives `Δ_S T=Δ_cov T−T−2n div_S T`.
The tangent part of `Δ_S(n d)` is `2∇_S d`. On a nonzero patch,
the null line containing A is preserved by the oriented metric
connection. With `D=div_S A`, write `B=T+nD/κ`; the recurrence
puts T in that same line. Thus `A·B=0`, `B·B=D²/κ²` and only
the differentiated normal part contributes to `A·C`, giving
`−A·∇_S D/(2κ²)`. The quadratic coefficient of `Z·Z/u²` is
`(D²−A·∇_S D)/κ²`, so it vanishes. The identity extends through
zeros by continuity and holds trivially on any open zero patch.

### 4. Quotient without an isolated-zero hypothesis

Suppose A is nontrivial. The analytic identity `n×A=±iA` with the
sign fixed on one patch extends globally. Orient the charts so
`A=f ∂bar`. With area density ρ and `L=ρ f`, the equations become
`∂bar L=ρ D` and `L ∂bar D=ρ D²`. Complexify at any point, using
centered independent variables z,w. The real slice determines the
germs uniquely by the invertible linear change from x,y to z,w.
Then `L D_w−D L_w=0`.

For a direct division check, expand both germs in w over the field
of meromorphic z germs. L is not the zero germ by analyticity.
In the resulting Laurent series field `D/L` has zero w derivative,
so only its constant coefficient h survives. This coefficient is
meromorphic in z; clearing its denominator gives an identity of
convergent germs by equality of all Taylor coefficients.

If `h=z⁻ᵖ b(z)` with `p>0` and b a unit, write `L=zᵏ M` with
`M(0,w)` not identically zero. Then `zᵖ M_w=ρ b M` fails at z zero
as a germ in w. This excludes poles even for common factors. For
holomorphic h choose a local primitive `H_w=ρ h`. Then `exp(−H)L`
depends holomorphically on z alone and is not identically zero.
On the real slice each zero therefore has positive multiplicity
and winding; the exponential factor has a single-valued logarithm.

### 5. Sign at infinity

The metric dual is `L dz/2` in the convention
`ds²=ρ(dx²+dy²)`. Compactness and isolation give finitely many
zeros. Choose a separating circle missing them. If L winds N times
on its counterclockwise z boundary, then on the counterclockwise
boundary of the complementary ζ disc, `ζ=1/z`, the coefficient
`−ζ⁻² L(1/ζ)` winds `−2−N` times: inversion reverses the boundary
parameter and the differential supplies the other `−2`. Each
boundary winding equals the sum of local indices inside by excising
small zero discs, without assuming the coefficient holomorphic
throughout the chart. Both sums must be nonnegative, yet add to
`−2`. This also rules out the zero-free case.
