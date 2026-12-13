# Independent check of the projected magnetic wedge

## Freeze · AT103

Review [AT103](AMT-ROTATION-TWIST.md) blob `981b19d3e7ae` on the smooth
forward [AT98](AMT-ROTATION-DEPOSIT.md) branch. Test closure for **all**
extensions of the spatial slot, exact alignment at positive time, the
order-six deposit derivative and the signed invariant directly in rest
components. Vary the coefficient of `z²/2` in P while holding the
transverse crossing fixed to leading order. Check zero twist, torque
and the scope of a single pair. Reject if higher jets or motion of
the crossing could cancel the leading obstruction. Analytic only.

## Verdict · passes

Write `P=(−y/2,x/2,xy+p z²/2)` and `g=2c₀/3=C(0)=C_y(0)>0`
(a jet value, not the field constitutive factor). On the alignment
curve I obtain

    E·b = −(10/9) p k² g² t¹⁶ / 84672 + O(t¹⁷).

Thus `p=1`, `k≠0` excludes a smooth projected pair on any spacetime
neighborhood of each crossing event. A pair matching just at a point
would not have to satisfy the derivative test.

### Closure and controls

At each event in an adapted orthonormal coframe `u♭=−θ⁰`. Equality
of spatial restrictions leaves precisely `F′−F=u♭∧a` with a spatial,
so `E′=E−a`. Differentiate **before** restricting: the spatial volume
coefficient of `d(F′−F)` is `Ω·a` since `u♭∧da` drops out. The two
necessary scalar equations for a closed simple lift are therefore

    Ω·a=0,       b·a=E·b.

At nonzero parallel or antiparallel alignment these are inconsistent
for the displayed invariant. Away from alignment, algebraic solvability
does not guarantee the remaining differential equations.

For a kinematic control take `F′=dz∧dx`, `F=F′+dt∧dy` and material
velocity `v=x e_y` for `|x|<1`. The difference is `u♭∧(dy/Γ)`
(project the second factor without changing the wedge). At zero,
`Ω=e_z`, `b=E=e_y`: even with twist and `E·b=1`, the pair `z,x`
works throughout the patch. Setting v identically zero gives the
integrable control. Neither control invokes the material dynamics.

### Exact crossing

For compact support one can multiply the diagonal tensor with entries
`−xy/2,xy/2,xyz+p z³/6` by a common cutoff before taking divergence.
The force integral is a boundary term and its torque integral contracts
the symmetric tensor with the alternating symbol. The gradient part
also has a symmetric stress primitive. This allows local curl, with
power `v·f`; the launch is smooth forward, not switched on smoothly
from a zero past.

The [launch momentum balance](AMT-ROTATION-OBLIQUE.md#1-isolate-the-out-of-plane-jet)
gives `v=t A+t² P+O(t³)` without requiring P to be a gradient.
On `∂i+v_i∂t` the `dΓ` term in `du♭` vanishes and the dual contains
`v×∂t v=t² A×P+O(t³)`. Passing to orthonormal legs leaves the
leading coefficient unchanged. On `z=0`, writing `a_y=y+y²/2`,
the transverse part of `Ω/t²` at launch is

    (x+a_y xy, −y−xy).

Meanwhile `b/t⁸` starts vertically throughout the patch, with z
component `k g/168` at zero, and `Ω_z/t²→1` there. Smooth division
by the time powers follows from Taylor's integral remainder. Subtract
`(Ω_z/t²)b_i/b_z` from each scaled transverse component for `t>0`,
using scaled b for the extension. The launch Jacobian is `diag(1,−1)`.
The one-sided implicit function theorem gives an exact root at
`(x,y)=O(t)` with both vectors nonzero. Stability at fixed positive
time need not be uniform as time tends to zero.

### Deposit and independent rest calculation

By the [shape and heat rows](AMT-ENTROPY-CURRENT.md#L75), with
`L₂=∇P+2P⊗A+A⊗P` from the boosted derivative legs,

    3 B₃ = 2 dev sym L₂ − S/τ,
    6 D = α S:B₃ / [τ(m+1)].

Frame rotation annihilates the identity; strain times the leading
gradient and advection of strain enter at order three in the rate.
The clock, density and temperature have no linear correction, and
`div(h Γ v)` starts at order six. Only `∂z∇P=p e_z⊗e_z` survives
in `∂z L₂` at zero. Thus `S:∂z B₃=−4p/9` and `D_z=−10p g/9`.

Use subscripts for time coefficients below, evaluated at spatial zero.
From the [inertial field rows](AMT-ROTATION-DEPOSIT.md#L131),
`E_L,7=k U/7`, `E_L,8=k(C P+D A+∇D/7)/8`. Taking the curl before
evaluation gives `b_L,9=k(g e_z+∇D×e_x)/72`, including the curl
of P. The electric boost starts at order nine, while the magnetic
boost contributes `e_x×E_L,8` at ninth order since `P(0)=0`. Hence

    E₇=k g (e_x+e_y/6)/7,       (E₈)_z=k D_z/56,
    b₈=k g e_z/168,             (b₉)_x=0,
    (b₉)_y=k D_z(1/72−1/56)=−k D_z/252.

The order-sixteen product is `k² g D_z(1/9408−1/10584)`,
agreeing with the lab invariant. The preceding coefficient vanishes
**throughout** the patch since `U·(∇C×A)=0`. Moving to the root
therefore changes the product only at order seventeen or later.
Reversing p reverses the sign; reversing k preserves it. At `p=0`
the crossing remains but this coefficient vanishes, with no inference
of liftability. The result concerns one projected spacetime pair in
this rotationally forced comparison, not gradient-only forcing, a
sum of pairs or the [Euclidean split](AMT-CHANNELS.md#L64).
