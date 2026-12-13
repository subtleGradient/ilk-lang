# Independent check of AT94

## Analytic freeze · 2026-12-13

Review [AT94](AMT-ROTATION-YUKAWA.md), working blob
`54ab63c68c15baf3d005bf741fcf76f66733546b`. Accept only if:

1. The stated one-slice bounds give the exponential source margin for
   every strictly subgap top frequency, with lower modes included.
2. Kernel remainders and the free recurrence justify every order used
   on an open patch, without extra differentiability or radial assumptions.
3. The patch contradiction uses local identities on their valid domains.
   Take the [AT93](AMT-ROTATION-TAIL.md) angular winding step as a
   separate dependency.
4. Zero far amplitude cancels all relevant complex poles and yields
   arbitrarily fast exponential decay without a loss that stalls iteration.
5. The commutator, measure, Hardy constant and cutoff limits force zero
   under those bounds.

Record any failed implication and the weakest repair found. Mathematical
comparison only; no threshold extension, physical admission or campaign.

## Verdict · all five checks pass

Given the [AT89 reduction](AMT-ROTATION-LONGITUDINAL.md) and the
AT93 angular implication (transport forces analytic A to
vanish), the strict subgap exclusion follows. No extra tail assumption
is needed. The proof gives no exclusion at `κ=0`.

### 1. Source margin

On the specified slice `g=1−a|X|²>2/3` bounds X. A unit difference
quotient and the Hessian bound then bound its gradient. Disjoint fixed
balls around peaks contradict L², so X tends uniformly to zero. More
precisely, with `m=sup_{B₁(x)}|X|` small, use step `√m` in each
coordinate to get `|∇X(x)|≤C√m` (trivial for m zero). Both terms
`X ∇²X` and `∇X ∇X` in the Hessian of g are thus `O(m)`. The same
bound holds for each fixed mode matrix since g stays away from zero.

For each transformed mode, Y and `ΔY` are in L², giving global H²
by Fourier transform. Expanding the weighted gradient square in AT94
leaves exactly the negative `|∇log h|²` term. The exterior real part
costs at most `‖M‖ |hY|²`, even for this non-Hermitian matrix.
Absorption leaves at least
`(κ_ν²−μ²)/2` there. On nested fixed balls, interior H² controls
the supremum, hence the L⁴ forcing, hence interior W²,⁴ and C¹ norms
by the outer L² norm. No derivative of M enters.

The finite reconstruction costs one spatial derivative and fixed
frequency factors. Thus `m=O(exp(−μR))` for every `0<μ<κ`, also
with lower modes. Reusing the slice estimate gives this rate for M
and twice this rate for the top source. For example `μ=3κ/4` already
gives a strict margin.

### 2. Kernel check

Put `t=1/R`, `s=n·y`, `q=|y|²−s²`. Direct expansion of `4π K/u`
gives `exp(κs)` times the polynomial

    1 + (s−κq/2)t + (s²−q/2−κs q+κ²q²/8)t².

On `t|y|≤1/2` use `(2s−t|y|²)/(1+|n−ty|)` for the exponent
argument before multiplying by κ. It is at most `|y|`; its derivatives
and those of the prefactor cost only polynomials in `|y|`. For a
normalized kernel H the normalized gradient is

    ∇(uH)/u = −(κ+t)n H − t² n ∂t H + t ∇_S H.

Taylor expansion of this expression has the same integrable
third-order error bound. On the complement retain `exp(−δ|y|)`
after using `R≤|x−y|+|y|` with source rate `κ+δ`. Half this surplus
beats every power of R; the rest integrates uniformly against either
kernel singularity by splitting at unit distance. The omitted
coefficient tails obey the same estimate.

For fixed y, `R(Δ−κ²)(uH)=exp(−κR)(H_RR−2κH_R+R⁻²Δ_S H)`.
Matching powers in the analytic kernel gives
`2κ(j+1)D_{j+1}=−[Δ_S+j(j+1)]D_j`. This yields both AT93
coefficients before integration, avoiding second differentiation of
the convolution. The weights and their first derivatives change the
normalized expansion only by exponentially small errors.

### 3. Patch test

