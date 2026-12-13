# Can a filled clock put sound on the PP velocity cone?

## Freeze AT286

Change the [AT285](AMT-INVERSE-COLLAR.md) vacuum
hypothesis: allow nonzero reference enthalpy and
two-sided clock rates. Test a general smooth
first-gradient scalar Lagrangian, even with explicit
bath dependence. Require the reciprocal cone of
the normalized gradient axis and check which q
can arise from a Hessian. Distinguish equality
from containment for a charged active drift; test
the independent compression alternative, its
work and the signed information cost. OURS only.

## Result · exact cone matching removes the freedom to charge independent drift

For one regular timelike gradient b, having its
normalized axis as the optical axis forces the
exact sound cone to depend in that rest frame
**only on the proper clock rate**. Even explicit
bath dependence in the action cannot change this.
An active-drift ledger can instead be met by
strict containment with a bath-dependent action,
but the example below loses symmetric translation
stress. A rate-only comparison buys regular signed
compression at the cost of losing the drift charge
and the sign in a tensor snapshot.

### 1. A Hessian cannot prescribe those cones independently

Use `b=dφ`, `s=√(−b²)>0`, `u=−b^♯/s` future,
`η=diag(−1,1,1,1)` and an open neighborhood of
`b=dt`. Hold any external parameters fixed. Let
`L(b)` be C³ with the positive kinetic sign and
regular Lorentzian Hessian H. If its characteristic
cone agrees with the [reciprocal metric](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
in the u frame, then

    H^{μν}=−A η^{μν}+B b^μ b^ν,
    A>0,         B s²/A=q⁻²−1.

Indeed evaluating a quadratic form on both signs
of `ξ₀=q|ξ_sp|` kills all mixed entries and fixes
the spatial block up to scale. A and B may at
first depend on every component of b.

At each b use a **fixed** Lorentz frame for the
derivative calculation with `b=(s,0,0,0)` at
the point. Write `∂i` here for differentiation
in the covariant gradient slot b_i. Hessian
integrability gives, for distinct spatial i,j,

    −∂i A = ∂i H^{jj}=∂j H^{ij}=0,
    −∂₀ A = ∂₀ H^{ii}=∂i H^{0i}=−s B,
    ∂i A+s² ∂i B = ∂i H^{00}=∂₀ H^{i0}=0.

Thus both functions are constant tangentially on
each local hyperboloid of fixed s and `A′(s)=s B`.
After restricting to connected local slices,
up to an affine term the only L is `P(s)` with

    P′=s A,        d log P′/d log s=q(s)⁻².

Conversely this prescription gives precisely H.
The affine ambiguity has zero Hessian and for
constant coefficients only adds a boundary term
and a constant. This recovers the clock relation
of [AT179](AMT-NULL-EXCEPTIONAL.md) without assuming
Lorentz invariance of the initial ansatz.

For the bath speed `w=u_sp/u⁰`, any [AT277 charged
identification](AMT-CONE-DRIFT.md) with `|w|²≤C(1−q)`
and cold `q(1)=1` is impossible on this open set:
at fixed s one the axis can tilt by arbitrarily
small nonzero amounts. Restricting the allowed
states to a lower-dimensional relation would
remove independent launch data. If symmetric
canonical translation stress is required after
discarding constant boundary terms, the scalar
flux `L_b` must itself be parallel to `b^♯`
by vanishing of its wedge with b. This already
forces rate-only L, even for mere containment.
If sound is light at rest, containment then fails
at the same tilted states.

### 2. A containment control and its missing momentum

In the fixed bath take `D=|w|²`, `q=1−D` and

    y=b−dt,      r²=y₀²+|y_sp|²,
    L=s²/2+2r⁴,     r<1/16.

This is a test of the single drift charge, not
the full velocity lift. The Hessian is
`−η⁻¹+8r² Id+16 y yᵀ` in component notation.
The correction has norm at most `24r²<1`, so
the time pivot is positive and spatial block
negative. For a reciprocal-null covector ξ,
in the material tetrad

    η⁻¹[ξ]=(1−q²)|ξ′_sp|²
           ≤ 2(16/15)² r² (8/7) |ξ|_Euclidean².

Here `|w|≤1/15`, and the squared Euclidean norm
of the boost is `(1+|w|)/(1−|w|)≤8/7`.
Thus H is strictly positive there away from r
zero. The same upper bound on η applies inside
the reciprocal causal covector cone. Hence that
cone lies in the acoustic causal covector cone,
giving the opposite inclusion for signal vectors
by duality. This verifies containment even with
cold saturation. But the added flux `8r² y`
in bath components is not generally parallel to
`b^♯`, for example at `y₀=0,y_sp≠0`.
As the [review](AMT-FILLED-CONE-REVIEW.md) clarifies,
the imbalance is in the boost current, not spatial
torque. The bath would need to supply the missing
response. This comparison is not admitted.

### 3. What a filled symmetric rate-only clock can do

For a comparison normalized to `P′(1)=1` choose
`q(s)=1−(s−1)²` on `|s−1|<1/4` and integrate

    P′(s)=exp ∫₁ˢ dr/[r q(r)²],        P(1)=0.

The filled enthalpy is `s P′`, equal to one at
rest. Pressure is P and energy `sP′−P`; the
translation stress `sP′ u⊗u+P η⁻¹` is symmetric
and conserved by the clock equation. Unlike
[AT282](AMT-INVERSE-STRESS.md), its active axis
is regular at the reference state. In the bath
with momentum `π=∂L/∂b₀`, the Hamiltonian
`π b₀−L` minus its tangent plane has Hessian
identity in `(π,b_sp)` at rest since `P″(1)=1`
and `H^{ij}=−δ_ij`. By continuity, on a small
convex chart with Hessian norm difference from
identity at most 1/2, its relative work lies
between `|δstate|²/4` and `3|δstate|²/4`.
The regular time inverse and this convexity give
the usual symmetric first-order system for the
momentum and compatible gradients: the time
rates are the spatial divergence of the Hamiltonian
gradient-slot derivative and the gradient of its
momentum derivative. Thus smooth sufficiently
small compact perturbations have local evolution
on both sides of the rate one, and by §1 the
acoustic cone is exactly reciprocal.

The optical tensor cannot distinguish constant
`b=(1±a)dt` for `0<a<1/4`, even throughout a
uniform history, but the signed charge `P′` and
stress differ. This is a local recording ambiguity,
not a claim of identical finite-work whole-slice
records. Moreover at s one any tilt is invisible
to this metric. No velocity-squared interpretation
of this rate deviation, independent slip, rotation,
or localized survivor is established. The comparison
separates the work of a filled bath from the
state and cone obligations of PP. Analytic
deduction after `1579512`.
