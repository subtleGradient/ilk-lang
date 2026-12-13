# Independent review of AT59: two mechanical launches

## Freeze

Target: [AT59](AMT-DIRECTION-CROSSING.md), worktree blob
`fc26c69b3ba939593e240b86dd7ab93ae385a0a1` at HEAD `e2758bb`.
Use exact identities on smooth compact data, the [AT57](AMT-DIRECTION-EMISSION.md)
candidate and a fixed finite observation interval. Mathematical audit only;
[physical admission](../../.tasks/task-shatter-relativity.md) stays closed.

Reject a reversed outgoing flux by a plane pulse and the momentum moment.
Test both half-turns for unequal magnitudes and oblique fields, including
the degenerate limit; bound both source distances. Check mixed sources,
mechanical support and the remainder separately for the witness and
perturbations. Reconstruct the wedge and determinant independently with
parallel and transverse controls. Check pinned PP and Lean hypotheses
before attributing any universal constraint. A missing premise leaves
the corresponding inference unresolved.

## Verdict · pass for the comparison law

The frozen blob landed in `d49672d`. Both signs occur at fixed finite
time for small nonzero drive. The crossing rules out universal simplicity
of this two-form. **PP itself acknowledges the nonorthogonal term**;
the crossing does not contradict its conditional determinant.

### Outgoing sign and geometry

In the free coefficient equations `E_t=−curl b`, `b_t=curl E`,
take `E=x̂ f(z−t)`, `b=−ŷ f(z−t)`. This local sign control travels
along `+ẑ` with `F=−E×b=ẑ f²`. For the compact witness,
`W_t=div(E×b)` and

    F_t = (curl b)×b + (curl E)×E
        = div(b⊗b+E⊗E) − grad W.

Thus the derivative of `∫x·F` is `∫(3W−2W)=ℰ`; the opposite sign
would give `−ℰ`. By [AT57's positive energy and shell](AMT-DIRECTION-EMISSION.md#3-on-shell-and-separated-energy-tests),
the energy-weighted mean of `x·F/W` grows as `t+constant` while
`|x|≤t+R`. Choose a late point with radial flux above `W/2`.

Put `A=|E|`, `B=|b|`, `c=e·d`. Then
`AB√(1−c²)>W/2≥AB/2`, so `|c|<√3/2`. Neither bisector can
degenerate. For `a=e+σd`, `Q=2aaᵀ/|a|²−I` has eigenvalues
`1,−1,−1`; `2a·e=|a|²`, `2a·d=σ|a|²`. Hence even for `A≠B`
the totals are `Aa,σBa`, with dot `2AB(c+σ)`. A collinear input
could lose one sign but fails the flux test. The two individual
fluxes cancel at p, consistent with the parallel totals.

Since `Qν=−ν`, the center displacement projected on ν is
`2p·ν>|p|` by `|F|≤W`. Both source distances from p equal `|p|`
because the second radius vector is `Qp`. Choose
`(1−c_L)t>T+2R` and `t−T−R>2R` before fixing the rotation.
This puts p outside both mechanical cones and separates the balls.

### Which support statements survive perturbation?

For the copies, the linear histories are local derivatives of compact
profiles, including the relaxing shape and reference increments.
At any spacetime point at most one contributes to `h₁² ax[M₁,B₁]`.
Proper rotations transport the axial vector without a parity sign.
Thus the fourth-order fields add, even if later mechanical cones
intersect. The smooth compact coefficient fields have finite energy,
strictly positive by continuity at p.

General nearby forces need not reset the linear state. Mixed terms
are then allowed. The [AT58 order check](AMT-DIRECTION-GENERIC-REVIEW.md#order-and-support-in-the-coupled-problem)
still confines mechanical coefficients through four to the union of
the cones: field stress starts at eight and differentiating the
quartic coupling in material variables leaves at least three factors
times the field. The observation has a strict separation margin.
No exact nonlinear vacuum at p is required.

At fixed p,t the linear histories depend continuously on smooth
force potentials. Quartic polarization followed by linear propagation
and evaluation gives two quartics. Their dot on `P+sP_w` has leading
coefficient `D_w=2AB(c+σ)` at degree eight for the witness `P_w`,
even with mixed terms. This proves density in each fixed support
space; openness follows by continuity. The two rotations may select
different cylinders. For each profile with coefficient D nonzero,
the fixed-time Sobolev remainder gives pointwise field errors
`O(|ε|⁵)`, hence dot `ε⁸D+O(|ε|⁹)`. A bound `C|ε|⁹` preserves
sign when `C|ε|<|D|`; there is no common amplitude threshold near
a zero of D.

### Determinant and source scope

With AT59's signs the Pfaffian is
`K₀₁K₂₃−K₀₂K₁₃+K₀₃K₁₂=E·b`. The wedge square is twice this
times oriented coordinate volume. Reversing orientation changes the
reported pseudoscalar sign, never its nonvanishing. In the determinant
of diagonal S plus K, choose the diagonal factors first. Odd skew
minors vanish; electric pairs leave `q⁻²`, spatial pairs leave
`−1`, and the four-index minor is the Pfaffian squared. Thus

    det(S+K) = −q⁻² + q⁻²|E|² − |b|² + (E·b)².

Parallel entries give `(A²−1)(q⁻²+B²)` by two independent blocks;
transverse entries lose only the square. For direct identification
the difference from the transverse formula is `ε¹⁶D²+O(|ε|¹⁷)`,
not a prediction of determinant collapse.

At [the pinned revision](RELATIVITY.md#source-distinctions-at-upstream-02617fb),
[PP 365](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
and [§9.7](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1299)
specialize to orthogonal fields with `q=α_s²>0`.
[PP 2298](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298)
explicitly names the Pfaffian square for nonorthogonal fields.
[Lean theorem 62](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3504)
assumes the reduced scalar collapse equation and clears its denominator.
[Theorem 3a](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)
assumes orthogonal gradients: `dx,dy` satisfy it while an electric
vector along z is parallel to their wedge dual. Neither proves a
propagation law. A spatial Clebsch representation and a single
spacetime wedge are distinct requirements.