The divergence row gives `F=iκ(n·A)/ω`; the normal electric
component is `i(n·A)/ω`. The axis row therefore has the stated
factor two. A nonzero normal component would force A radial and
then `F A=0`, a contradiction. Hence A is tangent and null and the
scalar recurrence gives `F=G=J=0`, including `∇W=O(u/R³)`.

On `A≠0` the tangent connection preserves its null line. Thus
`A·B=0`; writing `D=div_S A`, the normal part of B is `nD/κ`.
Only this part contributes to `A·Δ_S B`, giving `2A·∇_S D/κ`.
The disputed coefficient is consequently `(D²−A·∇_S D)/κ²`.
If nonzero, shrink to a connected cap with closure inside its nonzero
set and `A≠0`. The uniform error gives a lower bound `c u²/R²`
throughout the exterior cone. Even a single point there with `W≠0`
would give `|Z·Z|≤|Z||∇W|/ω≤C u²/R³`, impossible beyond a common
radius.

Now W vanishes on an open region. Stationarity of g decouples the
linear mode rows there, and no lower pair reaches twice the top
frequency. Hence both weighted divergences vanish and `curl Z=λ Z`
locally by the axis row. As in [AT84 §2](AMT-ROTATION-HARMONIC.md#2-ellipticity-of-polarization-is-not-an-escape-on-a-regular-level),
dotting the curl equation with Z yields `(gλ)²=ω²−g²` and
`∇(gλ)×Z=0`. Differentiation makes `∇g` parallel to Z, while the
divergences give orthogonality. Non-nullity forces constant g on the
cone. Its limit one forces all physical entries zero there at all
times, contradicting nonzero Z. This proves transport on `A≠0`
without controlling the zero set of W or imposing `∂R g≠0`.

### 4. Division and iteration

With zero amplitude, `hat f(iκn)=0`. Near any such point solve the
quadric for one nonzero coordinate. The other two run over an open
imaginary rectangle on the sphere; apply one-variable uniqueness
twice. On the quadric the path `p↦t p` with q rescaled to length
`√(κ²+t²|p|²)` stays in the tube and reaches the connected sphere.
Thus the restriction vanishes everywhere there. The denominator is
a local holomorphic coordinate since its gradient `2ξ` never vanishes
on the quadric. Factoring out this coordinate removes every pole.

On smaller closed tubes the quotient is bounded on compact sets and
`O(|Re ξ|⁻²)` at infinity, square integrable in three dimensions.
Against a compact smooth test φ the shifted inverse pairs G at
`ξ+iη` with `hat φ(−ξ)`. Moving back to the real plane replaces
the latter by `hat φ(−ξ+iη)`, giving the **positive** weight
`exp(η·x)`. Intermediate coordinate shifts stay within the tube.
Choose `β<|η|<b` and finitely many directions so the maximum of
`η·x` dominates `βR`. Plancherel gives the claimed radial bound.
With M fixed at rate `μ=3κ/4`, any pointwise rate α for Y starting
at μ gives source rate `α+μ>κ`; the same source integral still
vanishes. Division and local estimates recover `α+μ/2` for Y and
its gradient. The gain never shrinks.

### 5. Final estimate

Multiplication by R is unitary from spatial volume to `dR dΩ`.
There `B*=−B`, so the cross term is `[A,B]` and only the angular
coefficient contributes: `−2τ ∂R(R⁻²)=4τ/R³`. For positive τ
the squared norm thus dominates `4τ²‖h_R‖²`. Integrating
`−(1/R)' |h|²` by parts and applying Cauchy gives Hardy with
constant two, leaving exactly `τ‖h/R‖` after taking square roots.

At fixed τ an outer cutoff costs only Y and its first derivatives
on a receding shell, vanishing by §4. With inner cutoff χ as in AT94,
the estimate becomes

    (τ−sup R‖M‖) ‖exp(τR)χY/R‖₂ ≤ C_ε exp(2τε).

Restrict to `R>2ε` and divide by `exp(2τε)`. The remaining weight
is at least one, so `‖Y/R‖₂` there is zero as τ grows. Send ε to
zero last. Neither a uniform inner cutoff cost nor a separate unique
continuation theorem is required.
