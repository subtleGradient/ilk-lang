# Independent check of the charged edge and density quantiles

## Freeze · AT277

Audit the [drift draft](AMT-CONE-DRIFT.md) (working blob
`eac7b191476453a21d277e468c0651564f36b3c4` over `f6a9627`).
Try to break the velocity constants and density powers with aligned
and orthogonal states, the observer claim with backward and oblique
rays and an uncharged boost, and the time bounds with threshold atoms
and exceptional slices. Check which edge and trace hypotheses each
step spends. Analytic only; no evolution or solver admission.

## Verdict · passes for nonnegative density thresholds

One literal qualification to §3: take `B≥0`. For `B<−P_c/C` the
sublevel carries zero energy but the proposed right side is negative
for positive trace budget. This does not affect any energy quantile.
The local and global arguments need different inputs.

### What the charge buys

Use the [PP ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
and the extra [bath identification](AMT-ENTROPY-VELOCITY.md).
At fixed sum w, completing squares gives

    D − |w|²/C = v₀² + |L−w/C|²
                 + (|V−αw/C|² + |R−αw/C|²)/α

for `C=1+2α`. For perpendicular V and R replace the last two
squares by `|V+R−αw/C|²` and take `C=1+α`. Both minima are
attainable as vectors: split the desired resultant along two
orthogonal axes in the second case. Orthogonal Clebsch gradients
still allow V parallel to R and both perpendicular to their wedge's
dual. A slice integral of `L·V` cannot enforce a pointwise bound.
These are sharp ledger constants, without a field realization claim.

Write `G=γ²`, `d=(1−1/G)/C`. The [flat current](AMT-CONE-TRACE.md)
gives an exact lower envelope since both terms increase with D:

    ρ/P_c = GD + (G−1)D/(1−D) ≥ Gd + (G−1)d/(1−d).

This equals `G(G−1)` at `C=1`; for either sum the minimum grows
as `G(1/C+1/(C−1))`. Thus the powers differ even with optimal
alignment. Also `ρ/P_c=1+g₀₀` in this bath. At an interior support
contact of [AT274](AMT-CONE-TANGENCY.md), essential approach to a
unit tangent forces essential unboundedness in every neighborhood.
This is a subsequence statement, not divergence along every approach
or a test at the initial slice alone. No global budget was used.

### Which observer sees a narrow cone?

At fixed β the smallest axial speed occurs at `s_∥=−q`.
Maximizing `|v_⊥|²≤(q²−s_∥²)/[G(1+βs_∥)²]` gives `s_∥=−βq²`
and maximum `q²/[G(1−β²q²)]`. In fact for `β→1` the entire
velocity ball collapses along the moving axis iff `G(1−q)→∞`:
the backward ray's deficit from +1 is

    (1+q)/[1+β(1+β)G(1−q)].

Necessity follows from that ray; sufficiency follows since all
speeds are at most one. Charge gives `limsup q≤2/139` or better.
For independent `1−q=G⁻²` the deficit tends to two, `ρ/P_c∼2/G`
and even the boosted correction to η is `O(1/G)`.

Boosting the rest blocks `diag(−q,1/q,1/q,1/q)` and their inverse
gives the draft's two time components. The bath observer leaves
the g cone when `β>q`; the bath slices remain spacelike for g.
The inverse here is of the symmetric tensor alone. No signal law
or characteristic speed of a coupled system follows from inversion.

### Time spent below a density

On loaded points `ρ/(3p−e)=((1+q)G−1)/(3−q)≤G`. Cold points
contribute zero without defining an axis. For `B≥0` let `H(B)`
be `1+CB/P_c`, or the smaller positive quadratic root bound of
§3 for unit charge. Hence on almost every slice

    F_t(B) = ∫_{ρ≤B} ρ dx ≤ H(B) ∫(3p−e) dx.

Integration proves the fixed cutoff bound. With constant `0<E<∞`,
`F_t` rises from zero to E and is right continuous by dominated
convergence. The infimum of nonnegative rational B with
`F_t(B)≥θE` is measurable, finite for `0<θ<1`, and attains the
target even if an entire plateau enters at once. Define it arbitrarily
on exceptional null slices. Substitution before time integration
gives `∫dt/H(B_θ)≤𝓣/(θE)`. An eventual a.e. upper bound linear
in time (quadratic for unit charge) would give a divergent harmonic
lower bound. Sparse returns remain possible under this estimate.
Only the energy and trace assumptions enter here besides the local
algebra; [AT2](AMT-CONE-TRACE.md) supplies one sufficient setting.
