# AT259 · independent audit of hidden work

## Freeze

Read [AT259](AMT-NULL-TWO-LOCK-HIDDEN.md) before freeze, draft blob
`49fbea7bca1a132c4ddaebb93480a7221113a516`. Reconstruct from
[AT250](AMT-NULL-TWO-LOCK.md) and compare the actual observations of
[AT241](AMT-NULL-TWO-ENERGY-INVERSE.md) and [AT242](AMT-NULL-TWO-READOUT.md).
Require exact flat constraints and equal conserved inputs for opposite
launches, uniform smooth control for each fixed bath window and derivative
order, signed leading terms and vanishing absolute errors after both
volume and inverse-derivative weights. Test release against quarter period,
values against rates and a slice against a movie. Reject any inference
of exact ambiguity from poor conditioning. Analytic candidate check only
under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md); no physical run.

## Verdict · pass for locked work, with a slice qualification

The frozen blob matches `48f712c`. The counterexample defeats uniform
recovery of the **locked oscillator**. At quarter period even the original
AT241 target `(p,r,F)` approaches rest in L²: the missing order-one
entry is z. This test does not refute an estimate for gradients alone.

### Normalization and uniformity

Put `l=1/L`, `δ=l^(3/2)`, `a=b_L f`. Initially the two clock covectors
are parallel, so the wedge, G, gauge efforts and spatial momentum vanish.
The spatial constraints hold identically. The source pair `±3z/2`
preserves the diagonal charge; its work `−3z z_t/2` cancels the rate of
`3z²/4`. The excess charge vanishes pointwise at launch, so the integral
of the actual excess energy equals the relative work throughout.
With `H″(1)=1/3` and `H⁗(1)=14/9`, integration of the even pair gives

    𝓔 = ∫ [a²/3 + (7/54)δ² a⁴ + O(δ⁴ |a|⁶)] dX.

The limiting derivative in b is `2b ‖f‖₂²/3>0`. Smooth inversion fixes
the same positive amplitude for either sign, with error `O(δ²)`.

In scaled coordinates let U be the canonical perturbation including z.
On a fixed small chart the [AT229 symmetrizer](AMT-NULL-TWO-CONE.md)
extended by the positive potential Hessian stays uniformly coercive.
For integer `s>2k+8`, the commuted Hˢ energy obeys `E_s′≤C_s E_s`
while the Hˢ norm is small: transport commutators carry l, and the
symmetrizer time derivative costs at most `C(|U|+l|∇_X U|)`.
Thus `O(δ exp(C_s T))` closes the bootstrap for each fixed T. After
freezing at rest the forcing is `O(U²)+l O(U)∇_X U`, hence `O_T(δ²)`
in Hˢ⁻¹. The linear evolution has the same uniform energy bound and
zero initial error. Each time differentiation costs at most one more
X derivative by the equations, retaining two small factors in the
forcing. This controls mixed derivatives and products as claimed.

### Independent observable check

For X frequency ξ set `ω²=1+l²|ξ|²/3`. Free G and common data vanish;
the linear multipliers on `δ â` for j and z are `cos(ωt)` and
`2 sin(ωt)/(3ω)`. Since `ω−1≤l²|ξ|²/6`, replacing ω by one costs
`O_T(δ l²)` even after fixed derivatives (polynomial weights on smooth
f). Equivalently the oscillator equation bounds this error using two
extra X derivatives. The normalized first axis contributes `−∇φ`,
so the spatial axis and electric field have respective leading terms

    (1/3, 2h/3) δ l ∇_X a sin t.

Their errors, also after one time derivative, are `O_T(δ l³+δ²)`.
Magnetic and temporal axis perturbations start at quadratic order.
Both signed scalar differentials are `3(dp₀+dr₀)`, zero on this mode;
the potential adds no linear term. Since `1−q=R/(1+q)` with R quartic
in F, the reciprocal metric differs from baseline by `O_T((δ l)⁴)`,
including fixed derivatives in scaled coordinates. Multiplication by
`δ⁻¹` for physical L² leaves the entire movie `O_T(l+δ)` at each
fixed order. The conserved energy integral precludes L¹ convergence
of its density to rest.

### Negative norms and controls

All remainders have X support inside the initial support enlarged by
`lT` by the outer cone. Hence `‖e‖_Ḣ⁻¹_X ≤ C ‖e‖_{6/5} ≤ C_T ‖e‖₂`.
Physical Ḣ⁻¹ multiplies this by `1/(δ l)`, leaving electric and axis
errors `O_T(l²+δ/l)=O_T(L^(−1/2))` and quadratic errors `O_T(δ/l)`.
No mean removal is needed in three dimensions. The gradient multiplier
has unit norm from L² to vector Ḣ⁻¹, so for `A=2|h|√(3𝓔)/3`,

    (‖E_F‖_Ḣ⁻¹, ‖∂t E_F‖_Ḣ⁻¹)
        = A (|sin t|, |cos t|) + O_T(L^(−1/2)).

Thus the rate fails on the quarter slice but detects release. Indeed
its squared time integral tends to `A²(T/2+sin(2T)/4)>0` for every
fixed `T>0`. There is no negative-rate **movie** failure here.
At quarter period `j=O_T(l²+δ)` in physical L² and spatial gradients
are `O_T(l+δ)`, while `‖z‖₂→2√(3𝓔)/3`. Throughout the window the
opposite launches are separated by `2√(3𝓔)+o(1)` in the product L²
norm of `(j,3z/2)`; `z_t=2j/3+O_T(δ)` in L² supplies the other
quadrature. These are family-specific controls, not a general inverse,
an exact degeneracy, or a result at fixed support or growing duration.
