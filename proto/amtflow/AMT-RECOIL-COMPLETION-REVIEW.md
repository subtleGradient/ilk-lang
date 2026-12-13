# Independent audit of the cold-edge completion test

## Analytic freeze · AT156

Audit [AT156](AMT-RECOIL-COMPLETION.md) with the repaired
[AT155 contraction](AMT-RECOIL-CAUSAL.md#1-a-common-interval-of-normal-directions).
Use the baseline Minkowski cone, one existing source-free history and
the [AT153 edge assumptions](AMT-RECOIL-FRAMELESS.md#1-what-regularity-is-measured)
with finite `h₀≥0`. No physical run or admission.

Reject the proof if an isolated exterior contact needs a smooth edge,
the weak tests require unavailable derivatives, either time orientation
escapes the energy argument, or a null normal loses uniform tensor
positivity. Expand the parent square before estimating it, including
pure parallel electric data. Check support equality on open spacetime
sets and reconstruct both exterior-ball tests for the transport control.
Keep the extra energy hypothesis separate from consequences of AMT.

## Verdict · passes conditionally

Reviewed [AT155](AMT-RECOIL-CAUSAL.md) blob `f79e78a` and
[AT156](AMT-RECOIL-COMPLETION.md) blob `f2fa2d9`. The estimates exclude
a boundary of the joint spacetime support K **inside** the region.
Thus K is empty or the whole connected region. Full support alone
does not imply pointwise nonvanishing. The existence of a matching
energy current for a proposed completion remains a separate obligation.

### Repaired square and the null margin

Use material components `(τ,z)` and `β=(1−h₀)/(1+h₀)`. Subtract the
load contribution `D(|z|²+βτ²)+D²|z|²/[q(1+h₀)]`. From the
[field entries](AMT-RECOIL-FRONT.md#1-a-positive-normal-contraction-through-a-whole-range-of-slopes)
the remainder is

    τ²|e|² − (z·e)² + |z×b|² ± 2τ e·(z×b)
      = (τ²−|z|²)|e_parallel|² + |z×b ± τ e_perp|².

Indeed `z×b` sees only the perpendicular component. For `b=0` and
`e` parallel to `z`, the remainder vanishes at a null normal, whereas
the old square in `fa05a21` would add `τ²|e|²`. The repair is exact.

At any nonzero spacelike or null contact, `L=|z|²−τ²≥0` in every
material frame, so `z≠0`. Using `|e|²≤aD`, the total is at least

    D[(1−a)L + 2τ²/(1+h₀)] + |z×b ± τ e_perp|².

For bath-unit normals the bracket has a positive minimum by bounded
boosts and finite `h₀`; at nullity `τ` cannot vanish. Normalize by
`N=D+|b|²` as in [AT153](AMT-RECOIL-FRAMELESS.md#2-a-fixed-multiplier-repairs-precisely-the-null-directions).
At a normalized zero only a unit magnetic vector along `z` remains.
Then `Mξ/N=−ηξ/2`, so the fixed bath reflection contributes `+1/2`.
Compactness first gives strict positivity with one small reflection
coefficient, then extends it to nearby normals, including slightly
timelike ones. This verifies the needed margin without a global slope
or a limiting material axis. Restore the factor `|df|²`, bounded away
from zero near contact, and use `N` comparable to `w²`.

### Contact, localization and weak testing

Take a closed coordinate ball about a putative boundary point inside
the estimates' domain. A complement point within its inner quarter
has a nearest K point inside the ball by compactness and the distance
bound from the original boundary point. Halving the empty ball toward
that contact leaves only the contact on K by strict convexity. For
the resulting `f=R²−|X−Y|²`, compactness now forces the occupied part
of `f+δ≥0` into any chosen contact neighbourhood as `δ↓0`. The whole
enlarged ball stays in the chart.

Write `p=(f+δ)₊`. The test `p^k`, `k≥3`, is compactly supported C²;
nonnegative mollification converges through two derivatives, enough
for the locally integrable weak pairings. On K, `p≤δ`. For timelike
contact choose `ε` before shrinking so `|f_t|−(1+ε)|∇f|≥c>0`
with fixed sign of `f_t`. Testing both divergence bounds yields
`kc≤Cδ` after cancelling `∫p^(k−1) E`. For the other contacts the
Hessian has leading term `k(k−1)p^(k−2) df⊗df`; the `∂²f` term and
first derivative error cost at most `C′k∫p^(k−1)w²`. Thus
`(k−1)c′≤C′δ` after cancelling `k∫p^(k−2)w²`. Both integrals
cancelled are positive because `p>0` around a support point. Neither
case needs a lower bound on how fast the integral decays with δ.

### Energy and the hidden-state control

For the stated symmetric system, conjugating the directional matrix
by `A⁰^(−1/2)` bounds every directional flux by E. The product rule
gives `Xᵀ(∂μA^μ+B+Bᵀ)X`; local coercivity bounds its magnitude by
`CE`. Both signs matter: a one-sided loss inequality alone permits
`E=(−t)₊², F=0` to die at `t=0`. Bounded fractional loss rules this
out on the given history without evolving it backward.

Coercivity identifies energy support with state support. Equality
with K follows if vanishing on an open spacetime set is equivalent
for the state and the tensor deviation there. Compatible derivatives
pass that test; rates at a single node need not vanish. Causality
alone cannot establish the equivalence.

In the [control](AMT-RECOIL-COMPLETION.md#3-why-a-hidden-exterior-cannot-simply-be-ignored),
put `r=x−t`, `s=y−t`. Transport gives exact energy conservation and
`E²−|F|²=2u²v²≥0`. Product support is the intersection `r,s≥0`;
energy support is the union `r≥0` or `s≥0`. At the corner a coordinate
ball centered along the negative Euclidean dual of `dr+ds` and tangent
there lies in `r+s<0`. Its conormal has Minkowski square `−4+1+1=−2`
up to scale. An exterior ball for the union would have to touch both
half-spaces from outside, requiring its radius vector to be parallel
to both independent normals. Impossible. This verifies the support
counterexample, without supplying an AMT solution.
