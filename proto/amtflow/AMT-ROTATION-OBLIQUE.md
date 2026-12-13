# Does the deposit mechanism preserve perpendicularity to the magnetic vector?

## Freeze AT101

For [AT98](AMT-ROTATION-DEPOSIT.md) distinguish `d·b` from
`d·r`. Perturb the compact potential forcing by an independent
oblique time derivative. Check both rest pseudoscalars `d·b`
and `r·b`, the boost terms, the flat-spatial single-pair test
and what does or does not transfer to a moving rest distribution.
Use the planar limit as a zero control. Analytic only.

## Result · the other perpendicularity fails as well

The first nonzero magnetic coefficient of [AT98](AMT-ROTATION-DEPOSIT.md)
is perpendicular to both leading rest vectors. That cancellation
does not persist. A second gradient drive at a different time
order gives both nonzero pseudoscalars on the same open set.

### 1. Isolate the out-of-plane jet

Use the same launch but with spatial lab force
`(m+1)(A+2t P)` near the initial slice. Locally take

    A=∇(x+y²/2+y³/6),       P=∇z.

Cut off the **potentials** smoothly with compact spatial
support, and the force later in time. Both terms have zero
integrated force and torque and the power is fixed by the
actual velocity. In the interior patch

    v=t A+t² P+O(t³),        h=t⁵ C+t⁶ D+O(t⁷).

There is no first time derivative of the internal spatial
stress at zero: the initial shape and density rates vanish
and the convective momentum correction starts quadratically
in v in the stress and cubically in the momentum density.
Thus the prescribed force derivative supplies the indicated
velocity coefficient. C is as in AT98. Both C and D are
independent of z in this patch and D is unchanged by P.
Indeed the P contribution to the order-two velocity gradient
in the moving frame has only off-plane components, from
`2 P⊗A+A⊗P`; the spatial derivative of P vanishes. In B
at order three this adds only off-plane shear, whose contraction
with the planar block-diagonal order-two shape is zero in Q.
There is no linear time change of temperature, density or Γ,
and the transport of h first enters its divergence at order
six. These facts give the assertion about D without needing
its planar formula. Equivalently the linear P correction to
a scalar at this order is odd under reflection in the plane.

Put `G=∇C`, `T=A·(G×P)`, `U=C A+G/6` and `V=C P+D A+∇D/7`.
At the origin C is positive and `T=∂y C≠0` by the AT98 jet.

### 2. Inertial expansion and the invariant test

Gauss gives `w_L=−k(C t⁵+D t⁶)+O(t⁷)` since `div E_L`
first enters at seventh order. The induction and potential
rows give

    r_L=−k(G t⁶/6+∇D t⁷/7)+O(t⁸),
    E_L=k(U t⁷/7+V t⁸/8)+O(t⁹),
    b_L=k[(G×A)t⁸/56+(G×P+∇D×A)t⁹/72]+O(t¹⁰).

In the E row the magnetic curl starts only at eighth order
in the rate. The source is `k h Γ v`; the Lorentz factor
does not change either displayed coefficient. All constitutive
cubic corrections are higher order as in AT98.

The bilinear pseudoscalar `E·b=E_L·b_L` is invariant under
the proper boost. Since `d=E/g` and `g=1+O(t¹⁰)`,

    d·b=k² C T (1/504−1/448)t¹⁶+O(t¹⁷)
       =−k² C T t¹⁶/4032+O(t¹⁷).

Only `U·(G×P)` and `V·(G×A)` contribute; all purely planar
triple products vanish. Thus the result is not obtained by
forgetting the moving projection of the magnetic slot.

### 3. Rest rotational slot

Through the required orders `r=r_L+v w_L+O(t⁸)` and
`b=b_L+v×E_L+O(t¹⁰)`. Therefore

    r=−k(U t⁶+V t⁷)+O(t⁸),
    b=k[−(G×A)t⁸/168+J t⁹]+O(t¹⁰),
    J=(G×P+∇D×A)/72 + A×V/8 + P×U/7.

The part of J in the xy plane is
`−5(G×P)/504−C(A×P)/56`. Thus

    r·b=k² C T (5/504−1/336−1/168)t¹⁵+O(t¹⁶)
       =k² C T t¹⁵/1008+O(t¹⁶).

At P zero the local planar reflection symmetry instead makes
both pseudoscalars zero until signals from the cutoff arrive.
Reversing P reverses both leading signs. These are short-time
identities with smooth Taylor remainders, not small-speed
replacements of the physical equations.

An identification `r=λ Dβ`, `b=Dλ×Dβ` at the event requires
`r·b=0` by linear algebra for any common spatial projection D.
Thus this particular simultaneous identification fails. The
calculation does not assert that the curl of a projected
one-form equals the projection of its spacetime derivative
in an accelerating or vortical congruence. Even on a fixed
inertial slice a Clebsch potential for the **lab** spatial
one-form would require `r_L·b_L=0`, not the rest product
computed here. Likewise a spacetime simple K alone requires
`E·b=0`, which fails independently. No general obstruction
to a different potential assignment follows. Analytic deduction
after `564b0b4`.
