# Independent check of the null-wave exclusion

## Analytic freeze · AT203

Audit [AT203](AMT-NULL-PHASE-LOAD.md), working blob
`177206cdc69f906b1c2d684b2719e21e8c3ad031`. Use the
[changed comparison](AMT-NULL-PHASE.md) under
[relativistic admission](../../.tasks/task-shatter-relativity.md).
No simulation or source-law admission.

* Reconstruct the signed current, constraints and electric wave data
  through overlap. A missing electric polarization invalidates the test.
* Track the quantifiers inherited from [AT202](AMT-NULL-PHASE-RELEASE.md),
  the rotation of both fields, profile normalization and compact exterior.
* Recompute the exact invariant, coefficient and slack with finite-time
  nonlinear errors. State what is selected in advance of varying the
  amplitude and what remains unproved.

## Verdict · passes for a selected pair and a finite window

The frozen blob is the version in `259bfed`. The strict magnetic
margin excludes a null field at the selected event. The detector
helps design the second bump; it is not a prediction for the
original bump.

### Source and electric data

Use [the oriented equations](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
with the [periodic coefficient](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances).
Write `y=σ₁−φ₁`. Since `dφ=dσ=dt` on the background, the variation of
`f′ dφ∧dχ∧dσ` is `dt∧m dx∧dy`, with `m=∂x f(χ−t)`. Both the variation
of f′ and the time part of dχ drop out. Moving the time index past the
free spatial index gives `(f′J_sp)₁=−m x̂×∇y`; the charge variation
vanishes. The metric interaction `R/(1−W)` starts at fourth field order,
so the linear efforts are Maxwell's. Hence

    ∂t E₁ = −curl b₁ + m x̂×∇y,    ∂t b₁ = curl E₁.

The source is divergence free because `m x̂` is a gradient. Gauss gives
`div E₁=0`, so `−curl curl E₁=ΔE₁`. The time derivative acts on the
whole source. Its x component vanishes through overlap, and zero initial
field and spatial gradients give zero electric displacement and velocity
data for the wave equation. Thus `(E₁)_x=0` in the planar problem.
This last step need not hold throughout a transverse taper.

### Selection and compact realization

The [AT202 estimate](AMT-NULL-PHASE-RELEASE-REVIEW.md#observable-and-nonlinear-quantifiers)
gives an event on **at least one** pulse, not a choice of side.
For each target pick B, then T and that event using P alone. The affine
half turn has linear part `Q=diag(1,−1,−1)` and fixes the event.
It preserves the planar background and orientation. Each vector response
there becomes Q times its old value, so averaging applies `(1+Q)/2`
to both. This keeps the signed magnetic x value and removes both
transverse electric components. The preceding wave argument is essential:
the rotation alone would keep any longitudinal electric field too.

If P has transverse radius S, finite propagation gives `|z*|≤S+T`.
The rotated support lies within `S+2|z*|` of the old axis. About the
event axis both supports fit `S+|z*|`. Use either radius plus more
than `2T` for the flat interior, increasing it as needed for
[smooth continuation](AMT-NULL-PHASE-RELEASE.md#4-from-the-projection-to-a-finite-compact-experiment).
The detector then inherits the planar variation exactly. There is no
seed-independent cutoff error. Initial Gauss still holds. The pair may
overlap; positivity and averaging give `1/2≤‖P*‖∞≤1`, with no growth
in derivative norms from translation. The event, profile and cutoff
are fixed before varying δ.

### Exact load and scope

On that fixed smooth window take `C_T |δ|≤B/4` within the continuation
range. Then `|b|≥3B|δ|/4`, `|E|≤B|δ|/4`, so `−I≥B²δ²/4`.
For the positive [reciprocal cone prescription](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction),

    1−q = (I²+J²)/(1+q) ≥ B⁴δ⁴/32.

Indeed `I=−δ² b*²/2+O_T(|δ|³)`, `J=O_T(|δ|³)` and `1+q=2+O_T(δ⁴)`,
giving `b*⁴/8` as the quartic coefficient. For `B⁴>32K` the strict
margin survives small smooth profile changes on fixed compact support:
the linear event values and peak norm vary continuously, and the
quadratic field error can be absorbed by reducing the amplitude.

Only the numerator is intrinsically scalar; carry the bath, initial
slice and detector together when comparing rate norms. R enters the
action, but q bounds the signal cone; this calculation does not measure
a characteristic speed. The denominator omits χ work of order `e²R_cut²`
for taper scale `R_cut`. The growing coefficient gives neither a
uniform positive load as the seed vanishes nor persistence, trapping
or a source-AMT formation result.
