# Do steep sound fronts actually overlap the field?

## Freeze CT6

Analytic, [bounded C3](AST-CUBIC.md), same compatible smooth intervals
and binding regime as [CT5](AST-CUBIC-SPIKES.md). Replace the time
integral of the largest density slope by spatial L⁶ control of density
gradient and scalar gradient. Predict a time-uniform conditional
moving-core estimate, with no maximum gradient bound and no extra
time derivative of the scalar. Derive a local overlap criterion and
check the [disjoint train](AST-CUBIC-TRAIN.md) quantitatively. Keep
scalar energy smallness distinct from derivative control. No campaign.

## CT6 result · a local product suffices

The [conditional track](AST-CUBIC-TRACK.md) does not need the
integrated spatial maximum. There is a different sufficient condition:
control the **overlap** of the field gradient and mechanical compression
on each spatial cube. There is no summation of the largest slope over
time, and no factor counting the number of excited cubes. This trades
the CT5 hypothesis for one involving more scalar regularity.

### Hypotheses in the bath frame

Use CT5's near-rest amplitude, `χ≥0`, `‖∇Z‖₃≤ε`, initial error,
localization and smoothness assumptions, but no condition on
`∫(‖∇δ‖∞−ε)₊`. Use the same normalized units and flat η slices as
in the compensation estimate. Cover space with disjoint unit cubes
C, ignoring boundaries of measure zero. Write

    D_C = ‖∇δ‖_{L⁶(C)},      G_C = ‖∇U‖_{L⁶(C)}.

One simple sufficient hypothesis is `sup_C D_C≤ε` and `sup_C G_C≤K`
at all times for a fixed finite K, with ε sufficiently small depending
on K and the reference solution. Global L⁶ bounds suffice but are
not needed. A fixed smooth moving ground state has finite K; closeness
in the scalar energy norm alone does **not** imply this. Cubes are
an analytical cover; no spatial discretization, filter in the dynamics
or numerical length cutoff is introduced.

### How to localize the dangerous term

Use the [compensated norm d](AST-CUBIC-LOSS.md#statement) and split
`δ=l+h` by the same smooth Fourier cutoff. On the small bootstrap

    ‖h‖₂ + ‖l‖₆ + ‖l‖∞ + ‖∇l‖∞ ≤ C₀ d,      d≤C₀ ε.

This uses the bounded response flux comparison of CT5, not a density
gradient estimate. Set `d_C=‖h‖_{L²(C)}`. On a unit cube the
Gagliardo–Nirenberg estimate, including its constant part, gives

    ‖h‖_{L∞(C)} ≤ C₁[d_C + d_C^(1/4)(D_C+C₀d)^(3/4)].

Indeed the local `W^{1,6}` oscillation bound on scale r costs
`C r^(1/2)‖∇h‖₆`; the mean costs `C r^(−3/2)d_C`. Balance below
unit scale or use the whole cube. Intersections at a cube corner
retain a uniform volume fraction. In particular

    ∫_C |∇U| |h|³ ≤ G_C ‖h‖_{L^(18/5)(C)}³
      ≤ G_C d_C^(5/3) ‖h‖_{L∞(C)}^(4/3)
      ≤ C₂ G_C (D_C+d) d_C².

This is the critical power: `5/3+(4/3)/4=2`. Summing costs at
most `C₂ sup_C[G_C(D_C+d)] ‖h‖₂²`. More precisely, it suffices
that the **sum** `Σ G_C(D_C+d)d_C²` be at most `ε d²` up to a fixed
constant. This latter form permits large local G_C where h has
negligible mass. Keep `sup_C D_C≤ε` for the other estimates below.
The weights are derived from the material state; they do not require
storing additional channels. There is no division by d at rest.

For momentum use the exact integrand
`δ³∇sin φ/3+δ⁴∇sin ψ/4`. The cosines are bounded. The pure high
cubic uses the cube estimate and the quartic gains a bounded factor.
Products containing l have L² norm `O(εd²)` by the [mixed-frequency
estimate](AST-CUBIC-TRAVEL.md#ct2-result--yes-for-orbital-control-not-a-bound-on-absolute-work).
They pair with the global L² scalar gradient, controlled by energy.
For charge replace `G_C` in the pure high estimate by `‖U‖_{L⁶(C)}`,
bounded by the global energy and Sobolev; the low term costs
`C‖U‖₃ ‖l‖₆² ‖l‖₃`. Thus

    |P′|+|Q′| ≤ C_K ε d².

For the force pairing with the momentum compensator also check
`‖f‖_{6/5}≤C‖∇U‖₂ ‖δ‖₉³`. The uniform cube estimate gives
`‖h‖∞≤C ε^(3/4) d^(1/4)`, so

    ‖h‖₉³ ≤ ‖h‖₂^(2/3) ‖h‖∞^(7/3)
           ≤ C ε^(7/4) d^(5/4) ≤ C ε² d.

Low frequencies cost `C d³`. The memory term is exactly the
[integrated-by-parts estimate](AST-CUBIC-SPIKES.md#1-move-the-velocity-derivative)
requiring only `∇Z` in L³. All errors in compensation therefore
cost `C_K ε d²` or less. The CT5 prefix argument applies with
zero time-excess term. It gives `sup D_m+∫d²≤C B₀` and total
absolute momentum and charge transfer `≤C_K ε B₀`. CT2 compactness,
CT3 tracking and, on a global interval, the CT5 mechanical decay
argument follow. This does not require an L⁶ bound on `U_t` or
absolute time integrability of scalar work. No unconditional
propagation of `D_C` or of the overlap condition follows.

### Check against the failed global maximum

Write ρ for the train's small length (called h in the [train
construction](AST-CUBIC-TRAIN.md#one-shell-on-the-entire-interval)),
`b=ρ^(9/10)`, `n≍ρ⁻¹`. The uniform scaled Sobolev estimate on
each shell gives physical `‖∇δ‖₆≤C_T b ρ^(−1/2)` by smooth
reconstruction and the spatial volume factor. The scalar block
already includes the **physical** first derivatives divided by b,
so even its coarse bound gives `‖∇U‖₆≤C_T b ρ^(1/2)` per shell.
Disjoint support multiplies each norm by at most `n^(1/6)`. The
global bounds thus vanish as `O_T(ρ^(7/30))` and `O_T(ρ^(37/30))`
respectively. In contrast the CT5 integrated maximum diverges.

The published train has zero scalar background, not a prepared
minimizer. This checks the replacement **norms**, not a transfer
of the train construction to a charged state. Arbitrarily sharp
gradients co-located with a concentrated scalar disturbance remain
an open problem. Analytic deduction after `a265f6e`.
