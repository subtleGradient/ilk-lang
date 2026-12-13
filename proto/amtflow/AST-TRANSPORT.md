# A returning material metric cannot carry heat past a resting exterior

**A nonzero translation per return excludes a localized heated state
in the smooth intact heat model**, without a sign condition on the
total label excess. This uses transport of a positive material metric,
not just a conserved density. A fluid transporting dye need not have
that metric. This is an analytic necessary test for [AST-HEAT](AST-HEAT.md).

## What has to return

Use the [zero-production hypotheses](AST-HEAT-RETURN.md#1-what-a-return-switches-off)
on full space. Take a time T and translation b such that the observable
fields at `(T,x+b)` equal those at `(0,x)`. In particular require this
for heat per label χ, lab label density `ρ=sΓ`, and the spatial metric

    G_ij = ∂_i ψ^A γ_AB ∂_j ψ^B .

This is invariant under consistent relabeling. It is the spatial
restriction of the material metric, **not** the spatial part of the
optical metric (which would lose the information at zero heat). A
return of a silhouette, of U alone, or of optical data alone does
not automatically supply this hypothesis. G is reconstructed, not
another field to store.

Require smooth timelike flow, compatible full-rank labels, positive
memory, `l² I ≤ G(0,x) ≤ L² I` for positive constants l,L, and material
three-velocity tending uniformly to zero at spatial infinity over this
one period in the far-rest frame. The metric bounds follow, for example,
from continuity, strict positivity and convergence to I at infinity.
Take `ρ χ` integrable and nonnegative. No compact support, integrable
displacement, or first spatial moment is required.

Let φ be the time-T material flow map from the initial slice. Timelike
speed bounds displacement on finite slabs and smoothness gives an
invertible flow. Labels are constant on worldlines. The positive heat
balance and return give `Dχ=Dγ=0`, even though the field can keep
`Y≠I`. Differentiating `ψ(T,φ(x))=ψ(0,x)` and using transported γ
therefore gives `φ*G(T)=G(0)`. Label conservation also gives
`φ*(ρ(T)χ(T) d³x)=ρ(0)χ(0) d³x`.

Set `F(x)=φ(x)−b`. By return, F is an isometry of `G(0)` preserving
the finite measure `ρ(0)χ(0) d³x`. Far rest gives
`F(x)=x−b+o(1)` as `|x|→∞`. This uses a physical lab slice throughout;
subtracting the pattern displacement compares two slices, not a
Galilean change of the relativistic equations.

## An isometry with this asymptote must escape

Let d be intrinsic distance for `G(0)`. For **each** p and positive
integer n,

    d(p,Fⁿp) ≥ l n |b|.

Indeed, fix n first. Finite composition gives `Fⁿ(x)=x−nb+o(1)`
at infinity. For `b≠0` put `x_j=p+jnb`. Then

    d(p,x_j) = d(Fⁿp,Fⁿx_j)
             ≤ d(p,Fⁿp) + d(p,x_{j−1}) + L |Fⁿx_j−x_{j−1}|.

The last term tends to zero with j. Sum, divide by j and use
`d(p,x_j)≥l j n |b|`. This proves the claim without interchanging
large-distance and large-iterate limits.

Consequently no nonzero finite positive measure can be invariant:
choose a bounded ball of positive measure and take n large enough that
`l n |b|` exceeds its d-diameter. Its images under all nonnegative
multiples of n are pairwise disjoint by the same bound, yet all have
the same measure. Applied to `ρ χ d³x` this forces `χ=0` everywhere.
This also excludes any other trapped population with finite positive
invariant weight under the same isometry hypotheses.

## What remains in this model

At `χ=0`, `c(0)=0` makes m flat. The Maxwell field is then free. A
finite-energy free field loses energy from every fixed-radius ball,
even one with moving center, by [free-wave dispersion](LAW-G1-RETURN.md).
This excludes a nonzero returning field regardless of the pattern
speed. With no field the [mechanical recurrence proof](SC1-RECURRENCE.md)
applies under its additional decay and shell assumptions. No translated
localized mechanical survivor remains in that class.

For **zero** translation the distance bound is empty. Use the separate
[lab virial](AST-HEAT-RETURN.md#2-a-signed-total-virial): nonnegative
total label excess and positive reduced stiffness exclude a returning
field there. A label-deficient lab-periodic moving medium is a distinct
open case. The translation argument does not cover shocks, slipping
interfaces, memory remodeling at zero dissipation, a nonresting bath,
approximate returns or a pattern exchanging irreversibly heated material
with infinity.
