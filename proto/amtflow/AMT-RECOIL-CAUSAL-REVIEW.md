# Independent check of moving recoil fronts and extinction

## Freeze · AT155 review

Audit [AT155](AMT-RECOIL-CAUSAL.md), Git blob
`fa05a2116999c34d69ae52ba23aef1807e474468`. Recompute the worst
boost and mixed square, check the cap and forward time quantifiers,
and test the terminal current including its skew and error terms.
Separate compact support retreat from exclusion of finite extinction.
Analytic only.

## Verdict · conclusions pass after a square correction

The frozen §1 inequality is false. The speed interval, retreat and
conditional extinction exclusion survive with the following repair.
I assume the [AT153 tensor hypotheses](AMT-RECOIL-FRAMELESS.md#1-what-regularity-is-measured)
and its subcritical result. All slopes use one inertial bath chart.

### Worst boost and corrected contraction

For `h₀≥1`, put `r=b₀`, `p=|s|`. The gap is
`1−p²+(1−r²)τ²`. For `p≤1` it is positive, including at one
since a nonzero null covector cannot have zero time component.
For `p>1` the smallest `|τ|` at speed u is `γ(u)(p−u)` by
alignment with the appropriate sign of n. Its derivative is
`γ³(up−1)`. For `p<c=(1+rV)/(V+r)` we have `pV<1`, so the
minimum gap is

    [(1−Vp)−r(p−V)] [(1−Vp)+r(p−V)] / (1−V²).

Both factors are positive. At finite c the first vanishes for the
aligned boost, so the strict cutoff matters. If `V=r=0` the gap
is one. Compactness supplies a common margin for `|s|≤v<c`;
in particular `z≠0`.

Take a resting frame, `|z|=1`, `τ=1`, `b=0`, and e parallel
to z with `|e|²=aD/2>0`. The electric contraction is zero but
the frozen lower bound counts `|e|²`. The spatial correction
`D²/[q(1+h₀)]` cannot cover this for small D. This is an
algebraic test, not a solution. Instead split e along z and
perpendicular to it. Expanding the [AT149 stress](AMT-RECOIL-FRONT.md#1-a-positive-normal-contraction-through-a-whole-range-of-slopes)
gives exactly

    (Q₀+M)[ξ] = D(|z|²−r²τ²) + D²|z|²/[q(1+h₀)]
               + (τ²−|z|²)|e_parallel|² + |z×b ± τ e_perp|².

The mixed term sees only `e_perp`. For spacelike normals use
`|e_parallel|²≤aD` to recover the stated lower bound on the
non-square terms; otherwise drop the parallel term. After division
by `N=D+|b|²` a limiting zero thus requires `D/N→0`, vanishing
normalized e and a unit normalized b along z. There the bath
reflection contributes `(1+s²)/2` after normalization, by
[AT153](AMT-RECOIL-FRAMELESS.md#2-a-fixed-multiplier-repairs-precisely-the-null-directions).
Compactness gives one small positive multiplier for the whole band.

### Retreat needs the future endpoint

Use sections of the **closed spacetime support**, with empty edge
`−∞`. A positive interior excess over g has compact maximizer set
on the cold boundary. Shrinking the cap puts its occupied part in
the uniform estimate region, away from both time ends. Spatial and
time cutoffs can vary off that occupied cap. In the weak Hessian
test the leading weight `k(k−1) f₊^(k−2)` dominates both curvature
and divergence errors of order `k f₊^(k−1)` for large k. Every
maximizer is approached by nonzero fields inside the cap, so the
integral is strictly positive, a contradiction.

For endpoint lines `L=R_n(t₀)−v(t−t₀)` and
`U=R_n(t₁)−v(t₁−t)`, smooth their maximum by
`(L+U+√((L−U)²+δ²))/2`; the slope stays in `[-v,v]`.
Replace empty endpoint values by arbitrarily negative finite
values before taking limits. Thus `R_n(t)≤max(L,U)`.
For any occupied interior t and later endpoint, forward containment
gives `U≤R_n(t)−(v−1)(t₁−t)<R_n(t)`. Hence only L remains.
Taking all n gives the stated shrinking ball. For each candidate
time at or beyond `t₀+R` with `t>t₀`, take a slab extending past
it and choose `1<v<c` on that slab. No global boost bound is needed.

A single launch cone instead gives `U≤R+t−(v−1)(t₁−t)` for
`t₀=0`. Sending the endpoint away works for fixed `v>1`; local
margins alone need not make the subtracted product diverge. Hidden
fields capable of sourcing D,A invalidate an automatic inference
of slice containment from causality of a larger state.

### Terminal sign and backward uniqueness

For material speed u, `dt` has `τ²=γ²`, `|z|²=γ²u²`.
Since `Z=(|b_bath|²−|e_bath|²)/2`, subtracting Maxwell gives
for `J=Q₀−M+A^♯/(1+h₀)`

    −J⁰⁰ = γ²D [r²−u²−D u²/(q(1+h₀))] + |b_bath|².

For `u≤V_end<r` the bracket exceeds half the strict margin
`r²−V_end²` sufficiently near vacuum. Invariance and slip give
`|e_bath|²≤|b_bath|²+aD`, hence `−J⁰⁰≥κw²`. Compactness
puts all late support in this neighbourhood: otherwise a sequence
would converge outside it on the terminal slice.

The [two first-index estimates](AMT-RECOIL-REFLECTION.md#1-bounds-needed-at-the-boundary)
apply by subtraction. Keep the skew flux when integrating; only
its 00 entry vanishes identically. A spatial cutoff beyond support
gives `E=−∫J⁰⁰ dx≥0` with `|E′|≤CE` distributionally, hence
an absolutely continuous representative. Then `exp(Ct)E` is
nondecreasing and ends at zero. This forces a cold terminal collar,
contradicting the definition of last support. At `u=r` even a
pure load loses the strict leading sign; criticality at rest also
has zero leading margin. Retreat alone supplies no such uniqueness.
