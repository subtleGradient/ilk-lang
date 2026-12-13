# AT124 · Independent residual sign audit

## Freeze

Review [AT124](AMT-OPTICAL-RESIDUAL-SIGN.md), working-tree blob
`bb6ed41c8e2e755867b9f5d5b4168f66cbd951ab` after `97d8d4a`,
against [AT123](AMT-OPTICAL-RESIDUAL.md). Analytic only, positive
a and κ, fixed inertial bath. Apply the [source distinctions](RELATIVITY.md)
and [admission boundary](../../.tasks/task-shatter-relativity.md).

Rebuild the operator from the curl equations. Reject a planar proof
that assumes its clock bound, loses a characteristic coefficient or
needs uncontrolled boundary data. Compute the circle acceleration
directly from the initial rates, checking cancellation and both signs
of curvature. Require compact compatible fields, a uniform regularity
margin and strict failure on an actual solution. Test the alternative
lift claim by circulation, identifying the required domain. Separate
the observable bound, fixed-profile limit and physical admission from
the velocity test. No numerical tolerance or evolution experiment.

## Result · pass within the stated scope

The planar comparison closes at and below the threshold. For every
fixed positive κ the circular data defeat the nonlinear velocity
budget for all smooth lifts on the filled domain, even at arbitrarily
small initial field amplitude. The two statements concern different
spatial classes.

### Planar comparison without a prior clock ceiling

Since `∂t(b−curl r)=0`, the vector time part of L is
`−curl(g curl r)`. In component i this is
`∂j[g(∂j r_i−∂i r_j)]`; subtracting the spatial divergence leaves
`−∂j(g ∂i r_j)`. The scalar time part is `π_t/κ`. The product
rule adds `2g(|d|²−|∇r|²)` to `2r·Lr` in `L|r|²`, reproducing
the signed source. No propagation of `div r=0` was used.

For x-only dependence the x curl component vanishes, so initially
zero longitudinal d and r remain zero. Only j=x can contribute to
the remaining divergence, and then `∂i r_x=0`. Write `W±=P±Y`
in AT124 notation. From `Y_t=(gP)_x` and `P_t=(gY)_x+S`,

    (∂t∓g∂x)W± = ±g_x W± + S.

On a bounded regular slab `[0,T]`, g is positive. For `4aκ≤1`,
`Z≥|d|²/2` gives `S≥2a(1−g)|d|²≥−2aD₋|d|²`, since
`1−g=D+a|r|²+2aZ`. With slab suprema `G=‖g‖∞`, `B=‖g_x‖∞`,
`C=2a‖d‖∞²`, and `m(t)=‖D₋(t)‖∞`, integration from zero gives

    ‖(W±)₋(t)‖∞ ≤ C exp(BT) ∫₀ᵗ m(s) ds,
    m(t) ≤ G C exp(BT) ∫₀ᵗ (t−s)m(s) ds.

Bound `t−s` by T and apply Gronwall. Thus `m=0`, then `S≥0`,
`W±≥0` and `D_t≥0`. This uses bounded smooth evolution on the
line or periodic domain, with no incoming boundary term. It neither
proves global regularity nor makes the planar data compact in 3D.

### Independent acceleration from the two rates

At release `π=d=0`, so terms multiplying `g_t` drop out. In the
z-independent collar set `h=f_ρ+f/ρ`. At the unit circle
`h=F`, `h_ρ=K−F`, `Δφ=2aFK`, `∇φ=0`. The gradient energy has
zero first derivative there, hence `g_ρ=−2aF(K−F)`. Directly,

    φ_tt/g = F²/(2κ) + 2agFK,
    r_tt/g = −curl(g h e_z) = [g_ρ F + g(K−F)] e_θ.

Subtracting `2a r·r_tt/g` cancels the `2agFK` term exactly:

    D_tt/(gF²) = 1/(2κ) + 2ag − 2a g_ρ.

At `K=F` the result is positive, as it is for `K>F`. Taking
`K=−c/F` with fixed `4a²c>1/(2κ)+2a` makes it strictly negative
for small F since `g=1−2aF²`. Equality of the acceleration to zero
alone would not decide the later sign.

### Compact realization and time quantifiers

Take a fixed smooth radial cutoff η supported in `(1/2,3/2)`
and a compact smooth axial cutoff ζ, each one near the test
coordinate. With χ smooth, supported in `(−1,1)` and one near zero,
put `s=ρ−1`, `w=F/|K|` and

    f = ζ(z)[Fη(ρ) + (K/2)s²χ(s/w)].

The added radial term and its derivative are bounded by constants
times `|K|w²` and `|K|w`. The axis is untouched. Thus `div r=0`,
`b=−f_z e_ρ+h e_z` is a smooth compact curl of size `O(F)`,
and `φ=af²` gives a compatible gradient of size `O(F²)`.
Both release rates vanish and `1−φ−6aZ=1−O(F²)` uniformly.
This is a margin in state space, not a uniform derivative bound.
For each fixed datum the [AT123 local theory](AMT-OPTICAL-RESIDUAL.md#2-exact-exchange-and-support)
gives a smooth solution. Continuity and compactness of the circle
give a common short interval of negative acceleration there, hence
negative D for positive times in that interval. Neither the interval
nor the fixed-profile expansion constants need be uniform as `w→0`.

### Circulation and scope

The axisymmetric curl maps meridional fields to azimuthal ones
and conversely; scalar multiplication by g preserves each class.
Uniqueness therefore keeps r azimuthal and φ constant around the
circle. At each time orient the fixed unit disk by `+e_z`. For any
smooth alternative with the same normal curl there,

    2π mean(r′·e_θ) = ∫disk b_z dA = 2π r_θ,
    mean |r′|² ≥ mean(r′·e_θ)² ≥ (mean(r′·e_θ))² = r_θ².

But pointwise coverage would give `mean |r′|²≤φ/a<r_θ²`.
This excludes coverage everywhere on the circle, not necessarily
at every point for each alternative. A curl specified only on an
annulus leaves a period free; smoothness across the disk matters.

The comparison holds measured q, d and b fixed on the bath slice.
In particular `q−g=a(|b|²+π²/κ+κ|∇φ|²)≥0` independently of D.
At the circle `φ(0)=aF²>0` also preserves `q≤1` locally for short
time; no global baseline bound follows from this local argument.
Carry the bath, slice and disk together under observer changes.
This tests a prepared rotation in the specified law, not generation
from rest, all possible clock laws or relativistic material admission.
