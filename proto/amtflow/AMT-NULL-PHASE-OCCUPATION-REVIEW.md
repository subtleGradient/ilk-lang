# Independent audit of AT211 phase occupation

## Freeze

Reconstruct the signed multiplier from the [AT210 identity](AMT-NULL-PHASE-RESIDENCE.md)
and check [AT211](AMT-NULL-PHASE-OCCUPATION.md) against it. Require both
gradient slots, the source sign, pointwise error and absorption constants,
weighted boundary and cutoff control, and the fixed-arc limit. Probe uniform
occupation and distinguish exact from leading signs, local from global
work, and necessary conditions from dynamics. Analytic only.

## Verdict · passes with the stated fixed-arc qualification

Reviewed AT211 working-tree blob `b4aea638d63ab09b8f4df0504b02ef89bdfb4048`
after freeze `76377ec`. The positive lower bound is for the full signed
contraction in the specified exterior subtraction. It is not a positive
lower bound for phase speed or a count of traversals.

### Sign and size

Write `h=f−f(X₀)` in the [periodic action](AMT-NULL-PHASE.md).
Since `dφ∧dY=dφ∧dσ`, varying the two gradients gives three-form
currents `(-h F∧dσ, 0, h F∧dφ)` in φ,χ,σ order. Their projection
along `n/N` is **positive** `h F∧dY/3`. The explicit derivative of
the action is `−n f′ F∧dφ∧dY`. Thus in `−div(η·J)` the source gives
`+U f′ F∧dφ∧dY`, while the change from differentiating η gives
`+r J_n·dX = −r L_X`. As a sign control, `r=1` sets U to zero and
projects the X direction out of both η and its derivative.

The mean condition makes U periodic for either sign of κ. Integrate
from the exterior point over at most one period: the positive and
negative derivative masses agree and each is at most `2πa/|κ|`.
Outside the signed term the remaining four-form is

    F∧[(h+U f′) dφ + h dψ_φ]∧dY.

Using `|F||dψ|≤Z`, `|h|≤2a`, `|f′|≤|κ|` and `d_*≤1/64` costs
less than `12a Z≤3β Z/8`. No derivative of r enters.

The [metric Taylor estimate](AMT-NULL-PUMP-CORE.md#2-relative-currents-and-an-energy-qualification)
costs `K d²/(2√N)` in the projected current, and the projected
three-form costs at most `d²`. Contracting even `(K+1)d²` with
`√N d` costs at most `4√N K d_* Z < 6 K d_* Z` for nonzero state.
The absolute quadratic part is bounded by `Σ(|g_i|²+3a_i²)≤2Z`
by projection. Since `K d_*≤1/128`, the full `3Z` bound follows.
Time-only X has nonpositive quadratic sign; the integrated error
still carries r and cannot simply be absorbed uniformly in arc length.

### Weight, endpoints and quantifiers

Set `H=‖r‖∞≥1`. The derivative of η with respect to ψ is
`I−r nnᵀ/N`, so exterior normalization gives even `|η|≤H|ψ|`.
With the [AT210 work and flux estimates](AMT-NULL-PHASE-RESIDENCE.md#3-tail-and-endpoint-estimates),
the metric currents cost at most `6d` in the moving combination
and the extra currents at most `2√(1+v²)d`. Weighted Hardy on ψ
and Cauchy–Schwarz give `∫w |ψ|d/ρ≤4∫w d²≤8∫w Z`.
Even using `3+H`, the derivative coefficient divided by β is
`(308+96H)/(4096(1+H))≤202/4096<1/8`.

On `2T≤ρ≤4T`, cutoff derivatives cost `O(1/T)` including motion,
and `w≤(R/T)^δ`. Unweighted Hardy therefore bounds their slice
cost by `C_H 𝓔(R/T)^δ`. At endpoints use `ρw≤4T(R/T)^δ` on the
support for the same bound after division by T. Extending the bulk
requires absolute tail control on **both** terms: `|r L_X|≤3H Z`
and `∫Z≤C𝓔` suffice. This also pays for Hardy using the full slice.
The margin `β−β/2−β/8` covers the claimed `β/4`.

At fixed r and R the endpoint error vanishes. The detector gives
weighted signed liminf at least `βm/8`; dividing by `3H≤12π/L`
gives the stated `βmL/(96π)` for whole-space Z. A fixed B with
`3H C𝓔(R/B)^δ<βm/16` leaves positive signed mean inside B, not
necessarily inside R. Neither this B nor the convergence is uniform
for shrinking arcs.

For an algebraic control take the angular distribution of Z uniform
at each detector radius, with signed measure equal to that measure.
Then every radial weighting still gives `∫w r L_X=∫w Z` in this
measure model. Uniformity only after integrating out radius would
not justify this step. The inequalities alone permit this example;
it supplies no field solution, recurrence, winding or physical
admission. All estimates use the jointly transformed exterior apparatus
and the weak subacoustic hypotheses of AT210.
