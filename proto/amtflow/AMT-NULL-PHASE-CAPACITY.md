# What launch work is necessary for persistent slow residence?

## Freeze AT212

Combine [AT210](AMT-NULL-PHASE-RESIDENCE.md) with
a sharp three-dimensional capacity estimate for the
unwrapped phase at bounded spatial gradient. Express
the obstruction through conserved relative work and
the smooth weak chart, not a presumed support radius.
Check the best scalar constant, constrained near-extremizers,
and the gap between a cost and a formation prediction.
Analytic only.

## Result · a size-independent launch-work obstruction

Let `x=X−X₀` be the unwrapped excursion and `N=3/2`
the squared length of the contrast row `n=(−1/2,1,−1/2)`.
Under the [AT210 hypotheses](AMT-NULL-PHASE-RESIDENCE.md#1-a-quantitative-detector-statement)
define `L=sup_t ‖∇x(t)‖∞`, `ε₀=4 K d_*/3≤1/96`.
Positive upper long-time mean Z in a fixed-radius
detector of the indicated speed requires

    𝓔 L > π (1−ε₀) β³ / (1536 N |κ|³).

Here `𝓔` is conserved relative work. In particular a
necessary condition stated without measuring L uses
`L≤√N d_*≤√N (1−β−√3 v)/(128 K)`. Inserting this
upper bound in the **left** side gives a weaker test
in terms of launch work and the chosen regular regime
alone. It does not predict that the regime persists.

### 1. Sharp scalar capacity on three-space

For a Lipschitz L⁶ function u with square-integrable
gradient and `‖∇u‖∞≤L`, the exact inequality is

    L ∫ |∇u|² ≥ (2π/3) ‖u‖∞³.

If L zero then u zero. Otherwise choose any center
with value A positive after changing sign if needed.
Along almost every radial ray u tends to zero: the
tail derivative is absolutely integrable by weighted
Cauchy–Schwarz with `∫₁^∞ r⁻² dr`, and the L⁶
condition fixes the limit. Write `v=−∂r u`, so
`∫₀^∞ v dr=A`, `|v|≤L`. The minimizing profile for
`∫ r² v² dr` is

    v₀=L for r≤b,      v₀=L b²/r² for r>b,      b=A/(2L).

Indeed `∫v₀=A` and `(r²v₀−L b²)(v−v₀)≥0` everywhere.
Expand the square and integrate, using the equal
integrals. The minimum is `4L² b³/3` per ray.
Integrate over solid angle and discard nonnegative
tangential energy to obtain the claim. Equality is
attained in the Lipschitz class by `u(r)=∫ᵣ^∞ v₀`.
The corner at the origin is a variational extremum,
not an allowed singular physical launch.

### 2. The pump cannot subsidize this gradient at quadratic order

The [audited work estimate](AMT-NULL-PHASE-RESIDENCE-REVIEW.md#integrated-work)
gives `H_tan≥(1−ε₀) Z`. The improvement couples b
to `∇Y`, whose clock-index row is orthogonal to n.
In particular

    Z ≥ |∇x|²/(2N) + |∇Y|²/4 + |b|²/2.

The absolute improvement is at most `√2 a` times the
sum of the last two terms. Since `√2 a<1−ε₀`, the
first term survives in full with its tangent factor:

    𝓔 ≥ (1−ε₀) ∫ |∇x|²/(2N),
    ‖x(t)‖∞³ ≤ 3 N L 𝓔 / [π (1−ε₀)].

Thus failure of the strict necessary inequality above
ensures `|κ| sup |x|≤β/8`, which by AT210 bounds the
detector mean by `C(β) 𝓔 (R/T)^(β/1024)` and excludes
even positive limsup. One can strengthen the work test
for a given exterior phase by replacing `β/(8|κ|)`
by any radius on which the exact AT210 cost M is at
most `β/2`. No constant forcing or small denominator
is used.

### 3. Sharpness and a non-forming control

At one slice prescribe `ψ_i=n_i u/N`, all rates one
and F zero. The gradients are collinear, Gauss holds,
and Y has no perturbation. Use the radial extremum
with fixed A and small L. To obtain smooth compact
approximants, cut off at radii tending to infinity
relative to b and mollify on a scale tending to zero
relative to b. In coordinates rescaled by b the tail
is proportional to inverse radius, so the discarded
gradient energy fraction and the cutoff derivative
cost are `O(b/R_cut)`. Mollification converges in
gradient L² and uniformly, with maximal slope tending
to L by convergence at any fixed inner nonzero radius.
The exact clock work is `∫ |∇u|²/(2N)` up to relative
error at most `4K L/(3√N)` by the same Taylor estimate.
Hence the cost of reaching a phase level on a slice
is asymptotically sharp in this weak regime.

These data also show why this is not a formation
criterion: φ and σ have identical gradients and rates,
so zero skew remains exact under their common scalar
evolution while smooth. The extremizers do not
demonstrate access from rate-only data, matched
individual charges or long residence. The launch work,
gradient and detector refer to the same physical bath
under joint boosts. Analytic deduction after `eef4f75`.
