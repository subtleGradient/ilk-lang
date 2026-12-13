# Independent check of the fixed-observer recoil test

## Freeze · AT153 review

Audit [AT153](AMT-RECOIL-FRAMELESS.md), Git blob
`1d4e70bba7ea2b016fad5b826b0b96d257903499`. Check tensor derivative
control through zero load, weak testing without a frame derivative,
the full normalized null set and one uniform multiplier. Distinguish
loss of the estimate at escaping rapidity from a pulse solution.
Analytic only.

## Verdict · passes with the stated local boost bound

The [AT152 cold-ball argument](AMT-RECOIL-REFLECTION.md#3-enlarge-an-arbitrary-open-cold-ball)
still propagates a joint open zero of D and A for `0≤h₀<1`.
At `D=0, A≠0` the bounded purely magnetic representation is a
separate a.e. hypothesis where loaded points do not accumulate.
At a limit of loaded points a subsequence of bounded boosts converges
and slip forces the limiting electric entry to vanish. Neither case
requires choosing a differentiable axis.

### Recovering derivatives in bath components

In a material tetrad `B=diag(D,D/q,D/q,D/q)`. Congruence preserves
ordinary nonnegativity, and bounded boosts give `|B|≤C D` locally
for `q≥1/2`. The trace map has derivative `−1+3/q²≥2`, so its
smooth inverse recovers C¹,¹ D from S, including at zero.

For each coordinate vector and pairwise sum v set `f=vᵀBv`.
On a smaller ball choose a common finite L positive and large enough
to bound the gradient Lipschitz constants and keep each step
`−∇f/L` inside the original ball. Then

    0 ≤ f(x−∇f/L) ≤ f(x)−|∇f|²/(2L).

Since `f≤C D`, polarization gives `∂B=O(√D)` and hence the same
bound for S and D. This controls even the off-diagonal derivatives
at a zero without differentiating the diagonalization.

In the [current expansion](AMT-RECOIL-SWITCH.md#2-put-only-derivative-controlled-errors-in-the-force)
the switch error is `O(w)` with bounded derivative and the inverse
metric error `O(D)` with derivative `O(w)`, `w=√D+|A|`. Thus the
current remainder has derivative `O(w²)` for either lift. The
[connection reduction](AMT-RECOIL-REFLECTION-REVIEW.md#weak-reduction)
uses only these products, bounded `∂A`, the cyclic bound and
`LC(S)=O(w)`. In particular the preliminary `div A^♯=O(w)` still
improves the connection trace before multiplication by the current.
No estimate on derivatives of material electric or magnetic entries
is implicit here.

### One test on a whole neighbourhood

Only Maxwell divergence receives `(I+εR)dψ`. Its Hessian coefficient
is `M+ε sym(MR)` in bath coordinates; R is constant. The first
divergence retains the ordinary gradient, so its skew term cancels.
The combined weak error is bounded by `C(1+ε)∫w²|∂ψ|`.

Write `F=(Q₀+M)/N`, `H[ξ]=M(ξ,Rξ)/N`, `N=D+|b|²>0`.
Expanding in material components gives exactly

    N F[ξ] = βDτ² + (D+D²/[q(1+h₀)])|z|²
             − (z·e)² + |z×b ± τe|².

The negative term costs at most `aD|z|²`. On taking limits use
`D²/N=(1−q)D/N`, so no denominator degenerates. The normalized
load and fields obey closed bounded constraints, and bounded boosts
times spatial rotations and bath-unit covectors also range over
compact sets. The transformed covector cannot limit to zero since
the inverse transformations are uniformly bounded.

Consequently `F≥0` as a matrix even at limits. A unit zero requires
`D/N=0`, `e/√N=0`, unit normalized b and `z×(b/√N)=0`, including
`z=0`. There is a short independent sign check: positivity implies
`Fξ=0`, while `Q₀/N=η/2` there since `Z/N=1/2`. Hence

    H[ξ] = −η(ξ,Rξ)/2 = 1/2

directly in the bath. On the compact subset `H[ξ]≤1/4`, if nonempty,
let m be the positive minimum of `F[ξ]` and K the maximum of `|H[ξ]|`.
Choose `0<ε<m/(2(1+K))`. The sum is then bounded below by
`min(m/2,ε/4)` everywhere; if the subset is empty any positive ε
works. Compactness also gives the upper bound. Bounded transformations
in both directions and slip give `N ≍ D+|A|² ≍ w²`. Both forms vanish
at joint zero. Thus all constants can be fixed before choosing the
ball test exponent.

### Escape can coexist with C¹,¹ tensor entries

Take `A=0`, `D=x⁶` for small positive x and rapidity `log(1/x)`
along the first spatial axis. Extend by cold data for `x≤0`.
Indeed

    B = (D/q)η + D(1+1/q) u⊗u,
    u = ((1/x+x)/2, (1/x−x)/2, 0, 0).

The entries vanish at least as `x⁴`, giving a C¹,¹ extension.
For the bath-unit null covector `ξ=(−1,1,0,0)/√2`,

    Q_ε[ξ]/D = (1+1/q)x²/[2(1+h₀)] → 0.

Even the upper bound relative to D fails in the opposite null
direction. Tensor regularity alone therefore cannot supply the
two-sided estimate. This example tests algebraic coercivity only;
it does not establish conservation or a nontrivial cold-edge solution.
