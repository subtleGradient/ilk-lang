# CR3 audit: can compression invalidate its own crossing estimate?

## Analytic freeze · 2026-12-12

Audit [CR3](AST-CUBIC-STEEPEN.md) (working blob
`515349fb542cb5c950eddd3013ae04b721bda2cd`, prediction `3b96e26`).
Challenge the endpoint `ν=ε²`, both masses, fixed period and both
launches. Reject a closure that needs a uniform peak slope, pays two
winding factors for one trace, leaves a quadratic self-interaction
in the variation budget, or loses order ε in tracking either ray.
Reconstruct the R1 and field terms from stress, check the signed
speed and opposite wave, and distinguish periodic breakdown from
compact and post-breakdown conclusions. Analytic only; no campaigns.

## Verdict · passes in the stated smooth regime

No counterexample found. Two weaker arguments would fail at the
endpoint: using only the coarse field coefficient in §3, or using
absolute transport variation alone in §4. The refinements in CR3
resolve both. Here are independent checks, with constants allowed to
depend on the fixed crossing horizon multiplier and period.

### Exact planar reduction

Put `a=1+p`, `d=log γ₁₁`, `z=(d,χ)`, `D=s^(−4/3) exp(−d)`,
`E=s^(2/3) exp(d/2)`. The [R1 rates](SC1-RELAX.md#L69) give

    (∂t+v∂x) z = (ν/Γ) (2(D−E)/3, αs(D−E)²/3),   Γ=a/s.

Use `e=(m+χ)s+s²/2+αs²(D+2E−3)/2+H` at fixed z,U. From the
[stress](SC1-RELAX.md#L109) and [C3 exchange](AST-CUBIC.md#L29),
the axial momentum and flux are

    J=−ar e_s/s,    F=a² e_s/s−e,    J_t+F_x=−H_U·U_x.

After compatibility and the z equation, the coefficients of
`r_t,p_x,r_x,z_x` are `J_r,F_p,J_p+F_r,F_z−vJ_z`, respectively.
In particular `J_r(0)=−w`, `F_z−vJ_z=s e_sz−e_z`; the latter
retains memory and cancels direct heat gradients, not heat inertia.
The remaining right side is

    −ν J_z g − J_U U_t − (a²/s) H_sU U_x,

where g includes `1/Γ`. Thus after division the field coefficients
are quadratic or smaller in y, with y derivatives `O(|y|)`.
The principal matrix has `D_U A=0` at `y=0` even for nonzero z:
`H_sU=O((s−1)²)` and
`H_ssU=O(s−1)`. This checks the potentially dangerous mixed column.

### Fields and trace without a slope hypothesis

The [potential](AST-CHARGE.md#L9) obeys
`V≥(M²/2−3g²/(32λ))|U|²` by completing the square. Hence the
square root of canonical field energy grows at most `Cε³` per unit
time by exchange with the bounded density source. On the fixed
circle this gives `O(ε²)` for the energy norm and field sup norm.
The wave forcing `−V_U−H_U` has sup norm `O(ε²)` and spatial
variation `≤C(‖U_x‖₁+ε² TV(Y))`. Translate the two null derivatives
and their spatial derivatives: integrating to `C₀/ε` gives `O(ε)`
for their sup norms and L¹ derivative norms respectively. No free
massless approximation enters.

For `Z=Σ|z_x|`, the positive comparison measure has initial mass
`O(νε)` and injection rate `O(νε)` per period. In the lift, a
parcel injected at b at time σ follows `q(t;σ,b)`. Against a ray X
the time integral of `δ(q−X)` is at most the reciprocal speed gap:
`q−X` is strictly monotone. Equivalently use unit-mass positive
mollifiers and take the smooth-prefix limit. This argument integrates
over **injected mass**, so there is no inverse compression Jacobian
left to bound. At most `C(1+T)` copies of the injection period can
reach the ray. Thus the trace costs `Cνε(1+T)²=O(ε)`, including
later starts. One factor counts copies, the other accumulates source.

### Variation closure

For `q=Y_x`, `l=l_i`, the exact conservative residual is

    l S_x + (D_Y l[S])q
      + (D_Y l[q])Aq − (D_Y l[Aq])q
      + (D_U l[U_t])q + (D_U l[U_x])Aq.

This follows by differentiating the flux `l A q`; no derivative of
the speed remains separately. On the acoustic plane the alternating
pair vanishes by equality of mixed y derivatives of R. On the
transport space it vanishes because A acts as v times identity.
The transport projection has y part `−(A₀−vI)⁻¹ C z_x`, hence size
`O(Z)`. Only `C Z Σ|w_i|` remains. The weaker displayed `|q| Z`
bound in CR3 alone would leave an uncontrolled `Z²`.

Prescribe R on a fixed transverse line through zero with linear
data independent of U. Its y gradient there at the origin is fixed
by that datum and annihilation of the opposite eigenvector, itself
U-independent at `y=0`. Smooth dependence then gives
`D_U l=O(|y|)` including the completed column, and `D_U R=O(|y|²)`.
Consequently the rest of the residual has per-slice L¹ bound

    C[(ν+ε‖∂U‖∞) TV(Y) + ε²‖∂U_x‖₁
      + ε²‖∂U‖∞² + νε‖∂U‖∞] = O(ε³).

Push the absolute acoustic initial and source masses **on the circle**
and integrate Z along each path. The trace already includes all
windings. With P as in CR3 this gives `P≤C_init ε+CεP+Cε²`,
independently on each smooth prefix. The frame inverse and
`∫Z=O(ε²)` close variation. Mean p vanishes; mean J cancels field
momentum of order ε⁴ since the initial rate has odd momentum or the
pulse has zero integrated spatial force. `J=−wr+O(ε²)` then closes
amplitude via mean r and variation. Choose the bootstrap constant
before shrinking ε; only the error constants need depend on it.

### Crossing and limits

On either ray `∫|dz/dt|≤C(νεT+∫Z)=O(ε)` but the signed increment
is `O(ε²)` by transport amplitude. Subtract the rest coefficient
of dz in the R equation before taking absolute values. Its remainder
costs `O(ε²)`; `l S` and the explicit U term are `O(ε³)` per time.
Thus `R_i` drifts only `O(ε²)`. With z,U now second order the
[cold cubic action](AST-CUBIC-SELF-HARMONIC.md#L41) gives

    (w+B₁p)λ² − 2B₁rλ − K_el − Cp = O(ε²).

The right root has coefficient `(3B₁c²−C)/(4wc²)` on `r−cp`,
negative for both masses. On that ray `r+cp=dξ/dt+O(ε²)`;
periodic oscillation bounded by `∫|p|` and mean drift `O(Tε²)`
bound the opposite coordinate integral by `O(ε)`. For the
[short potential kick](AST-CUBIC-RINGDOWN-REVIEW.md#L97), rescale
time by h: the normalized impulse gives `+εc sin(kx)` in r,
spatial evolution costs `O(hε)` and nonlinear impulse error
`O(ε²)` on the fixed rescaled interval. Fix h small first.
The lifted separation at T is therefore at most
`π/k−|g₊|C₀c+O(ε)`, strictly negative for the proposed choice.
No resonance assumption beyond a fixed positive k is needed here.

This contradicts smooth existence, not merely validity of a Taylor
series. In the planar first-order system the frame symmetrizes the
material block; the wave derivative block has constant speeds.
Bounded material slopes would also bound wave second derivatives
on a finite interval by differentiated null transport, allowing
smooth continuation near rest. The result does not locate the first
singular ray or prescribe a weak solution. The `O(ε²)` fraction
uses canonical scalar energy divided by conserved excess **per
period** (initial leading mean `wc²ε²/4` for the rate start).
For a compact launch require a light-cone buffer including the pulse
and a full period with overlap through T. By [local compatible
uniqueness](AST-CUBIC-REGULARITY.md#L105), a smooth admitted solution
there would bound the periodic slopes up to its endpoint and extend
the periodic solution. The buffer grows with T; there is no fixed-box
limit, global compact energy estimate, or physical shock prediction.
