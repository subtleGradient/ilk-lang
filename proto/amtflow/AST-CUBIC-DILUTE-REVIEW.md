# CS6 independent review: can occupied volume defeat dilution?

**Frozen target · 2026-12-12 · [CS6 at `f3ef454`](AST-CUBIC-DILUTE.md).**
Challenge the constants as volume and duration diverge, the sign and
derivative count in compensation, and the critical scalar limit. Use
the proposed sine C3 law, either stated material mass, fixed positive
proper τ and fixed strict scalar gap. Assume compatible smooth localized
unforced solutions on flat η bath slices R³, including local strong
scalar regularity as in [SCATTER](AST-CUBIC-SCATTER.md#hypotheses-and-balances).
Use **only CS6's** uniform material bounds. Analytic audit, no campaign
or [physical admission](../../.tasks/task-shatter-relativity.md).

**Verdict: conditional pass.** The constants can be chosen before B
and the time interval. The smallness threshold depends on the law and
the fixed density slope bound L. Neither an initial dilution criterion
alone nor scattering of the whole medium follows.

## Volume test

Write `P=1+B`, `s*=ε^(2/3)P^(7/6)`. Then
`εP=(s*)^(3/2)P^(−3/4)`. In particular all uses of small `εP`
are uniform. The [boosted energy calculation](AST-CUBIC-TRACK-REVIEW.md#L98)
is pointwise: after bath, label mass and `nχ` subtraction, heat leaves
`nχ(Γ−1)≥0`; the sine interaction and boosted pressure correction
cost at most `Cε(δ²+|v|²)`. The cold quadratic is positive in
`δ,v,Z`. Together with the scalar gap and exact opposite stress
exchanges this pays `sup ‖(δ,v,Z)‖₂² + sup ∫nχ + ∫∫R ≲ B`,
without small integrated mass or a bound on the volume of the heat.

Try `δ=εg(x/r)` with a fixed nonzero smooth compact profile, `r≫1`,
held for time `r²`, with zero scalar field. As a **norm test**, take
`B ≍ ε²r³`. Then `‖Λδ‖₂² ≍ ε²r` and the density contribution
exhausts the allowed time integral. The cubic source costs
`ε³r^(7/2) ≍ ε^(2/3)B^(7/6)` in L¹L². Even a zero-mean g works.
This rules out dropping the volume factor in that absolute estimate;
it is neither a compatible evolution nor a lower bound on radiation.

## Compensation with fixed constants

Use [LOSS notation and tangent equations](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient).
Set `q=ε+(εP)^(1/3)`. Before comparing d and d₀, split one δ or v
factor smoothly at unit frequency. Its low L⁶ and high L² cost
`Cd₀`; the partner costs `Cq` in L³ and `Cε` in L∞, respectively,
since `∫|u|³≤ε∫|u|²` and `∫χ³≤ε²∫χ`. A Z factor can go directly
in L². Thus `a−δ`, `j−wv`, `F,G,J`, `v²` and the algebraic memory
error cost `Cq d₀` in L². There is no pure heat pressure; the sine
pressure is bounded by `Cδ²`. Applying Λ to the first two errors
gives `d ≍ d₀` by absorption since w is fixed.

For `K=∇(1−Δ)⁻¹`, both K and ∇K in L² cost at most Λ, hence K
also maps to L⁶ at that cost. This applies to the projected K₀ and
its adjoint. In particular the reciprocal force is tested against
`Ka` **and** `K₀*Z`. On `sup ‖∇U‖₂≤1`, splitting `δ=l+b` gives

    ‖f‖_{6/5} ≲ ‖δ‖₉³ ≲ ε d² + d^(2/3) ‖b‖∞^(7/3)
               ≲_L (ε√P + ε^(3/2)) d.

Here `d≲√B`; use `‖b‖∞≲_L d^(2/5)` for exactly `5/6` of the
supremum power and `Cε` for the rest. No small d is available.
For differential memory terms, [integrate by parts](AST-CUBIC-SPIKES.md#1-move-the-velocity-derivative)
against `Y=K₀j`: `∇Y` pairs with `O(Z)v` at cost `Cεd²`.
Terms `Y v ∇Z` cost `Cη₀d²` by the triples `(2,6,3)` and `(6,2,3)`
for low and high v. Neither a uniform velocity slope nor an L²
estimate of the entire memory remainder is needed.

Specifically choose `C=C₁+2C₂`. The shear symbol squared is
`|k|²|j|²/2+|k·j|²/6`, so stretching beats continuity by at least
`‖Λj‖₂²/w`; pressure contributes `−‖Λa‖₂²`. Bound the remaining
linear products by Young's inequality first, obtaining fixed `c,D>0`:

    C′ + c d² ≤ D ‖Z‖₂² + C_L(q+η₀+ε√P+ε^(3/2)) d²,
    ‖Z‖₂² ≤ D′ ∫R dx + D′ q² d².

The second line uses the quadratic boost correction to rest shear
and fixed τ. Choose η₀ and then s* small enough to absorb including
`DD′q²`. Both endpoint values of C cost `O(B)` by bounded symbols.
Thus `∫d²≤C_L B` with no time growth or shrinking coercivity.

## Critical scattering check

For the [amplitude partition](AST-CUBIC-SCATTER.md#half-a-derivative-on-the-force),
`min(d³,ε²√B)≤d²(ε²√B)^(1/3)` pays the low cost on every prefix.
On the complementary support `|δ|≲|b|`; differentiating the cutoff
loses one amplitude power, canceled by the cubic zero. In L^{4/3}
the undifferentiated term costs `Cε^(3/2)d^(3/2)`; the density
derivative costs `C_L ε^(1/2)d^(3/2)`. For the differentiated cosine
the exact limiting estimate is

    ‖∇U‖₂ ‖b‖₁₂³ ≲ d^(1/2) ‖b‖∞^(5/2) ≲_L d^(3/2).

Spatial interpolation between L^{4/3} and W^{1,4/3} therefore
costs `C_L ε^(3/4)d^(3/2)` for the Bessel half derivative. Raising
to `4/3` uses precisely d². The integrated norm divided by s* is
at most `C_L ε^(1/12)P^(−5/12)` for positive ε. Both forcing norms
vanish on tails for each fixed solution, with no asserted common rate.

For `Ω=(M²−Δ)^(1/2)`, dualize the [free (4,4) estimate](AST-CUBIC-SCATTER.md#energy-scattering)
on `exp(±itΩ)Ω^(−1/2)`. The input is `Ω^(1/2)A₂`, so the output
is an L² increment of the free profile of `U_t±iΩU`. Recovering U
supplies one inverse Ω: the `(3,6)` and `(5,10)` estimates require
`2/3` and **exactly one** derivative. The mass handles low frequency;
retardation is valid since `4/3<3,5`. L¹L² inputs use Minkowski.
The cubic and quintic thus cost `Y³` and `Y⁵` in L¹L². Continuity
from small initial scalar data traps the prefix norm below `2C_L σ<1`
for sufficiently small σ, improving the gradient bootstrap. Integrable
tails give a Cauchy energy profile. Smooth compact Fourier data decay
uniformly in space by massive stationary phase, including first
derivatives; energy approximation then gives decay on every translated
ball of fixed radius. This excludes a persistent localized **scalar**
energy fraction for each global solution, without controlling the
material continuation or exchanging the large-B and late-time limits.
