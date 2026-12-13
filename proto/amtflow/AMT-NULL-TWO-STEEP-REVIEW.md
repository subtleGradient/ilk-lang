# AT232 · independent planar steepening audit

## Freeze

Target: [AT232](AMT-NULL-TWO-STEEP.md), working blob
`4a87b264e24d1ade91909bcc965575545649b163` seen before review;
reconstruct from [AT229](AMT-NULL-TWO-CONE.md) at `ce61206`.
Analytic falsifier of OURS only, under the [relativistic gate](../../.tasks/task-shatter-relativity.md)
and [source distinctions](RELATIVITY.md). No run or physical admission.

Require exact longitudinal closure and fixed-displacement variation
including the signed clock currents. Eliminate the other polarization
on the separated branch; check compatibility, speed coefficient and
the zero-coupling and coincident-rate limits. Bound the first Jacobian
failure in exterior time and test both reconstructed observables at
the actual minimizer. Reject a wrong coefficient, missing equation,
earlier domain exit or vanishing readout derivative there. Use analytic
remainder bounds at fixed rates, not fits. Exclude continuation,
generic launch and finite-radius inference.

## Verdict · pass at `3f3519f`

The speed correction is negative for either sign of nonzero h.
The rising side of the specified bump breaks first. Both readouts
have unbounded spatial slope there, although neither amplitude
approaches its domain boundary.

### Fixed flux and feedback

With [AT181's sign](AMT-NULL-PUMP.md), `F_tx=−E` and
`G_tx=−E+hJ`, `J=a₁g₂−a₂g₁`. Boosting along the sole field leaves
E unchanged, so `W=E²/2`, `R=E⁴/4` independently of clock tilt.
Transverse vector equations vanish by rotations about x; closure
preserves zero longitudinal magnetic flux. The two remaining gauge
equations give `D_x=D_t=0` for `D=E−hJ+n′(E)`, `n=R/(1−W)`.
At fixed D extremize `(E−hJ)²/2+n−DE`. At D zero its value V obeys

    E_J=h/(1+n″),   V_J=h n′,   V_JJ=h² n″/(1+n″).

Since `n′=E³+O(E⁵)`, `E=hJ−h³J³+O(J⁵)` and
`V=h⁴J⁴/4+O(J⁶)`. The positive inverse derivative denominator
near zero makes these analytic. With [AT179](AMT-NULL-EXCEPTIONAL.md)
`m_i=2P′(a_i²−g_i²)`, the conserved (density, flux) pairs are

    j₁=m₁(a₁,−g₁)+V_J(g₂,−a₂),
    j₂=m₂(a₂,−g₂)+V_J(−g₁,a₁).

Only derivatives of `V_J` survive in the interaction divergences
by `g_it=a_ix`. The same compatibility gives energy density
`Σ a_i j_i⁰−L` and flux `Σ a_i j_iˣ` for the reduced L.
Thus setting D to zero does not switch off the reaction.

### Separated root

Contracting the current variations with `(−λ,1)` along
`(δa_i,δg_i)=(−λ,1)u_i` gives `B_i u_i+H l_i(l·u)=0`,
`H=V_JJ`, `l=(−a₂−λg₂,a₁+λg₁)`. Expanding the pressure term gives

    B_i/m_i³ = 3(λ²−1)+2(a_i+λg_i)².

At rest and `λ=c₂`, `B₁=2(m₁⁰)³(s₁²−s₂²)` and
`B₂λ=6c₂(m₂⁰)³=2m₂⁰/c₂`. Hence near this point with `u₂=1`,

    u₁=−H l₁ l₂/(B₁+H l₁²),
    0=B₂+H l₂² B₁/(B₁+H l₁²).

The second equation has the same nonzero root derivative at rest.
It defines an analytic speed, hence an analytic integral curve in
`w=g₂` with `g_i′=u_i`, `a_i′=−λu_i`. Initially `J=O(w)`, so
`u₁=O(w²)` and `J=s₁w+O(w³)`. Crucially
`(a₂+λw)′=wλ′`: the scalar equation first forces `λ′(0)=0`,
then `a₂+λw=s₂+O(w³)`. Thus

    (2m₂⁰/c₂)(λ−c₂)+3h⁴s₁⁴w²=O(w³).

This verifies `C=3h⁴s₁⁴c₂/(2m₂⁰)` without freezing the first
clock. At h zero `λ=c₂` solves the curve exactly. Equal rates
invalidate the elimination, even though C has a finite limit.

### First loss and measured slopes

The transported curve solves both currents and compatibilities.
Its range stays inside the strict [AT229 margins](AMT-NULL-TWO-CONE.md)
for small ε at fixed admissible backgrounds. In particular the
relative speed and W tend uniformly to zero. The loaded cone uses
the first clock frame; the following time uses the exterior frame.

Write `b=−ε λ′(εf) f′`. The characteristic Jacobian is `1−tb`,
positive everywhere until `T=1/max b` (the map is a translation
outside the bump). With `M=sup |λ‴|/2` on the curve segment,

    ‖b−2Cε²ff′‖∞ ≤ Mε³ ‖f²f′‖∞ = δ.

For `δ≤CAε²/2`, `A=max ff′>0`, every maximizer has `ff′≥A/2`
by comparing with a maximizer of `ff′`. Hence `f≥A/(2‖f′‖∞)`
there and `w_x=εf′/(1−tb)` diverges. This proves the stated
inverse-time error and `T=(2CAε²)⁻¹[1+O(ε)]`.

Finally `E_w=h s₁+O(w²)` and exactly
`(1−q)_w=E³ E_w/(2q)` for positive `q=√(1−E⁴/4)`.
Thus `1−q=h⁴s₁⁴w⁴/8+O(w⁶)` and its derivative has leading
term `h⁴s₁⁴w³/2`. Neither slope multiplier vanishes at the
maximizer for fixed sufficiently small ε. This is a gradient
failure of prepared planar data, not metric collapse or a
prediction of what follows crossing.
