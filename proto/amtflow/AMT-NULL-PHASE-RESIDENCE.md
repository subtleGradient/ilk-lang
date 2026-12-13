# Can a deforming core persist without a large relative phase excursion?

## Freeze AT210

Revisit [AT187](AMT-NULL-PUMP-CORE.md) in the periodic
comparison. Seek a moving detector bound below sound
controlled by relative clock values, independent of
preparation size, high derivatives, and common clock
offset. Use the conserved improved work and exact
source cancellations. Test the case of excursions
through many periods separately from small oscillations
about an arbitrary exterior phase. Analytic only.

## Result · a persistent slow core must sample a substantial phase response

The periodic comparison has a necessary condition for
positive time-averaged residence, regardless of support
size. Only the excursion of X from the exterior enters
the new condition. Neither the other difference Y nor
the common clock value needs a pointwise bound. The
condition is on an actual phase lift, not the distance
to the nearest multiple of the period.

### 1. A quantitative detector statement

Use the rest chart, d, Z and K of [AT187](AMT-NULL-PUMP-CORE.md#1-quantities-in-the-exterior-clock-chart).
Take a smooth solution of [AT193](AMT-NULL-PHASE.md)
with finite work, locally bounded slice integrals of Z
and exterior constants chosen so `ψ_i=φ_i−t−const_i`
are L⁶ representatives. Let `X₀` denote the corresponding
exterior X. Write `d_* = sup d ≤1/64` and set

    x=X−X₀,     f̃=f(X)−f(X₀),
    M(X)=√2 [(1+d_*) |f̃+x f′(X)| + d_* |f̃|].

For a detector moving at speed at most v and a fixed
`0<β≤1` require

    √3 v + 128 K d_* ≤ 1−β.

Let `𝓔` denote conserved integrated relative work.
For every `T≥R>0`, `δ=β/1024`, detector center c(t),

    (1/T)∫₀ᵀ ∫_{|y−c(t)|≤R} Z dy dt
       ≤ C(β) [ 𝓔 (R/T)^δ
           + (1/T)∫₀ᵀ ∫ (M(X)−β/2)₊ Z dy dt ].

In particular `|κ| sup |x|≤β/8` suffices for vanishing
long-time average since `|f̃|≤|κ x|`. For the sine,
this allows the phase angle to vary by `β/(8a)`
about **any** exterior angle. The excess integral
prices large excursions only where perturbation work
is present. It need not be small if X winds many
times even though f is bounded.

### 2. The scalar multiplier must use the full currents

Replace f by f̃ in the action; the constant difference
is a boundary term by closure. It does not change the
integrated improvement since `∫ b·∇Y=0` by solenoidality
and the L² pairing with gradients. For the work bound
use the original representative: [AT193 §2](AMT-NULL-PHASE.md#2-bound-the-metric-dependent-work-even-with-large-common-boosts)
and the small chart give `∫Z≤C 𝓔` uniformly. Indeed
`φ_it=√(s_i²+|g_i|²)` so the squared rate deviations
are bounded by a constant times `(s_i−1)²+|g_i|²`.
The relative energy flux is integrable by quadratic
vanishing at rest including the bounded improvement
`f F∧dY`. Cutting off in space gives conservation
on each finite interval.

Let `j_i^μ` be the metric-dependent scalar currents
with rest temporal constants subtracted. Put

    L_top d⁴y=−f̃ F∧dφ∧dY,
    J_i^μ=j_i^μ+∂L_top/∂(∂μ φ_i).

Then `∂μ J_i^μ=∂L_top/∂φ_i`. Use the same relative
momentum and stress as [AT187 §3](AMT-NULL-PUMP-CORE.md#3-moving-virial-and-the-cost-of-the-source)
since the interaction has zero Hilbert stress and its
reciprocal forces cancel. In the virial density and
flux use `−Σ ψ_i J_i^μ` in place of the raw scalar
term. Relative to the metric-only bulk the extra
contribution is minus the variation of L_top under
`δφ_i=ψ_i`. In four-form notation it is exactly

    (f̃+x f′) F∧dφ∧dY + f̃ F∧dψ_φ∧dY.

The undifferentiated multiplier of f′ is x alone.
Using Euclidean form norms in this chart,
`|dY|≤√2 (Σ|dψ_i|²)^(1/2)`, `|dφ|≤1+d_*`,
and `|F| (Σ|dψ_i|²)^(1/2)≤Z`. Thus the absolute
cost is at most `M(X) Z`. This includes the variation
of both gradient slots; merely substituting a variable
slope in a conserved shift charge would miss terms.

### 3. Tail and endpoint estimates

The metric-only bulk is at least `β Z` by the
AT187 exact Taylor bound. Together the bulk is at
least `β Z/2−(M−β/2)₊ Z`. On any finite window the
excess is integrable since `x∈L⁶` and bounded L²
state entries are also in `L^(12/5)`. The additional
scalar currents have combined Euclidean norm at most

    |f̃| |F| (|dY|+√2 |dφ|) ≤ 2d

by `|f̃|≤2a≤1/2`. Hence the moving virial flux minus
detector velocity times density costs at most
`20ρ Z+12 |ψ| d` with `ρ=√(R²+|y−c|²)`. Apply the
[weighted Hardy estimate](AMT-NULL-RESIDENCE.md#3-the-clock-need-not-be-square-integrable)
to the three L⁶ representatives with `w=(R/ρ)^δ`.
The weight derivative costs at most
`(20+12·8)δ ∫w Z`, less than `β∫w Z/4`.
As in AT187 the cutoff from `2T` to `4T` costs
`C 𝓔(R/T)^δ` per unit time by unweighted Hardy;
the endpoints cost `C T 𝓔(R/T)^δ`. The portion of
the weighted integral beyond `2T` costs at most
`C 𝓔(R/T)^δ` per slice. The weight on the detector
is at least `2^(−δ/2)`, giving the claim.

One cannot independently wrap x at each point in this
calculation: the derivative of that multiplier would
not be dX across a period cut. No assertion of binding
follows from large phase excursion. This leaves rapid
cores, sparse returns and strong or unresolved histories
open. The norms and detector refer to the same exterior
apparatus under joint boosts. Analytic deduction after
`4cb5e69`.
