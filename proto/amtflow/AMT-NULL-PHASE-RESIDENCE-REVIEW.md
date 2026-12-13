# Independent audit of the periodic residence bound

## Freeze · AT210

Audit the [AT210 draft](AMT-NULL-PHASE-RESIDENCE.md) seen in the
working tree at `c816b8a`. Reconstruct all three scalar currents and
their sources, check the stress cancellation and integrated relative
work including boundary terms, then recompute detector constants,
cutoffs and the small-excursion test. Reject a hidden dependence on
support, absolute phase or a pointwise bound on the other clocks.
Analytic comparison only; no physical admission.

## Verdict · passes as stated

The reviewed draft matches `0e4d3e9`. The work estimate can also
be proved directly in the detector chart: `∫Z ≤ 2𝓔`. The bound
uses a continuous real lift relative to the exterior, even though
the conserved work only needs a bounded periodic coefficient.

### Exact currents and exchange

Use [AT181 conventions](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).
Identify a current with its contraction into the oriented volume form,
so exterior differentiation takes its divergence. Write `h=f−f(X₀)`,
`q=(−1/2,1,−1/2)` in φ,χ,σ order. Since `dφ∧dY=dφ∧dσ`,
the additions U to the three metric currents and the full equations are

    U = (−h F∧dσ, 0, h F∧dφ),
    d(j_i+U_i) = −q_i f′ F∧dφ∧dσ.

Indeed, moving each varied gradient to the front gives opposite signs.
Subtracting `dU` using closure and `dX=q·d(φ,χ,σ)` leaves respectively
`f′ F` wedged with `dχ∧dσ, dσ∧dφ, dφ∧dχ`. The gauge variation
gives the same factor f′ multiplying the AT181 gauge source, since
`−dX∧dφ∧dσ=dφ∧dχ∧dσ`. Thus the five-slot force identity cancels
all four components pointwise. No derivative of f′ enters the stress.

In `−dΣψ_i(j_i+U_i)` the explicit source contributes
`x f′ F∧dφ∧dY` since `q·ψ=x`. The U gradient terms contribute
`h F∧(dψ_φ∧dσ−dψ_σ∧dφ)`, or
`h F∧(dψ_φ∧dY+dφ∧dY)`. This checks both coefficients in M:
`|F| |dψ|≤d²/2≤Z`, `|dY|≤√2 |dψ|`, `|dψ_φ|≤d_*`.
Also `|U|≤√2 (1+d_*) |F|/2<2d` for nonzero d.

### Integrated work

The summed U is `−h F∧dY`. Subtracting the common current from
translation energy therefore **adds** `h F∧dY`, whose temporal
component is `−h b·∇Y`. The change back to f integrates to zero:
`Y−Y₀∈L⁶` with gradient in L² is approximable in gradient norm
by compact tests (the radial cutoff error is bounded by the L⁶
tail). Pair with divergence-free L² b. This argument need not
assign a finite integral to any individual shift charge.

For a direct check use the relative metric Lagrangian of
[AT187](AMT-NULL-PUMP-CORE.md#2-relative-currents-and-an-energy-qualification).
Its remainder N after quadratic order obeys
`|N|≤Kd³/6, |∂N|≤Kd²/2`. Hence

    |H_tan−Z| = |(a_i,E)·∂_(a_i,E) N−N|
              ≤ 2Kd³/3 ≤ Z/96,
    |f b·∇Y| ≤ √2 Z/4.

Here `Kd_*≤1/128` and the original [AT193](AMT-NULL-PHASE.md)
coefficient is used. Thus `Z/2≤H_rel≤2Z`. The relative metric
flux `Σa_i k_i−E×B` and the added three-form flux are O(d²).
The spatial cutoff error on a finite time interval is bounded by
a constant times its duration times `sup ∫Z` divided by cutoff
radius. Taking the radius to infinity proves conservation before
using coercivity for a time-uniform bound.

### Detector margins and tails

In the [relative translation formulas](AMT-NULL-RESIDENCE.md#1-subtract-the-clock-at-the-action-level)
sum all scalar products over clocks. The trace error costs at most
`3|N|+4d|∂N|` (net magnetic coefficient two), momentum error at
most `2d|∂N|`, and scalar contraction error `d|∂N|`. Together
these cost at most `4Kd³≤8Kd_* Z`. The quadratic bulk is
`Z−c′·p₂`, with `3|Σa_i g_i|≤√3 Σ(3a_i²+|g_i|²)/2` and
`|E×b|≤Z`. This leaves at least β Z before the phase cost.
For `|κ x|≤β/8`, `M≤√2(2+3/64)β/8<β/2`. Otherwise the
excess is integrable on finite windows by `‖x‖₆ ‖d‖₁₂/₅²`,
uniformly finite by Sobolev and interpolation. No such estimate
turns periodic boundedness of f into boundedness of `x f′`.

For the flux bounds, `|L_rel|≤2d²`, `|∂L_rel|≤4d` for the metric
part. In operator norm the stress costs at most `2d²+2d|∂L_rel|`
by Cauchy–Schwarz on its products, and momentum at most
`d|∂L_rel|`. The combined scalar current costs at most `6d`
including U. Thus `20ρZ+12|ψ|d` suffices for the moving flux.
Summed [weighted Hardy](AMT-NULL-RESIDENCE.md#3-the-clock-need-not-be-square-integrable)
gives `∫w |ψ|d/ρ≤4∫w d²≤8∫w Z`. The weight costs
`116β/1024<β/4` times the full weighted integral. Outside `2T`
that integral is at most `2𝓔(R/T)^δ` per slice. On the cutoff
annulus `ρ/T≤4`, so unweighted Hardy gives the same order for
the cutoff derivative. For endpoints pull out
`sup_{ρ≤4T} ρw≤4T(R/T)^δ` and apply unweighted Hardy again.
The remaining bulk controls the ball since `w≥2^(−δ/2)` there.
This proves the stated mean bound, not pointwise decay or a
sufficient condition for binding.
