# Independent audit of AT212: launch work and phase capacity

## Freeze

Review [AT212](AMT-NULL-PHASE-CAPACITY.md) (draft blob `efe00677d152`)
against [AT210](AMT-NULL-PHASE-RESIDENCE.md). Recompute the best
scalar constant including trace at infinity and equality, project the
conserved work including the improvement, and check the detector
threshold at equality. Test smooth compact approaching data against
constraints, slope and work, and check what their evolution can show.
Distinguish slice sharpness from necessity and sufficiency for residence.
Analytic only; no physical run or admission.

## Verdict · passes with slice sharpness only

The best scalar coefficient is `2π/3`. The corresponding leading
work coefficient is `π/(3N)` for a weak slice with prescribed phase
height and slope budget. The detector threshold is necessary; its
coefficient is not shown optimal.

### Independent scalar bound

Center at a point of height A after a possible sign flip. Lipschitz
continuity and L⁶ imply uniform decay at infinity: otherwise infinitely
many disjoint balls of one fixed radius carry a fixed positive mass.
On almost every ray `v=−∂r u` therefore integrates to A (absolute
integrability follows from the slope near zero and weighted
Cauchy–Schwarz on the tail). For any `b>0`, maximize
`2Lb²v−r²v²` over `|v|≤L`. The maximum is `L²(2b²−r²)` inside b
and `L²b⁴/r²` outside. Thus

    ∫ r²v² dr ≥ 2Lb²A − (5/3+1)L²b³.

At `b=A/(2L)` this is `A³/(6L)`. Multiply by `4π`, add the
nonnegative angular part and take the supremum. Zero slope forces
zero by integrability. For positive A equality requires radiality
and the pointwise maximizer almost everywhere: `u=A−Lr` inside,
`u=Lb²/r` outside. The tail belongs to L⁶ with gradient in L².

### Work and the detector endpoint

By the [chart remainder bounds](AMT-NULL-PUMP-CORE.md#2-relative-currents-and-an-energy-qualification),
the tangent error costs at most `(1/2+1/6)Kd³≤ε₀ Z`. Resolve each
spatial column of clock gradients along the mutually orthogonal
rows `n, (−1,0,1), (1,1,1)` of squared lengths `N,2,3`.
Put `p=∇Y/2`, `q=b_lab/√2`. After reserving
`(1−ε₀)|∇x|²/(2N)`, the remaining work density is at least

    (1−ε₀)(|p|²+|q|²) − 2√2 f p·q ≥ 0

using the [original improvement](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances),
`|f|≤1/4` and `ε₀≤1/96`. Apply the scalar bound on every slice
with the same conserved work and global L. If
`𝓔 L≤π(1−ε₀)(β/(8|κ|))³/(3N)`, then even at equality
`M≤√2(2+3/64)β/8<β/2` everywhere. The fixed-radius mean tends
to zero by [AT210](AMT-NULL-PHASE-RESIDENCE.md#1-a-quantitative-detector-statement).
This checks `1536=3·8³` and the strict sign. The slope bound
`L≤√N d_*` uses the whole history, not just launch. A test using
only a stipulated chart ceiling may substitute that ceiling for
`d_*` in both L's upper bound and ε₀. An exterior-specific radius
must control M throughout the two-sided interval of the real lift.

### Approaching data and dynamics

Cut off over `[R,2R]` with derivative `O(1/R)`. The new annular
slope is `O(Lb²/R²)`, hence below L for large `R/b`; the annulus
and deleted tail cost `O(L²b⁴/R)` against total order `L²b³`.
Positive unit-mass mollification preserves the slope cap and
recovers the inner slope at `r=b/2`. To impose height A exactly
after smoothing, multiply by `c=A/u_sm(0)` and evaluate at `y/c`
using a radial decreasing mollifier and cutoff. This preserves
the slope and multiplies gradient energy by `c³→1`.

For `ψ=n u/N`, `x=u` and `d²=|∇u|²/N` at unit rates and zero F.
The [matched clock](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
gives a direct check: the rate term drops out of relative work,
and each clock contributes, for `z=|∇ψ_i|²`,

    P(1)−P(1−z) = z/(1+√(1+2z)).

The relative deficit from `z/2` is at most `z/2`. Thus after
approximation and then `L→0` at fixed A, `𝓔 L/A³→π/(3N)`.
The work itself grows like `1/L`; these are weak gradients, not
vanishing total work.

The [gauge source](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
vanishes since `dφ=dσ`, including their temporal components.
Zero F satisfies both constraints, kills scalar feedback and leaves
identical scalar equations for this pair. Their constant offset
persists on the smooth unique branch. No skew is generated.
This checks slice feasibility without requiring a global regular
history, preparation by rates alone, charge matching or sustained
residence. All estimates use slices of the specified physical bath.
