# Can a frequency gap support a localized cycle in a resting medium?

## Freeze Q1 · reverse constructed states only

Change the tail hypothesis of [WR1](AST-WEDGE-ROTOR.md). Keep the
[W1](AST-WEDGE-BIRTH.md) mechanical couplings, remove the area term
(`κ=0`), and give the two new canonical fields a radial potential

    V(r)=M²r²/2−g r⁴/4+λr⁶/6,     r²=φ²+ψ²,
    g,λ>0,       M²>3g²/(16λ).

OURS, the familiar non-topological Q-ball mechanism, not PP. Use the
normalized flat η model with both material masses and R1. Predict
finite-energy internal rotations with exponential tails, an open
parameter set with strict material causal margins, and energy below
free radiation at the **same** internal charge near the lower frequency
edge. Check motion through an unboosted bath, angular momentum, the
actual charge balance, and the cost of these assumptions. No fitting,
planted discovery run, inference of formation or stability.

## Q1 result · exact localized rest and travel, conditional binding

**Yes as a constructed solution.** Both masses admit the same open
set of examples. The medium is filled, unstrained and at rest even
when the pattern moves. The construction buys this result by putting
a self-binding sector into the law. It does not explain why AMT would
have that sector, or why a random drive would populate it.

### Coupled equations and the invariant resting branch

Use `c=1`, `η=(−+++)`, `U=(φ,ψ)`, `δ=s−1` and

    e=ms+s²/2+φδ²/2+ψδ³/3,       p=s e_s−e,
    □U = ∂_U V + (δ²/2,δ³/3).

The canonical field stress is
`∂^μU·∂^νU−η^{μν}[(∂U)²/2+V]`. Its divergence is the force
`(δ²/2)∂^νφ+(δ³/3)∂^νψ` opposite the material exchange. Retain
[R1](SC1-RELAX.md) shear and heat with this modified cold e. Work
cancels before the original heat balance. The potential is strictly
positive off zero because `min 2V/r²=M²−3g²/(16λ)>0`.

At `s=1`, rest velocity, relaxed memory and zero heat, `e_s=m+1`,
`p=1/2` independent of U. The force vanishes and the material stays
exactly at rest for **any** smooth free solution of the nonlinear
field equation on this branch. This is stronger than cancellation
on a time average. The curvature `e_ss=1+φ` still varies, so a sound
probe sees the configuration.

### Existence without assuming a numerical profile

Let `ω>0`, `a=M²−ω²`, `a_c=3g²/(16λ)`. Seek
`φ+iψ=exp(iωt)F(x)` with real F. Then

    −ΔF+aF−gF³+λF⁵=0,      0<a<a_c.

The interval has two jobs. The linear tail decays because `a>0`,
unlike the [massless rotor](AST-WEDGE-ROTOR.md). The function
`W(F)=aF²/2−gF⁴/4+λF⁶/6` is negative somewhere because `a<a_c`.

For completeness minimize `A=∫|∇F|²` over real H¹ profiles with
`−∫W=1`. A large smooth ball with a negative-W plateau followed by
spatial rescaling proves feasibility. Absolute value and spherical
decreasing rearrangement preserve the constraint and do not raise
A. This is an existence proof, not a prescribed launch geometry.
Sobolev gives `∫|F|⁶≤const A³`. Interpolation bounds `∫F⁴` by
`‖F‖₂ ‖F‖₆³`, so the constraint bounds the L² norm along a minimizing
sequence and prevents A tending to zero. Weak H¹ compactness and
strong radial L⁴ compactness give a limit with `−∫W≥1` (the positive
quadratic and sextic costs are lower semicontinuous). Strict inequality
would allow shrinking its spatial scale and lowering A. Thus a
minimizer exists.

Equivalently it minimizes `A/(−∫W)^(1/3)` on the open positive-
denominator set. Variation there gives `−ΔF+(A/6)W′(F)=0` at
normalization one. A constant rescaling of space sets the coefficient
to one. Testing with the positive part above the larger positive
root of W′ gives the bound

    0≤F²≤[g+√(g²−4λa)]/(2λ)<g/λ.

