# Can an arbitrary potential rate rescue the optical scale at launch?

## Freeze AT21

Drop `ṙ=e` from [AT20](AMT-OPTICAL-TRAVEL.md). Test a compact
smooth azimuthal slip start with zero wedge and zero rotational
velocity. Require a smooth spatial rotational lift through the
first wedge rate, but allow an arbitrary exact rate and no enforced
symmetry of that rate. Seek a pointwise contradiction on a nodal
annulus where the slip vanishes but its gradient does not. Track
the scale speed, smooth source terms and any other loads explicitly.
No physical launch.

## Result · even a nonsymmetric correction cannot match the nodal budget

In the pure shear comparison, any positive cold scale speed
produces a mismatch at the first nonzero time derivative of the
load at some point of the annulus. This test does not prescribe
the curl-free part of the rotational rate. It needs neither
perpendicular Clebsch gradients nor a radius representation.

### 1. Regular data and necessary identities

Use the [AT19 family](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead)
with smooth coefficients, cold equilibrium `V′(1)=0`, `a(1)=1`,
in the same inertial bath, dimensionless coordinates and curl
orientation. Let the physical slip entry be `e=a(q)d`. Use
cylindrical coordinates `(ρ,θ,z)` about a fixed test axis.
Choose a smooth axisymmetric compact cutoff supported off axis,
equal to one near `1<ρ<2, z=0`. At the initial slice take

    e=ε z θ̂    on the plateau,     b=r=0,     π=0,
    q=1−|e|²/α³,                    d=e/a(q)

using the cutoff on e elsewhere. This gives positive q for
sufficiently small nonzero ε. Both e and d are solenoidal
because they are axisymmetric and azimuthal. The instantaneous
velocity ledger holds initially, as does its first time derivative:
`q_t=d_t=e_t=0`, and all other velocities start at zero.
These are compatible initial entries, not evidence of preparation
by an admitted forcing mechanism.

Write `p=r_t(0)` for the unknown rotational velocity rate. The
spatial Clebsch representation alone gives `curl r=b`, `r·b=0`.
Induction `b_t=curl e` thus requires on the plateau

    curl p=ε(−ρ̂+(z/ρ) ẑ),     −p_ρ+(z/ρ)p_z=0.

The second identity follows from the coefficient of time squared
in `r·b=0` and applies in a neighbourhood of the nodal annulus,
not merely on it. Here subscripts denote physical components.
This argument allows an arbitrary exact part and even any
permitted harmonic part. The velocity member of the ledger
is used at `r=0`; no singular radius is evaluated.

### 2. The required rate norm cannot be constant

At `z=0` the second identity gives `p_ρ=0`, `∂z p_ρ=p_z/ρ`.
The θ and z components of curl p vanish there, so

    ∂ρ p_z=p_z/ρ,      ∂ρ(ρ p_θ)=∂θ p_ρ=0.

Consequently `p_z=C(θ)ρ`, `p_θ=B(θ)/ρ` on this annulus. No
symmetry of p has been used. Even on a small angular patch

    |p|²=C(θ)²ρ²+B(θ)²/ρ²

cannot equal a strictly positive constant throughout a radial
interval. Multiply by ρ² and compare polynomial coefficients.
The sign-reversed induction convention gives the same restriction.

At the node itself `q=1`, `grad q=0`, `Δq=−2ε²/α³`. Both
skew entries, the scale rate and the potential derivative vanish.
Thus the canonical equations impose exactly

    q_tt=c_s² Δq,      c_s²=A(1) [q²/A(q)]_{q=1}=1.

More generally any smooth cold scale principal coefficient
`0<c_s²≤1` gives the same conflict if the remaining terms vanish
there. In contrast, twice differentiating the pure shear ledger
`1−q=(|e|²+|r|²)/α³` at this event gives `−q_tt=2|p|²/α³`.
Compatibility requires `|p|²=c_s² ε²` on the entire annulus,
which was just excluded. For each fixed angle the residual can
vanish at at most two positive radii. For the uncorrected choice
`p=e` it is missing all the required load there.

These are exact derivatives for the separated canonical model
where its fields are defined. One can also use only its leading
coefficient equations: divide by ε² and apply the same proof
to the leading p. Local quadratic source terms in the undifferentiated
skew entries vanish at the node, as do first derivatives of their
quadratic products. A contraction quadratic in **gradients** need
not vanish; this distinction matters to the next test.

### 3. Controls and failure boundary

The regular choice `p=e` passes induction and Clebsch tangency
on the full plateau: `r=t e` there has local potentials
`l=t ερ z, β=θ` and `curl r=t curl e`. This is a rate control
only. It shows that the algebraic contradiction enters in the
scale budget. For ε zero the cold control passes. All tests are
in the bath rest frame; a joint boost transports the axis, slice
and derivatives. They require no assumption about late signals,
shock continuation or long-time perturbation theory.

If longitudinal and background contributions `|L|²+v₀²` in
light units are also allowed from zero, the required equation
becomes

    |p|² + α³(|L_t|²+v₀,t²) = c_s² ε².

Thus the pure shear exclusion does not forbid an immediately
generated bulk channel. Conversely, if the rates of the other
velocities are higher than first order in ε, they cannot pay
this leading deficit. Those velocities are not state variables
of the separated comparison. Adding a nonzero load channel
requires signed dynamics and reaction, not a pressure correction
at a failed node. No whole-theory exclusion follows. Analytic
deduction after `8412a2b`.
