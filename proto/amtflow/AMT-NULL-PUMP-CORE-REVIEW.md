# AT187 independent audit: moving cores in the three-clock pump

## Analytic freeze

Target: [AT187](AMT-NULL-PUMP-CORE.md), working blob
`efb53d2c82b540513ef6edd97f3979d2895ad2e9`. Check the exact
[AT181 comparison](AMT-NULL-PUMP.md) in the exterior rest chart.
This is a mathematical falsifier only under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No solver, continuation or physical admission.

Before scoring, require:

1. Recover the signed relative balances with charged Gauss and all three
   reactions. Check the matched pressure Hessian, moving trace, acoustic
   speed and numerical Taylor margins independently.
2. Test equal velocities with unequal clock rates, the electric part of
   the wedge and the three-component sum. Close weighted Sobolev and
   Hardy without an L² potential or support bound.
3. Verify the common-shift work sign, choice of any minimizing pair,
   coercivity and all noncompact boundary terms. Distinguish local
   finiteness assumptions from uniform conclusions.
4. Account for both moving derivatives, exterior absorption, endpoints
   and time excess at the printed thresholds. Reject any step requiring
   unlisted moments, small global energy or a stronger speed margin.

## Verdict · pass at the stated sufficient margins

The bound concerns a smooth weak history, possibly with large total
work. For the long-time conclusion the slice bound and β must be
uniform in T. A positive excess is necessary for positive-density
residence under these hypotheses; it supplies no existence argument.

### Reaction and virial

Use A_i=1+a_i and the [relative currents](AMT-NULL-RESIDENCE.md)
with L=L₀−3/4−Σa_i. Write Q for the spatial pump current and q for
its charge. Differentiating p and taking the stress divergence leaves
the following source divided by κ:

    −Σ S_i g_i + Q×b − q E = 0.

Here −q E comes from differentiating −D⊗E on its first index;
the equality is the spatial five-slot identity. Subtracting the
background changes p by Σg_i and the stress by an isotropic term
with derivative −∇Σa_i, which cancel. The tangent energy balance
has source `κ(Σa_i S_i−E·Q)=−κΣS_i` since `ΣA_i S_i=E·Q`.
Thus the shift multiplier in V contributes **minus** κΣψ_i S_i,
and the drift contributes −c′·p even for a Lipschitz path (a.e.).

The [matched pressure](AMT-NULL-EXCEPTIONAL.md) has both first
and second derivatives 1/2 at unity. With Y_i=A_i²−|g_i|² this
gives the quadratic L in AT187; the overlap starts at fourth order.
At d≤1/64, |Y_i−1|≤2d+d², speeds ≤1/63, relative speeds ≤2/63
and boosted Maxwell energy ≤(64/62)d²/2, inside the smooth chart.
Directly, the stationary bulk is

    3L − 2b·L_b − 2g:L_g − E·L_E − a·L_a.

This gives Z at second order. For remainder N the absolute error
is ≤3|N|+2d|∂N|≤(3/2)Kd³. Momentum costs at most d|∂N| more
by Cauchy–Schwarz on the two products. Thus even `2Kd³≤4Kd Z`
suffices in place of 16Kd³. The acoustic term obeys
`3|a||g|≤√3(3|a|²+|g|²)/2`, sharp for aligned single-clock
data with |g|=√3|a|; the electromagnetic term costs its own energy.
The margin therefore leaves ≥βZ.

Tangent energy error ≤|N|+d|∂N|≤(2/3)Kd³. Quadratic stress
has Frobenius norm ≤(√3+2)Z by isotropic pressure plus dyads;
its error is ≤√3|N|+(√3+1)d|∂N|. With Kd≤1/128 these verify
the printed energy and 10Z bounds. Also
`|j|+|k|≤√2(3d+Kd²/2)<6d` for d>0.

### Differential tilt and weighted estimates

In the stated orientation, with h=v_j−v_k,

    S_i = −A_j A_k [ b·h + E·(h×v_k) ].

Equal velocities kill both terms even if A_j differs from A_k.
Omitting the electric part would fail for nonparallel velocities
with b=0. The coefficient `(65/64)²(1+1/63)` is below 4.

Choose the homogeneous L⁶ representatives once. Their increments
are in H¹ by the finite-interval slice bound. For R>0,
`div(w y/ρ²)=[3−(2+δ)|y|²/ρ²]w/ρ²`; integration against ψ_i²
and Cauchy–Schwarz give Hardy constant 2/(1−δ)≤4 in norm.
Compact approximation costs at most a constant times the annular
L⁶ norm in gradient norm, which vanishes. Since
`|∇√w|≤δ√w/(2ρ)`, Sobolev on √w ψ_i costs C_S(1+2δ).
Hölder on √w ψ_i, D_v and √w d, then summation, costs

    4√3 (1+2δ) Λ ‖√w g‖₂ ‖√w d‖₂
      ≤ 8√3 (1+2δ) Λ ∫w Z ≤ 32 Λ ∫w Z.

### Conserved work at infinity

For X=χ−φ, Y=σ−φ with exterior constants removed,
`d(X F∧dY)=ΣS_i d⁴x`. Thus add κ times this three-form's
current to the tangent balance; its density is −κX b·∇Y,
as in [AT183](AMT-NULL-PUMP-DECAY.md). Its spatial flux involves
only X times E×∇Y and b Y_t up to signs. All extra components
are integrable by exponents 6,2,3 since d is bounded and square
integrable. The ordinary flux is O(d²). A radius-L cutoff thus
costs O(1/L) on each fixed time interval with locally bounded
slice integrals.

Any two distinct edges of the clock triangle form a basis of
differences with determinant ±1. Reorient to determinant +1.
The symmetric products integrate to zero: for differences U,V,
`div(UV b)=U b·∇V+V b·∇U`, and the cutoff error is bounded by
`‖U‖₆ ‖V‖₆ ‖b‖₂ ‖∇cutoff‖₆=O(L^(−1/2))`.
This permits slice-wise minimization after conservation with a
fixed pair. Since `‖∇X‖₂≤√2‖g‖₂`, the 1/32 condition costs
at most `(√2/32)∫Z`, within 1/8. Hence conserved work lies
between 3/8 and 17/8 times ∫Z. Local time bounds suffice for
this route to a uniform bound; small D_v alone was not used here.

### Truncation ledger

Let I=∫wχ Z with χ cutting off from 2T to 4T, and M=∫w Z.
Both weights translate, so their derivatives pair with J−c′V.
The shift flux costs ≤6|ψ|d and the translation part ≤20ρZ.
Summed Hardy gives `∫w |ψ|d/ρ≤8M`. Thus the weight costs
68δM and the source costs βM/16 plus the printed excess.
Replacing M by I costs only the corresponding coefficient times
`(R/(2T))^δ ℰ`. The remaining coefficient is `412β/512`.
On the transition annulus `ρ|∇χ|≤4`; unweighted Hardy bounds
this error by `272(R/(2T))^δ ℰ`. At each endpoint use
`sup ρw≤4T(R/(4T))^δ` on the support and unweighted Hardy
again. After time integration and division by T, χ=1 and
`w≥2^(−δ/2)` on the detector. This yields exactly the claimed
orders without a first moment or acceleration bound.
