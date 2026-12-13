# Independent check of spatial flux twist

## Freeze ATR9 · 2026-12-13

Target: [AT9](AMT-FLUX-TWIST.md), freeze `c7b3038`, result blob
`351017e79502a9cc627ac3422235c2fadc06d049`. Analytic falsifier only
under the [relativity gate](../../.tasks/task-shatter-relativity.md).
Use the [AT7](AMT-COMPACT-LIFT.md) leading pair in a constant inertial
bath tetrad on flat spacetime, `c=1`; boost slice, tetrad and data together.

Check the sign by local energy balance. Reject the witness for any failed
constraint, including both first orthogonality rates or induction. Compute
the unnormalized twist independently through quadratic order with exact
coefficients, check controls and test whether a zero of the lift evades
the result. Seek a regular witness with initial `e·b=0`, distinguishing
its first rate from persistence. No runs or finite-load inference.

## Verdict · freeze `157c00c`

**Pass** for [AT9](AMT-FLUX-TWIST.md) at `9ee0754`. Even imposing
initial slip–vorticity orthogonality and its first rate leaves a
counterexample, below. These are local obstructions to propagating a
spatial representation, not a prohibition on all transverse waves.

### Sign and scope

With `ė=−curl b`, `ḃ=curl e`,

    ∂t (|e|²+|b|²)/2 = b·curl e − e·curl b = div(e×b).

Thus the quadratic wave current has spatial part `−P`, `P=e×b`.
Its magnitude is at most the wave density. This is a balance for the
leading free system, not a derived material stress or a velocity.
Reversing both curl signs reverses the current and time; negating P
alone does not change its twist. Spatial curl uses the bath slice.

For `r=l∇β`, `b=∇l×∇β`, the automatic `r·b=0` and imposed
`T: e·r=0` give `r=aP` wherever P is nonzero, with smooth
`a=r·P/|P|²`. Hence `0=P·b=a P·curl P`. Strict twist persists
on a neighborhood, forcing r and then b to vanish there, impossible.
This uses neither `G: ∇l·∇β=0` nor the separate
[PP determinant condition](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
`e·b=0` (upstream `02617fb`). Zero twist alone does not check the
prescribed curl or G. See the [source distinctions](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain).

### Direct check without dividing by the flux

At `l=−y`, `β=x`, one has `b=ẑ`, `r=−y x̂`, G and T, and both
divergences vanish by component independence. For `g=x`, `f=exp(−z/x)`,
the proposed rates `l_t=x−z`, `β_t=y+f` give

    r_t − e = ∇(x²/2 − xz − y²/2 − yf),
    G_t = ∂x l_t − ∂y β_t = 0,
    T_t = −y(f+x f_z) = 0.

Indeed `ė=0`, so `b_tt=0`; `ḃ=(−f_z,−1,f_x)`. The local wave
equations preserve y independence and zero first component of e.
Writing `P=(A,B,C)` and `D=f f_x+x` therefore gives

    A=f+tD+O(t²),    B=tf+O(t³),    C=t f f_z+O(t³),
    P·curl P = B A_z − A B_z + C B_x − B C_x
             = t²(f D_z − D f_z − f² f_zx)+O(t³)
             = −t² x f_z+O(t³) = t² f+O(t³).

Taylor expansion holds in spatial C¹ on interior closed boxes by
smooth local wave propagation. The positive coefficient excludes any
choice of rates, even if G is dropped after onset. For the constant-g
control the only varying components `e₂=f cosh t`, `b₁=f sinh t`
obey `ė₂=−∂z b₁`, `ḃ₁=−∂z e₂`; `B/A=tanh t` and x independence
give exact zero twist. In the [standing control](AMT-PACKET-JETS.md#2-why-the-long-wave-limit-requires-care)
`−l_y β_x=cos(kt)cos(kx)=b₃`, `∂x e₂=ḃ₃`, `∂x b₃=ė₂`;
the gradients stay perpendicular and r stays along x, perpendicular
to e. This second control really does lift.

### Extension: all three perpendicularities through first order

On a box about `(0,1,1)` put `u=(y²−z²)/2`, `v=yz`, `q=y²+z²`.
Take `β=x`, `l=u`, `e=v∇u`, `b=−∇v` initially. Then
`∇u×x̂=−∇v`, `∇u·∇v=0`, `Δu=Δv=0`. Both divergences vanish,
both gradients are regular, and G, T and `e·b=0` hold. Although
u vanishes at the center, one may add any constant to l (say 1)
to keep r nonzero throughout a smaller box. Use `l_t=0`, `β_t=−v`:

    r_t − e = −∇(lv),    G_t = −∇u·∇v = 0,
    ė=0,    ḃ=−q x̂,    T_t=0,    ∂t(e·b)=0.

In fact the following polynomial solution is exact:

    e=(0, y²z+t²z, −yz²−t²y),
    b=(−tq−2t³/3, −z, −y).

Direct curls give `−curl b=(0,2tz,−2ty)` and
`curl e=(−q−2t²,0,0)`; both divergences remain zero.
Now `e·b=2u t²`, so the extra condition already fails at second
order on any open box, though it holds on the central diagonal.
For a separate test of T, put `K=tq+2t³/3`. Then

    P=(−vq+2ut², K(vz+t²y), K(vy+t²z)).

At `y=z=1`, `B=C=K(1+t²)` and `C_y=B_z` by exchange symmetry.
Since `A_z−A_y=−4t²` there and all fields are x independent,

    P·curl P = −4t² K(1+t²) = −8t³+O(t⁵).

Thus even at a point where slip and vorticity stay perpendicular,
the surrounding wave prevents a spatial lift for every small positive
time. This example tests **initial** compatibility through first rates;
it does not settle the subclass with `e·b=0` on a spacetime patch,
compact preparation, or nonlinear dynamics.
