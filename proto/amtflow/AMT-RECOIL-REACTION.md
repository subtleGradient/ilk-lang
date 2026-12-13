# How much extra stress could carry a causal cold boundary?

## Freeze AT157

Allow a new symmetric contribution in [AT156](AMT-RECOIL-COMPLETION.md)
with the null energy inequality. Keep its connection terms
and specify size and derivative assumptions. Seek necessary
energy and tension bounds as functions of normal speed,
including null normals, unrestricted boost orientation and
magnetic dominance. Check sharp algebraic controls and
whether independently conserved additions count. Analytic only.

## Result · null fronts need a different mechanism; slower fronts need tension

Within the [AT156](AMT-RECOIL-COMPLETION.md) support and
regularity class, adding symmetric stress satisfying the
null energy inequality cannot open a null boundary. At
a strictly sublight exposed boundary the addition must
pay a quantitative energy cost and contribute **negative**
normal stress. These are necessary edge averages, not
pointwise equations for the added sector. The restriction
on independently conserved additions is stronger still.

### 1. Keep the coupling in the balance

Add a symmetric contravariant tensor R to the normalized
current J **before** taking its covariant divergence. Use
the same four connection choices, finite `h₀≥0` and
tensor bounds as [AT155](AMT-RECOIL-CAUSAL.md), with
`|R|≤C w²`, `|∂R|≤C w` locally, `w=√D+|A|`.
Assume `R[ℓ]≥0` for every Minkowski null covector ℓ,
not a dominant energy condition on the full current.
Require the local causal support estimate of AT156.

The `Γ R` terms are `O(w²)` since Γ is bounded. The
initial estimate `div A^♯=O(w)` remains valid because
`div R=O(w)`. Consequently the trace improvement and
Maxwell divergence bound persist. In the normalization
**before division** by `1+h₀` the scalar test now sees

    Q=B+h₀ D η+(1+h₀) Z η+R,
    div (Q+A^♯)=O(w²),       div M=O(w²).

These are two estimates; no part of R has been discarded.
If R has its own `div R=O(w²)` in these coordinates,
it can instead be moved entirely to the lower-order
error. The unchanged AT156 exclusion then applies, even
without a sign condition on that R. The same follows
for separately covariantly conserved R with bounded Γ.

### 2. The cap gives simultaneous averaged identities

At an exterior ball contact use the internally tangent
smaller ball of AT156. A timelike conormal is already
excluded by the causal energy test. Normalize the limiting
conormal as `ξ=(−s,n)`, `|n|=1`, `|s|≤1`. For the
cap function f with zero maximum on the support and
`df=ξ` at contact (rescale and reverse the overall
covector convention if necessary), define

    ⟨Y⟩_δ = ∫ (f+δ)₊^(k−2) Y / ∫ (f+δ)₊^(k−2) w²

with fixed integer `k≥3`. Integrals are over the local
chart, both using the same spacetime measure. The
denominator is strictly positive by contact. Test the
first divergence by the gradient of `(f+δ)₊^k` and
the second by any constant matrix times that gradient.
Terms with at most one derivative on the power cost
`O(δ)` after normalization since `f≤0` on support.
Replacing df by its limit costs `o(1)` by shrinking the
occupied part and the bounds on Q,M. Therefore

    ⟨Q[ξ]⟩_δ → 0,        ⟨M ξ⟩_δ → 0.

In particular the averaged Maxwell identity is a vector
condition, not merely a condition on its normal energy.

### 3. Null contact is impossible

For `|s|=1`, both η terms disappear and

    B[ξ]=(1/q−q) ξ(u)² ≥ c D

by the local boost bound. With `R[ξ]≥0` this forces
`⟨D⟩_δ→0`. Thus the normalized material electric square
also vanishes. To see that a magnetic remainder cannot
persist, apply the [AT153 fixed reflection](AMT-RECOIL-FRAMELESS.md#2-a-fixed-multiplier-repairs-precisely-the-null-directions):
`Q₀+M` there is nonnegative on this null normal for
every finite h₀ by the [corrected square](AMT-RECOIL-CAUSAL-REVIEW.md#worst-boost-and-corrected-contraction).
The small reflected term makes the form at least `c′w²`
uniformly, as in AT155. Both Maxwell contractions have
zero limiting average. This contradicts `⟨w²⟩_δ=1`.
The argument includes sequences on which magnetic strength
dominates the load.

### 4. Quantitative cost below light

Put `l=1−s²>0` and let `τ=ξ(u)` with either sign
convention for material time. The original metric gives

    B[ξ]=(D/q) l+(1/q−q) τ² ≥ D l+2D τ².

The null inequality applied to `(±1,n)` in the chosen
bath implies `R_nn≥2|R⁰ⁿ|−R⁰⁰`. Thus

    R[ξ] ≥ −l R⁰⁰+2(1−|s|)|R⁰ⁿ|.

Using `Z=(|b|²−|e|²)/2` in the material frame, §2
requires

    ⟨R⁰⁰⟩_δ ≥ (1+h₀)⟨(1−a/2)D+|b|²/2⟩_δ
                + (2/l)⟨D τ²⟩_δ
                + 2/(1+|s|) ⟨|R⁰ⁿ|⟩_δ − o(1).

Here `a=α³`; the right side before the error is bounded
strictly away from zero by comparability of `D+|b|²`
with w². Moreover `⟨R[ξ]⟩_δ` itself is strictly negative
in the limit superior. If the material frame approaches
rest, `τ²→s²` and the load coefficient includes
`2s²/(1−s²)`. For arbitrary orientations with speed
bounded by V one may always use
`τ²≥(max(|s|−V,0))²`. A cancellation at a near-light
edge is therefore expensive when the load has a fixed
share of the normalized data.

As an algebraic check take A zero, material at rest,
and `R=−λ D η`. Its null contraction vanishes and
`R⁰⁰=λD`. The exact cancellation `Q[ξ]=0` requires
`λ=1/q+h₀+(1/q−q)s²/(D l)`, attaining the unsimplified
electric-free bound. This is an eventwise control, not
a constant constitutive choice for all normals or a
reciprocal evolution. A positive pressure addition with
nonnegative contraction on every spacelike normal cannot
do this. The energy cost is in the stated launch frame;
the current, conormal and detector must be boosted jointly.
Analytic deduction after `d928352`.