Boundedness gives elliptic regularity, strict positivity by the
strong maximum principle, and exponential decay by comparison on
the exterior with `exp(−√(a/2) r)/r` once `gF²<a/2`. The bound
also justifies the integrations below. No profile scale is fitted.

### Energy, charge and a concrete open window

Define `B=a∫F²`, `C=g∫F⁴`, `D=λ∫F⁶` on the rescaled solution.
The field equation tested by F and the spatial dilation identity give

    A+B−C+D=0,      A+3B−3C/2+D=0,
    C=4B,           A+D=3B.

In particular the rotation is not held by a static pressure assigned
to the core. The integrated spatial stress vanishes. With the uniform
bath subtracted, rest energy and internal charge are

    Q=ω∫F²,       E=ωQ+A/3.

Free massive radiation satisfies `E_free≥M|Q|` by the pointwise
quadratic bound on `|φψ_t−ψφ_t|`. Cauchy–Schwarz on `∫F⁴` yields
`D/B≥16λa/g²`; hence a sufficient strict binding test is

    A/B ≤ 3−16λa/g² < 3ω/(M+ω)   ⇒   E<M Q.

This works near `a_c` since the left upper bound tends to zero
while `ω` stays positive. It compares only to free radiation of
the same charge, not fission, acoustic perturbations or charge loss.

The field principal part is two light waves. In material rest the
R1 frozen speeds on this exact solution are

    c_T²=α/(m+1),      c_L²=(1+φ+4α/3)/(m+1).

The coupling is lower order in first-order field gradient variables.
Thus `√(g/λ)<min(1,m−4α/3)` suffices for a strictly positive bulk
modulus and a uniform sublight material margin throughout a cycle.
For an exact dimensionless witness take `M=g=1`, `λ=8`, `a=11/512`,
`α=1/137`. Then `a_c=12/512`, `ω²=501/512`, `A/B≤1/4` and
`F<1/√8<1/2−4α/3`. All inequalities are strict for both masses.
This is a parameter witness, not a measured spectrum. Causal fronts
do not rule out parametric growth of acoustic disturbances.

### A pattern can pass through resting material

Boost **only the field solution** by any `|v|<1` along x:

    φ+iψ = exp[iωΓ(t−vx)] F(Γ(x−vt),y,z).

This is not a joint coordinate change. It works because the unboosted
material remains on the exact invariant branch and the field equation
there is Lorentz invariant. The excess four-momentum is `(ΓE,ΓvE,0,0)`
and Q is unchanged by current conservation and exponential tails.
The width along x contracts by Γ, the center phase advances at `ω/Γ`
per lab time, and a fixed lab probe sees phase rate `Γω` while the
envelope passes. No material parcel has moved. In the rest solution
the momentum density vanishes pointwise: `∂tU·∂iU=0`. Its internal
rotation is **not spatial spin**. There is no PP slip or Clebsch
identification. The spatial stress is invariant under the internal
phase, but the sound response is not.

### Why this is not a protected species

In the full law let `j⁰=φψ_t−ψφ_t`, `j⃗=ψ∇φ−φ∇ψ`. Exactly

    ∂μj^μ = ψδ²/2−φδ³/3.

The same mechanical couplings that allow charging break the internal
symmetry off the resting branch. With δ nonzero the free-radiation
comparison at fixed Q is not an unconditional decay barrier. Even
within the constructed branch the allowed frequencies form an interval;
there is no isolated selected mass. The positive gap, attractive
quartic and repulsive sextic are additional assumptions. The gap
alone cannot bind: with `g=0`, `A+B+D=0` precludes the same profile.
Nor does the solution have the massless inverse-square exterior of
[the source argument](AST-BOUNDARY-MASS.md). No universal geometric
scale, stable attractor or neutral formation has been inferred.
Analytic construction after `2717fb8`.
