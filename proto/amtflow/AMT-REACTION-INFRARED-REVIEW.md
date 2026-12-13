# Independent review of the rotational launch cost

## Analytic freeze · AT160

Audit [AT160](AMT-REACTION-INFRARED.md) in the launch bath at exact
coefficient order on ℝ³. Reconstruct the signed minimum by spatial
orthogonality without differentiating an arbitrary lift. Check the
one-sided surplus argument, mixed spacetime jets, a finite failing
dilation, and the duration and energy assumptions against
[AT49](AMT-ROTATION-INERTIA.md). Test the signs with diagonal storage,
constant changes of curl rates and a primitive restoring term, including
local flux and compact signal support. Reject a result needing uniform
lifetime, a preferred lift or positivity of the jet form. No numerical
tolerance, simulation or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes as a necessary launch test

[AT49](AMT-ROTATION-INERTIA.md) compares an initially bounded,
nonincreasing energy dominating a positive multiple of `‖r‖₂²` with
an `L²` cost at time `LT` for fixed `T>0`. It need not specify a local
energy formula or a saturated release. AT160 instead fixes the integrated
work identity and the initial surplus and its rate. Even a signed total
energy can fail this test on **every** positive interval for one finite
dilation. Neither argument subsumes the other. The minimum lift and the
massive comparison are shared; the new step is the curvature budget.

### Cost without a lift rate

Write `C=curl`, `R=∫₀ᵗ e ds`. Induction gives `CR=b`; hence
`R_tt=−C²R=ΔR` with data `(0,f)`. At each time `r−R` is curl-free,
thus a distributional gradient on ℝ³. Pairing against smooth compact
divergence-free R kills it, so

    ‖r‖₂² = ‖R‖₂² + ‖r−R‖₂²,
    ‖R‖₂² = ∫ |f̂(p)|² [sin(kt)/k]² dp,    k=|p|.

The second line follows by solving the transformed scalar oscillator
componentwise, with value t for the multiplier at zero. Equality in
the minimum requires `r=R` almost everywhere; no chart access is implied.
Since `R/t→f` in L², the surplus S satisfies
`liminf S(t)/t² ≥ ‖f‖₂²` from the right. Conservation gives
`S=G(0)−G(t)` for `G=‖e‖₂²+J`, smooth by free compact evolution.
Thus `G′(0)=0` by preparation and `−G″(0)/2≥‖f‖₂²`. Saturation alone
on a half-interval would allow a positive linear surplus.

### Scale and a borderline check

Both wave entries scale as `L^(−3/2)` at `(t/L,x/L)`. Volume cancels
the two amplitude factors. A product of jets of orders h and q therefore
contributes `L^(−h−q) G_term(t/L)` even with mixed time derivatives.
Differentiating twice adds `L⁻²`, including when both derivatives hit
one factor. With `B=Σ_j |G_j″(0)|/2` grouped by `j=h+q`, choose
`L=1+√B/‖f‖₂`. Then `B/L²<‖f‖₂²`. This uses derivatives at zero
for that start only. Neither spatial stress nor a common lifespan enters.

For `J=μ‖e‖₂²+ν‖b‖₂²` set `d=1+μ−ν`. Wave energy conservation
gives `S=d‖b‖₂²` exactly. In particular multiplying
[AT159's temporal density](AMT-REACTION-SHEAR.md) by `a/2` gives
`μ=a/4`, `ν=−a/4`, hence `d=1+a/2`. This uses conservation of the
integral, not merely vanishing of its second derivative.

The quoted `d‖Cf‖₂²≥‖f‖₂²` is exact **at second order**. Equality
actually fails for a nonzero compact packet. Put `M_j=∫k^j|f̂|² dp`.
Expanding the two sine squares with finite spectral moments gives

    S−‖R‖₂² = (d M₂−M₀)t² − (d M₄−M₂)t⁴/3 + O(t⁶).

At equality `d=M₀/M₂`, the fourth-order coefficient is strictly
negative: `M₀ M₄>M₂²` since nonzero L² data cannot live on one
frequency sphere. Thus even the minimizing lift overspends immediately.

### Controls

* For `e_t=−u Cb`, `b_t=v Ce` with fixed positive u,v, the speed is
  `√(uv)`, the minimum lift is `v∫₀ᵗ e ds`, and the required curvature
  becomes `v²‖f‖₂²` against the same `O(L⁻²)` supply. At `v=0` the
  released data stay static and the cost vanishes. Changing the derivative
  order also matters: [AT49's induction control](AMT-ROTATION-INERTIA-REVIEW.md)
  uses `r_t=Ce`, so its launch cost scales as `‖Cf‖₂²/L²`.
* For `r_t=e`, `e_t=−Cb−m²r`, the derivative of `m²|r|²` cancels
  `−2m²e·r`. The density `H=|e|²+|b|²+m²|r|²` has flux `F=−2e×b`.
  Since `|F|≤H`, energy on a unit-speed shrinking ball has derivative
  `−∮(H+F·n)≤0`, proving compact domain of dependence for local data
  at `m=1`. Transverse r solves Klein–Gordon with `ω²=k²+m²`;
  `−G″(0)/2=m²‖f‖₂²` for `J=‖b‖₂²`. At unity the entire surplus
  equals `‖r‖₂²` for all times, unlike diagonal equality on the free
  branch. At zero the same J leaves no surplus.

These are bath-frame coefficient identities with bath and initial slice
transported together. The restoring term changes the free equation;
the baseline cone check supplies neither loaded signal bounds nor a
source derivation. No physical run is authorized.
