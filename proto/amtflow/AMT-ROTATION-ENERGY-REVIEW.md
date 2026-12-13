# Independent audit of the periodic energy bound

## Freeze · AT92

Review [AT92](AMT-ROTATION-ENERGY.md), working-tree blob
`e2b1c907cf24e55616e74ae527fb66c6d5e06f27`. Reconstruct the inputs
from the periodic reduction and virial. Test both polarizations,
zero spatial frequency, low and threshold temporal frequencies, and
the mixed-norm interpolation. Recompute the pairing loss, powers,
branch endpoint and conversion to energy and volume. Reject any
hidden derivative, mode-count or period cost, or loss of uniform
positivity. Analytic implications only; no campaign.

## Verdict · passes under the stated return and regularity hypotheses

The constants in AT92 suffice. In fact the pairing retains at least
`5B/12`, rather than `7B/24`, if one keeps the virial weight. One
citation qualification: [AT86](AMT-ROTATION-CLOCK.md) treats the
transverse case; [AT88 §3](AMT-ROTATION-RETURN.md#3-nonzero-translation-and-the-remaining-stationary-case)
extends stationarity to nonzero p. This is the step needed to move S
outside the time average. Use AT92's rescaled variables throughout.

### Inputs on the material-rest slice

With `w=−gp`, the [AT89 equations](AMT-ROTATION-LONGITUDINAL.md)
give `p_t=−div(gr)` and `b_t=curl(gd)` by stationarity of g and
`curl ∇w=0`. Neither operation changes temporal support. On the
normalized period circle each squared coefficient of `(p,b)` gets
weight `ω²≤1` in the derivative norm. Zero costs nothing, small
frequencies require no inverse, and equality is allowed at either
threshold. The spectral exclusion is an input, not an estimate
uniform in the regularity used to prove that exclusion.

Finite energy gives `M<∞` since `aH=S(2−S)/4≥5S/12`. Bounded
one-slice second derivatives and bounded fields imply bounded first
derivatives by Taylor's formula along unit segments. Hence the
slice fields are uniformly continuous and decay at infinity by L²
integrability (otherwise use disjoint balls). Thus nonzero S attains
its maximum inside the branch, giving the individual margin in
[AT90](AMT-ROTATION-DILATION.md). Its gradient integrability argument
uses bounded `∇g` and the finite spectrum; no such bound enters the
final constant. The normalized dilation derivative has integrand
`V−(3S²+4SV)/4=gV−3S²/4`. Its zero mean gives
`∫g⟨V⟩=3B/4`, so `D≤9B/8` even using only `g≥2/3`.

### Mixed projections and the order of norms

Write `P=diag(Π,T)` on pairs, `Q=I−P`. These are orthogonal spatial
projections also in the joint L² space. Then

    Y=QX+P(gX),     X−Y=P(SX),
    ‖Y‖₂²≤‖X‖₂²+‖gX‖₂²≤2M.

Multiplication occurs **before** projection; no commutation with g
is needed. At each nonzero spatial k, the squared symbol norm of
`|k|QX` gives the curl of r and divergence of d in squares, while
`|k|P(gX)` gives the divergence of gr and curl of gd. The two
sectors are orthogonal even after this weighting. Plancherel thus
gives `‖∇Y‖₂²≤2D≤9B/4`. There is no division by small frequency
in this estimate and no L² mode supported at `k=0` on ℝ³.

Set `h(x)=⟨|Y|²⟩^(1/2)`. The reverse triangle inequality bounds
each spatial difference quotient of h by the profile norm of the
corresponding quotient of Y, so `‖∇h‖₂≤‖∇Y‖₂` even across zeros.
Apply scalar Sobolev to h and Cauchy–Schwarz to `∫h·h³`. This gives

    ‖h‖₄ ≤ ‖h‖₂^(1/4) ‖h‖₆^(3/4)
          ≤ C M^(1/8) B^(3/8),    C=2^(1/8)(3 C_S/2)^(3/4).

AT92's larger `C₁` uses `2√M` instead of `√(2M)` and is valid.
No spacetime L⁴ estimate or summation of per-mode L⁴ bounds is needed.

### Pairing and endpoint arithmetic

For `I=∫S⟨X·Y⟩`, self-adjointness and idempotence give the exact loss

    I=B−∫S⟨V⟩−‖P(SX)‖₂².

Bounding the losses separately by `δ²D` and `δ²B` gives AT92's
`1−(17/8)δ²≥7/24`. Alternatively retain `‖SX‖₂²=∫S²⟨U⟩`:

    I ≥ ∫gS⟨U⟩ = ∫gS²−∫gS⟨V⟩
      ≥ (2/3−3δ²/4)B ≥ 5B/12.

Time Cauchy–Schwarz gives `|⟨X·Y⟩|≤√S h`; spatial Hölder gives
`I≤B^(3/4)‖h‖₄`. Thus for either `(κ,K)=(7/24,C₁)` or `(5/12,C)`,
nonzero B gives `κ≤K(MB)^(1/8)`. Since `MB≤(δM)²`,

    a ℰ δ ≥ (5/12)(κ/K)⁴,      M/δ² ≥ (κ/K)⁴ δ⁻³.

The endpoint arithmetic is uniform, not an extension of evolution
to the branch boundary. The energy uses the bath slice transformed
with the bath. The [sheet](AMT-ROTATION-SLAB.md) lacks finite M on
ℝ³; its per-area limit is no counterexample. Neither existence nor
the fate of a transient follows from this necessary condition.
