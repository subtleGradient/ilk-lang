# CJ2 · Independent analytic review

## Freeze

Review the [planar BV argument](AST-CUBIC-BV.md) at working-tree
blob `9fc1547bea88a6deb4881e3d334a0a9deb4d917b` (base `16354fd`).
Try to break the conservative enlargement, heat sign on either
acoustic branch, repeated-speed interaction estimates, random sampling
and source consistency, constraint recovery and defect identification.
Count an obstruction to existence separately from a repairable proof
omission. Scope: fixed-horizon small planar data, proposed [CJ1
extension](AST-CUBIC-SHOCK.md) only. No physical admission, campaigns,
weak–strong comparison or steepening example.

## Verdict

No analytic counterexample or blocking gap found in §§1–4 under the
stated smallness and compatibility hypotheses. The following checks
spell out where the estimates could otherwise fail. In particular,
small variation must control the **whole reduced state**, including
Π and D; small variation of U alone would not suffice.

### Enlargement and sign

Write `Y=diag(a,b,b)=γ⁻¹C`. Then `e_l=αs²(b−a)/2` and
`L=2(a−b)/(3τ)`, so `−e_l L=αs²(a−b)²/(3τ)` agrees with
[R1](SC1-RELAX.md#L69). The stress source contracted as energy
minus v times momentum is `A·(Π+vD)`. Multiplication by Γ gives
exactly `A·(u·∂U)` from the nU equation, even for the source
substep alone. Thus `nχ` gains the proper loss with **no extra Γ**.
The canonical momentum `−Π·D` gains `+A·D` and canonical energy
gains `−A·Π`, as required by [C3](AST-CUBIC.md).

An independent check at arbitrary nearby upstream density s:
hold l,U,χ fixed, use primes for s derivatives of h, and put
`B=h″+3h′(1−s h′/h)/s`. For downstream density `s+d` the cold
(unchanged χ) Taub residual in CJ2 has third derivative

    (h²)‴ − 2p‴h/s − 3p″(h/s)′ − 3p′(h/s)″ = −h B/s.

The first two derivatives vanish using `p′=s h′`. Since pressure
is independent of χ, the downstream correction is
`Δχ=B d³/(12s)+O(d⁴)`. At reference `B=G>0`; the explicit
constitutive functions are smooth, so positivity for small `d>0`
is uniform on a smaller closed neighbourhood. At zero velocity
the right rarefaction speed derivative is `s B/(2h c_s)` and
the left has opposite sign. For left-to-right traces a left Lax
shock therefore increases density and a right Lax shock decreases
it. The latter has negative oriented label flux and negative
right-minus-left heat jump. Both give positive production.
The central contact can reset χ: the intermediate χ on **each**
side is controlled from its own exterior state, not by monotonicity
across the fan.

### Interaction accounting

The homogeneous material block has six variables. The four
independent constant-v,p tangents already exhaust the complement
of the two distinct acoustic eigenvectors. The light block is
separate. Contact differences telescope at common v,p, and neither
light doublet creates an internal approaching pair. No estimate
needs a gap between rays of the same repeated speed.

For signed acoustic strengths x,y in spatial order, interpret
“one shock” as **at least one**, counting two shocks once:

    q(x,y) = x⁻ |y| + x⁺ y⁻,     x⁻=max(−x,0).

This is subadditive separately in either argument and additive
when splitting a positive wave. Omitting shock–shock pairs would
invalidate the merger estimate. The common row offset and strict
CFL put all samples in the same relative part of their cells
(left fan region, plateau, or right fan region). Thus each join
uses at most two ordered fan pieces, with no duplicated strength.
The exact-sum replacement loses all internal D and cannot increase
external products. Perturbing those sums by total error
`E≤CΣD` costs at most `C(V₁+E)E` in Q by the norm and positive-part
Lipschitz bounds; `ΣD≤V₁²`. This gives the claimed decrease.

For the source estimate let F be the inverse strength map and
S the time-step flow. `F(Su,Sv)−F(u,v)` vanishes on the diagonal
and its v derivative is `O(Δt)` by locally Lipschitz first
derivatives of F (smooth branches glued through second order).
This yields the needed factor `|u−v|`, even if a wave changes sign.
The resulting Q error is `O(Δt V₁²)`. Iteration at fixed horizon
keeps fans and source arcs local by shrinking initial variation.

### Weak passage and constraints

For pre-sampling density g, cell I of width b and test ζ at the
row time, the conditional bias on I is
`∫_I (avg_I g−g)(ζ−avg_I ζ)`. Summing gives at most
`b² ‖ζ_x‖∞ TV(g)`. The row absolute error is at most
`b ‖ζ‖∞ TV(g)` without independence across cells. This applies
also to the nonlinear heat density by sampling **states**. Across
rows the centered errors are orthogonal, yielding the summable
dyadic variance bound. Use a countable dense family of nonnegative
tests for the inequality. Replacing the split source by the
spacetime integral costs `O(Δt(b+Δt))` per row by the L¹ sampling
and evolution bounds, local Lipschitz sources and bounded stencil
support. Strong convergence therefore passes both the regular
loss and the nonlinear fluxes.

Compatibility need not survive a sampled row. In the limit take
`W=U₀+∫₀ᵗ Π dr`; the D balance and initial trace give `W_x=D`
distributionally. The same construction with `a₀′=n₀` and
integrand `−nv` yields the label. Testing the difference current
with `ζ(t,a)` cancels the spatial term and `da=n dx` removes the
weight. Bounded label drift and positive n give compact test
preimages on finite slabs. Zero initial difference forces `U=W`.
Mollifying the resulting linear wave system passes quadratic
stress by local strong L² convergence, including on light jumps.

Finally, at speed σ the coefficient against `dt` on a jump graph
is `n(v−σ)[χ]` with spatially ordered traces. For timelike shocks
the unit-normal factor `1/√(1−σ²)` cancels the proper surface
measure factor. At zero flux the momentum jump fixes p and the
heat coefficient vanishes. Light jumps have identical material
traces by invertibility of the material flux minus ±identity
locally; no proper timelike normalization is used there. The
diffuse companion identity removes any Cantor defect. Subtracting
the heat current thus gives the correct nonpositive sign for the
[cone estimate](AST-CUBIC-APERTURE.md#1-a-pointwise-flux-certificate).
Zero recovered density alone misses static heat; with all other
states at rest the full energy equation gives `χ_t=0`, closing
that last exterior-support loophole.
