# Can large but dilute mechanical releases avoid scattering?

## Freeze CS6

Use the proposed bounded C3, fixed mass gap and positive proper R1
time, both material masses, same smooth bath-frame domain as
[small-release scattering](AST-CUBIC-SCATTER.md). Start the unforced
interval at zero or sufficiently small scalar data. Test an arbitrarily
large total excess B with small uniform material amplitudes ε, bounded
density slope and small L³ memory gradient. Predict energy scattering
if `ε^(2/3) (1+B)^(7/6)` is sufficiently small in the fixed units,
even on the subedge side of the binding comparison. Check all
large-volume constants, derivative loss and high frequencies. No
claim that dilution or smoothness persists. Analytic only.

## Result · extensive work alone need not produce a core

Fix the law and a finite L. On a smooth localized unforced interval
in the flat η bath assume, with η₀ sufficiently small,

    ‖(δ,v,Z,χ)‖∞≤ε,   χ≥0,   ‖∇δ‖∞≤L,   ‖∇Z‖₃≤η₀.

Let B be conserved total lab excess including heat and `P=1+B` in
fixed normalized units. For sufficiently small
`σ=‖(U,U_t)(0)‖_{H¹×L²}+ε^(2/3) P^(7/6)` one has on every prefix

    sup ‖(U,U_t)‖_{H¹×L²} + ‖U‖_{L³L⁶ ∩ L⁵L¹⁰} ≤ C_L σ.

If the interval is global, U scatters in energy to a free massive
wave. Constants depend on the law and L, not B or duration.

### 1. Pay for the occupied volume

Use the [C3 balances](AST-CUBIC-SCATTER.md#hypotheses-and-balances)
and [mechanical compensators](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient).
Coercivity gives `‖(δ,v,Z)‖₂≤C√B`, `‖χ‖₁≤CB`, `∫∫R≤B`.
Bootstrap `sup ‖∇U‖₂≤1`. Write `d²=‖Z‖₂²+‖Λ(n−1,j)‖₂²` and d₀
for the analogous norm using `δ,v` instead of lab density deviation
and momentum. A low factor of δ or v costs `Cd₀` in L⁶, a high
one `Cd₀` in L². A second factor has L³ norm `≤C(εB)^(1/3)` or
sup norm `Cε`; for heat the L³ bound is `C(ε²B)^(1/3)`.
Thus all quadratic flux remainders in L² cost
`C[(εP)^(1/3)+ε]d₀`, including bounded sine coefficients. This
gives `d≍d₀` by absorption and controls the velocity-square
correction converting Z to rest shear.

Split `δ=l+b` at unit frequency. The high part has `‖b‖₂≤Cd`,
`‖b‖∞≤Cε` and `‖b‖∞≤C_L d^(2/5)` by the Lipschitz ball estimate.
The reciprocal force `f=−A·∇U`, `A=(δ³ cos φ/3,δ⁴ cos ψ/4)`,
has L^{6/5} norm at most `C‖∇U‖₂ ‖δ‖₉³`. Indeed

    ‖l‖₉³ ≤ ‖l‖∞ ‖l‖₆² ≤ C ε √P d,
    ‖b‖₉³ ≤ ‖b‖₂^(2/3) ‖b‖∞^(7/3) ≤ C_L ε^(3/2) d,

using the slope bound for 5/6 of a power in the last line. Pair f
with the compensator in L⁶ at cost `Cd` for that factor. The
[memory integration by parts](AST-CUBIC-SPIKES.md#1-move-the-velocity-derivative)
costs `C(ε+η₀)d²`. All errors are absorbed since `εP` is small.
The two endpoints cost `CB`, as does integrated rest shear squared
at fixed τ. Consequently `sup d≤C√B`, `∫ d² dt≤CB`.

### 2. Distinct low and high source costs

Use the [amplitude partition](AST-CUBIC-SCATTER.md#half-a-derivative-on-the-force)
of A into `A₁` where the low amplitude dominates and `A₂` where
`|l|≤C|b|`. On the first part

    ‖A₁‖₂ ≤ C min(d³, ε²√B) ≤ C d² ε^(2/3) B^(1/6).

Time integration costs `C ε^(2/3) B^(7/6)`. On the other part

    ‖A₂‖_{4/3} ≤ C ‖b‖₄³ ≤ C ε^(3/2) d^(3/2),
    ‖∇A₂‖_{4/3} ≤ C_L ‖b‖_{8/3}² + C ‖∇U‖₂ ‖b‖₁₂³
                 ≤ C_L (ε^(1/2)+1) d^(3/2).

Indeed `‖b‖₁₂³≤‖b‖₂^(1/2)‖b‖∞^(5/2)≤C_L d^(3/2)`, paying for
the cosine derivatives. Half-derivative interpolation and
`(3/2)(4/3)=2` give

    ‖⟨D⟩^(1/2) A₂‖_{L^{4/3}_{t,x}} ≤ C_L ε^(3/4) B^(3/4).

Both costs are bounded by `C_L σ` for `ε≤1` and have vanishing
tails on infinite intervals. The split is only in the estimate.
The [dual Klein–Gordon bounds](AST-CUBIC-SCATTER.md#energy-scattering)
give `Y≤C_L σ+C(Y³+Y⁵)` for the claimed energy and spacetime
norms. Continuity closes the small branch and the scalar bootstrap.
The polynomial sources are in L¹L² and the free energy profile
converges by the tail estimates. Local energy tends to zero even
uniformly over translated fixed balls by smooth compact frequency
approximation and uniform stationary phase for massive waves.

For example the smallness condition holds along families with
`B→∞`, `ε=o(B^(−7/4))` and zero initial fields if the remaining
hypotheses persist. No existence of such global material families
is inferred. Focusing, sustained drive, significant scalar data
already at release and loss of regularity are distinct ways outside
this test. Analytic result after `dce924d`.
