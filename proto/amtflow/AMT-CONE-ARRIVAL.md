# Can a regular spacelike arrival carry a pressure singularity?

## Freeze AT265

Keep the [AT264](AMT-CONE-SHEETS.md) local current
and launch assumptions. Allow spacelike pressure
singularity graphs. Test the highest support contact
of tilted timelike caps and the velocity forced at
that contact. Seek a necessary rest-energy sparsity
condition using only integrability and one-sided
thickness at the graph. Include the launch plane,
chart selection, and the limits for rough singularities.
Analytic only.

## Result · an ordinary one-sided spacelike pressure front cannot enter

Keep local integrability, the cold launch and the
[flat PP current](AMT-CONE-HOLE.md). Suppose each
point of local essential pressure unboundedness in
the initial cylinder lies on one of countably many
C² spacelike graph patches `t=a(x)` contained in
the closed spacetime **energy support**, relative
to the forward slab. Allow `a=0` as a patch.
Require at almost every spatial point of each patch
that for all sufficiently small fixed `b>0`,

    limsup_{s↓0} s^(−5/2)
       ∫_{|x−y|<b√s} ∫_{a(x)}^{a(x)+s/2} e(t,x) dt dx > 0.    (1)

Here `e=P_c(1−q)` is bounded rest energy, not the
lab energy ρ. Then the open inner light cone stays
cold, without a pressure-tail or boost bound.
For example (1) holds when the future-side q has
a continuous extension with value zero at the
point: e then tends to `P_c`. Only countably many
rational b need be checked, by monotonicity.
The support condition is on the whole local graph,
not just the set of singular points.

### 1. Expose a typical contact, not a chosen exceptional point

Suppose the strict inner region contains positive
spacetime energy. Pick a support point there and
a smooth strict graph cap `f=F(x)−t` as at the
start of [AT263 §2](AMT-CONE-CURVATURE.md#2-construct-the-graph-for-a-specified-strict-event).
Take linear tilts `f_l=f+l·x` in an open small
ball of l so all margins persist. Its maximum H
on the closed energy support in the compact cylinder
is positive, away from the sides and future end.
By support this is the essential upper level on
the loaded set. Let `(a_*,y)` be any contact.

Subtract `δ |x−y|²` from the tilted cap for a fixed
small positive δ keeping the normal strictly timelike.
The new cap g has the same maximum H and the
contact is unique. At loaded points of its layer
`0≤H−g<s` one has

    |x−y|≤√(s/δ),     0≤t−[F(x)+l·x−H]≤s.

Thus the layer shrinks to the contact. With
`μ=ρ+p`, `N=S(dg,dg)`, the [AT262 ramp identity](AMT-CONE-QUANTILE.md#1-change-the-mass-used-to-order-the-layers)
implies

    ∫_{H−g<s} N ≤ C s ∫_{H−g<s} μ.                         (2)

The integral is within the cylinder; only loaded
points contribute. The same identity applies if
the contact is at launch, since both initial
pairings vanish. If pressure were locally essentially
bounded there, `N≥c μ` by the timelike normal test,
contradicting (2) for small s. Thus **every**
contact for every tilt is singular. Moreover
the μ-weighted mean of `|w−∇F(y)−l|²` is `O(s)`
by the [velocity completion](AMT-CONE-CONCENTRATION.md#1-a-timelike-cap-measures-velocity-mismatch-as-well-as-rest-energy)
and the spatial radius above.

On a supporting patch through the contact,
`F(x)+l·x−a(x)` has a local maximum at y, hence

    l=∇a(y)−∇F(y).

On each patch this map of y is locally Lipschitz.
Thus images of exceptional spatial null sets
have zero three-volume in tilt space, by countable
compact exhaustion. Since the patches are countable
we can choose l avoiding all such images at once.
This is why smoothness of the support graph, not
an assumption that a particular highest point is
typical, is used.

### 2. Integrability forces vanishing mean rest energy there

Besides the exceptions in (1), on each patch discard
the null set not having the following property for
every fixed finite C₁,C₂:

    ∫_{|x−y|≤C₁√s} ∫_{|t−a(x)|≤C₂ s} μ dt dx = o(s^(3/2)).

To prove it, extend μ by zero before launch and
use the spatial Lebesgue differentiation theorem
on `m_j(x)=∫_{|t−a(x)|<1/j} μ dt` for all positive
integers j. At typical y these functions are finite
and decrease to zero by absolute continuity of the
time integral. Bound the shrinking integral by
the integral of each fixed m_j for s small, divide
by the spatial ball volume, then send j to infinity.
No uniform estimate on traces of p is imposed.

At the selected contact,
`0≤a(x)−[F(x)+l·x−H]≤C₃ |x−y|²` locally by the
maximum and equal first derivatives. The loaded
layer in §1 lies in just such a shrinking cylinder.
Its μ mass is therefore `o(s^(3/2))`. By (2) and
`N≥c e` the integral of e in the layer is
`o(s^(5/2))`. But for `(C₃+δ)b²<1/2` that layer
contains the entire forward region in (1), up to
null boundaries. This is a contradiction. In fact
the same proof gives zero normalized integral also
on a sufficiently thin **past** side when a is
interior: loaded points automatically have `H−g≥0`.

Thus no such incursion exists; the [slice argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
applies again. At contacts the limiting material
velocity selected by the cap is `∇a(y)`, strictly
sublight, although the sheet itself is spacelike.
This statement concerns an energy-weighted mean,
not pointwise convergence or an imposed interface
law. The graph and spacetime volumes are specified
in the launch apparatus, jointly transformed under
boosts. The proof does not treat dense arbitrarily
sparse pressure spikes whose rest-energy fraction
vanishes, or a general nonsmooth support envelope.
Analytic deduction after `302e9f2`.
