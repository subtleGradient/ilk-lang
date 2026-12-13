# AT249 · independent scale audit

## Freeze

Review [AT249](AMT-NULL-TWO-SCALE.md), working-tree blob
`6916fb7259dffcab648d466be61e06a753f0c82d`. Reconstruct both actions'
active dilation, including the bath, constraints and reciprocal terms.
Reject a mismatched power, an unjustified mass identification or a
topological invariant that actually fixes a dimensional integral. Test
the basin quantifiers against multiple survivors, fixed charges and
finite tolerance. Exact analysis on the smooth domain only, under
[relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for both actions, with a quantifier clarification

An open basin cannot confine **all selected nonzero values** to a
fixed countable spectrum. If the claim instead asks only for *some*
survivor on the list per launch, the same conclusion follows for
countably many candidates per launch. Equivariance alone does not
settle that weaker claim for an uncountable family of candidates.

### Local check

Put `s(x)=x/λ`. In form notation the transformed clocks are λ times
their pullbacks, but the gauge one-form is `λ² s* A` (one inverse
power is already in the pullback). Thus `p,r` are λ times their
pullbacks and `F,K=p∧r,G=F+hK` are λ² times theirs. All their
**components** have weight zero at matched events. This also works
directly for closed forms on the dilated domain. The bath is fixed.

In [AT229](AMT-NULL-TWO-CONE.md) the terms `N_p`, `h M r`, `−h M p`
and `M+N_F` therefore have weight zero. So do both clock derivatives
and the metric variation of [AT235's subtraction](AMT-NULL-TWO-SUBTRACTION.md),
including at K zero by analyticity in `2I(K)`. Closure, Gauss and
current divergences each take one derivative, giving `λ⁻¹`.
Flat rate data have K and F zero, hence zero gauge efforts and spatial
momentum even after rescaling. The action factor `λ⁴` applies on
matched finite regions; no finite absolute bath action is required.
The principal coefficients agree, and a corresponding worldline
has the same tangent per unit proper time but λ times the elapsed
proper time. No continuation through a singularity follows.

### Charges, mass and topology

The directed hypersurface element scales by `λ³`, including on a
detector tube. This gives the same power for the integrated excess
Hilbert stress, shift currents and [AT236 work](AMT-NULL-TWO-VIRIAL.md).
An orbital moment adds one length; a field flux uses only two.
For a conserved, slice-independent excess four-vector the squared
mass thus has weight six. Comparing different slices requires control
of flux at infinity; a matched-slice scaling identity alone needs
only the integral. A core exchanging stress has no such automatic
four-vector interpretation.

As a check, excite one flat clock by a small compact rate f. Its
charge density changes by `3f+O(f²)` from the pressure Hessian;
the excess energy changes by the same linear term while relative
work starts at `3f²/2`. Even with zero momentum, negative f can
give past-directed excess momentum and positive work. Timelikeness
alone does not guarantee positive energy.

For a fixed-exterior state map U the path `U(x/λ^s)`, `0≤s≤1`,
extends continuously at infinity; the scale factors stay bounded
away from zero and infinity for each finite λ. The inverse spatial
motion preserves oriented links. This argument concerns state maps,
not fixed periods of differential forms. A prescribed nonzero flux
would obstruct the path. Taking λ arbitrarily small lowers positive
work within the class without requiring a smooth endpoint at zero.

### Basin check

For compact smooth f the derivatives of order k of `f(x/λ)` have
the factor `λ⁻ᵏ` and common compact support near one, giving strong
continuity in each finite integer Sobolev norm. Hence an open basin
contains an interval of copies. For any selected value `w≠0` of
weight `d≠0`, `λᵈw` is injective there. For the existential reading
above, each pair of an original candidate and a nonzero spectrum
entry allows at most one λ; a countable union still misses copies.
Disjoint positive-work regions of a finite positive measure are
automatically countable. Arbitrarily overlapping windows need not be.

For a positive target the extreme ratio of the cubic orbit is
`(sup λ/inf λ)³`, bounded by `(1+ε)/(1−ε)` if every copy fits.
This does not exclude a narrow open tolerance basin. Fixing a
nonzero charge or launch energy removes the orbit; fixing zero
does not. Neither an absolute mass nor a binding prediction for
the source theory follows from this comparison.
