# AT45 independent review: moving energy and torque

## Analytic freeze

Target: [AT45](AMT-ENTROPY-EXCHANGE.md), freeze `7d23047`,
working result blob `3f0d5e25532d23fbfec96b6ac5039b68a6045db9`.
Use its conventions, [AT36](AMT-ENTROPY-CURRENT.md) material kinematics
and [relativistic admission](../../.tasks/task-shatter-relativity.md).
Require exact identities on regular smooth patches, flat η, positive
s, n, μ, τ, Θ, positive unimodular B and positive L. No campaigns.

1. Reconstruct all ten metric coefficients with covariant K held fixed.
   Distinguish a shift from a boost and constant vacuum from a coefficient
   merely equal to one at an event. Test a noncommuting shape and dyad.
2. Independently expand the gauge equations in inertial components at
   a rest event with arbitrary velocity derivatives. Require cancellation
   in the energy projection for acceleration, dilation, shear and rigid
   rotation separately. Reject a reversed flux, missing shape reaction
   or uncompensated antisymmetric torque.
3. Check natural-metric tangency, production, zero-field reduction and
   the shifted stationary condition. Test using only the old heat source.
4. Check both constraints, uniqueness of zero field and the distinction
   between prescribed-material support and coupled admission. A missing
   identity is unresolved; one counterexample rejects the affected claim.

## Result after `2a14a41` · passes as an exchange identity

The metric current agrees with the work measured by the moving curl
pair. No independent spin current is needed for this law. The gauge
sector cannot start from zero by smooth mechanical driving alone.
Neither the PP identification nor coupled finite-field causality follows.

### Metric coefficients

Write `q=−E×H`, `M=E⊗d+H⊗b`. Parameter derivatives in the
Lagrangian are `−Θ,−G`: in `E·d−e` the implicit change of d
cancels because `e_d=E`. Take the combined perturbation
`δg=(2l,kᵀ;k,2A)` at a rest event and `t=tr A`.
An adapted orthonormal frame is `(1+l)∂₀, (I−A)ᵢⱼ∂ⱼ+kᵢ∂₀`
to first order. The label gradients kill ∂₀, so their spatial
determinant changes fractionally by `−t` and their inverse by `AF`.
Pulling K onto this frame gives

    δE=lE−AE,       δb=k×E+Ab−tb.

Thus the coefficient of the density variation divided by `√−g` is

    (t−l)ℒ + nΘt − G:(AB+BA−2tB/3)
            + d·(lE−AE) − H·(k×E+Ab−tb)
    = le + k·q + A:S,
    S=(nΘ−e₀+W)I−sym M−2 dev sym(GB).

Here `ℒ+b·H=−e₀+W`. The shift tests one mixed component per
direction, not twice the flux. For constant `L≡I` this adds
`WI−d⊗d−b⊗b` and `q=−d×b` to the material current. Equality
of L at a point alone would not test its derivatives.

### Direct work check without the diffeomorphism identity

Use an inertial chart instantaneously at rest, with rotation-free
boosts to nearby material frames. Put `Vᵢⱼ=∂ⱼvᵢ`, `θ=tr V`,
`a=∂ₜv` at the event. Subscript lab denotes inertial components;
plain letters are comoving. To first order in the **frame difference**,

    E_lab=E+v×b,       b_lab=b−v×E,
    d_lab=d+v×H,       H_lab=H−v×d.

The first row follows by evaluating K on boosted vectors; the second
by differentiating ℒ in lab E and b at fixed material state. Higher
powers of v have exactly zero first derivative at this event. This
is an exact local jet calculation at any timelike u.

Varying the potential gives `∂ₜd_lab=−curl H_lab`; closure gives
`∂ₜb_lab=curl E_lab`. The constraints `div d_lab=div b_lab=0`
propagate by divergence of curl. They are not generally ordinary
divergences of comoving components in a varying frame. Substitution gives

    Dd=−curl H+Vd−θd−a×H,
    Db= curl E+Vb−θb+a×E,
    E·Dd+H·Db=−div₃ q+M:V−2Wθ−2a·q.

