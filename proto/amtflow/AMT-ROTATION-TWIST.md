# Can the measured magnetic slot alone be a projected Clebsch wedge?

## Freeze AT103

Drop both the slip condition and the rotation amplitude in
[AT102](AMT-ROTATION-BRACKETS.md). Test `Dλ×Dβ=b` alone
using the spatial restriction of the spacetime Bianchi identity.
Seek a compact mechanical witness from cold rest with zero
net force and torque, allowing local rotational forcing distinct
from the gradient-only class. Require exact alignment at a
nonzero time, not just leading parallel vectors. Analytic only.

## Result · a moving-plane obstruction independent of slip and load

For a smooth compact mechanical drive from rest in [AT98](AMT-ROTATION-DEPOSIT.md)
there are events arbitrarily soon after launch where no local
smooth spacetime pair can produce the measured magnetic vector
by projecting its gradients into material rest planes. This
uses a local rotational force with zero **total** torque. It
is not a gradient-only example or a statement about arbitrary
flat-slice magnetic data.

### 1. A necessary condition on a twisting rest distribution

Use the closed two-form `F=−K=d_ext R`, so its rest spatial
dual is b and `F_0i=E_i`. Let `Ω` denote here the spatial
dual of the restriction of `d_ext u♭` to the rest planes,
without a factor 1/2 in the curl convention. If
`Dλ×Dβ=b` on an open patch, then `F′=dλ∧dβ` is a closed
simple spacetime form with the same spatial restriction there.
Consequently `F′−F=u♭∧a` for a spatial one-form a. Taking
the exterior derivative and restricting its three slots to
the rest space gives

    Ω·a=0.

The temporal component changes by `E′−E=−a` in our tetrad,
and simplicity gives `E′·b=0`. Hence at any point of the patch

    Ω parallel to b,     Ω≠0     ⇒     E·b=0.

This is not inferred just from the non-simplicity of F:
the closure of every competing extension is essential. On
integrable rest planes Ω zero, this argument supplies no
condition. With constant u and constant b along z for example,
`λ=x,β=y` gives the unit wedge even if F additionally has a
constant nonzero parallel electric part.

### 2. Mechanical drive with a transverse alignment crossing

Use the [AT101 launch](AMT-ROTATION-OBLIQUE.md) with the
same local A but change P to a non-gradient:

    A=∇(x+y²/2+y³/6),       P=(−y/2,x/2,xy+z²/2).

Prescribe lab force `(m+1)(A+2t P)` near the initial slice,
power fixed by the actual velocity. To make P compact and
torque free in total, take a diagonal symmetric tensor whose
ii entry is an antiderivative of P_i in coordinate i, multiply
by a smooth compact cutoff equal to one near zero and take
its divergence. Integration by parts gives both zero integral
and zero angular moment. Cut off the potential of A as before,
and turn the drive off smoothly later. No field data are seeded.

In a rotation-free rest tetrad, with `v=t A+t² P+O(t³)`,

    Ω=t² (curl P + A×P)+O(t³),      curl P=(x,−y,1).

Indeed the spatial restriction on the legs `∂i+v_i ∂t`
of `d[Γ(−dt+v·dx)]` gives Γ times the dual
`curl v+v×∂t v`; orthonormalization differs from identity
by `O(t²)`. In particular the acceleration contribution
cannot in general be omitted.

Keep `C,G=∇C,U=C A+G/6` from AT101 and `H=G×A`. Then
`b=−k t⁸ H/168+O(t⁹)`. Near zero H is vertical and at zero
`H_z=−2c₀/3≠0` with `c₀=α/[10τ(m+1)]`. At the origin
`P=0`, and the xy components of `A×P` vanish to second order
on `z=0`. The two equations

    Ω_i/t² − (Ω_z/t²)(b_i/t⁸)/(b_z/t⁸)=0,      i=x,y

therefore extend smoothly to t zero near the origin and have
xy derivative `diag(1,−1)` there. The implicit function
theorem supplies points `(x(t),y(t),0)→0` with exact nonzero
alignment for every sufficiently small positive t. No force
coefficient is adjusted after launch. The transverse crossing
also persists under small smooth perturbations at fixed such t.

### 3. The invariant is nonzero on the crossing

The next entropy coefficient `h=t⁵ C+t⁶ D+O(t⁷)` now has a
nonzero z derivative at zero. To check it write
`B=I+t² S+t³ B₃+O(t⁴)` as in AT98. At zero `S=diag(1,1,−2)/3`.
The order-two coefficient of the projected velocity gradient
is `∇P+2P⊗A+A⊗P`; frame and advection corrections to the
shape derivative involving the existing strain start at
order three or higher. Thus

    ∂z B₃(0)=(2/3) dev(e_z⊗e_z),
    ∂z D(0)=α S:∂z B₃(0)/[6τ(m+1)]≠0.

Indeed `∂z P(0)=0`, `∂z ∇P(0)=e_z⊗e_z`, the relaxation
of S is z independent and the production coefficient of t⁵
is `α S:B₃/τ`. The transport of h and the changes in the
clock and temperature do not affect this coefficient.

The lab expansions for E and b in [AT101 §2](AMT-ROTATION-OBLIQUE.md#2-inertial-expansion-and-the-invariant-test)
apply with one addition: the curl of `C P` contributes
`C curl P` alongside `G×P` in the ninth-order magnetic
coefficient. At zero `P=0` and `U·curl P=0`. Thus

    E·b=E_L·b_L
       =k² t¹⁶ (∇D·H) [−1/(7·6·72)+1/(8·7·56)] + O(t¹⁷)

at zero, with nonzero bracket and nonzero triple product.
Here the first product uses `G·(∇D×A)=−∇D·H`.
The order-fifteen term vanishes identically nearby by
`U·H=0`, so the continuous order-sixteen coefficient stays
nonzero on the alignment curve for small positive t. This
contradicts §1, independent of any size or temporal rate of
the candidate Clebsch potentials.

The result uses a projected spacetime reading of the spatial
wedge, not an assertion that the [printed Euclidean derivative](AMT-CHANNELS.md#L64)
must be interpreted this way. Nor does it preclude several
pairs whose summed spacetime form need not be simple. Both
the invariant and the rest projection travel with the apparatus
under joint boosts. Analytic deduction after `04d6ece`.