Here `div₃` differentiates the comoving spatial flux at the event.
Independently expanding `−u·div T` gives
`De+eθ+S:V+div₃ q+2a·q` (one acceleration term from each
mixed leg). Reversing q fails already for `a·q≠0`.
Using `Dn=sDζ−nθ` and `DB=VB+BVᵀ−2θB/3+Z` in projected
components leaves

    sΘDζ+G:Z + [S−(nΘ−e₀+W)I+M+2 dev(GB)]:V.

The isotropic and symmetric trace-free coefficients vanish separately.
For the skew coefficient rotate B, d and b together by generator Ω.
Objectivity of e gives `0=G:[Ω,B]+E·Ωd+H·Ωb=(2GB+M):Ω`.
Hence the whole bracket vanishes. For example take
`B=diag(exp r,exp(−r),1)`, `d=(1,1,0)`, `b=0` and small nonzero
r,h. Then `M₁₂−M₂₁=2hr`; the shape term must supply `−2hr`.
Indeed `G₁₂=(h/2)(2r)/(exp r−exp(−r))` by the divided difference
of log. Dropping shape work also fails a symmetric test at B identity:
the missing wave stress is `−h dev(d⊗d+b⊗b)`.

With spatial momentum imposed and the scalar balance closed,
`∂μ(xᵅT^{μβ}−xᵝT^{μα})=T^{αβ}−T^{βα}=0` in inertial coordinates.
This is total orbital balance, not separate conservation of field
angular momentum or a derivation of linear skew traction.

### Relaxation and heat

Set `P=s^(1/3)Fγ^(−1/2)`, so `B=PPᵀ` and
`Z=−P(γ^(−1/2)Dγ γ^(−1/2))Pᵀ`. Invertibility makes the metric
rate unique and `tr(γ⁻¹Dγ)=−tr(B⁻¹Z)=0` for AT45's deviatoric J.
Contraction gives `G:Z=−2‖J‖²/(μτ)` independently of the normal
representative of G. Thus `sΘDζ=Q` closes the projection and produces
entropy `Q/Θ`. At zero field `J=μ dev B/2`, giving precisely
`Z=−B dev B/τ` and `Q=μ‖dev B‖²/(2τ)`.

At identity let `R=d⊗d+b⊗b`. Then `J=h dev R/2` and
`Q=h²‖dev R‖²/(2μτ)`. For nonzero pair R has rank one or two,
so off reference the old zero heat source leaves residual `−Q`.
For small fields the constrained stationary point in log coordinates
satisfies `C=−h dev R/μ+O(‖R‖²)` at fixed n: the zero-field Hessian
there at identity is `μI/2` on trace-free matrices. This proves a
nearby homogeneous minimum, not global equilibration. `J=0` means
zero **relaxation** rate; a steady B in a flow can balance nonzero Z
against kinematic stretching.

### Gauge support

For prescribed smooth material, `λᵢ(L)≤1−h²−‖C‖²+|h|‖C‖≤1`.
Thus `|q|≤(|Ld|²+|Lb|²)/2≤W`. The future causal current `Wu+q`
has divergence bounded in magnitude by a local constant times W:
the direct curl identity above cancels the field derivatives, leaving
velocity gradients, acceleration and `DL:R/2`. On compact regular
patches L has a positive lower eigenvalue and the inertial time
component is at least `γ_v(1−|v|)W`. Integration on backward η cones
with nonnegative outward lateral flux and Grönwall therefore preserves
zero from zero base data absent incoming sources. This applies along
each smooth material history, even one selected by feedback. It does
not compare two different histories carrying nonzero fields, establish
coupled hyperbolicity, or continue through a singular patch.
