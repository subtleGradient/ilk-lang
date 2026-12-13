# Can one compressible drive generate two independent gradients?

## Freeze W1 · analytic test

After [the single-scalar exclusion](AST-SCALAR-GRADIENT.md), use two
new canonical real scalars φ and ψ, zero initial values and rates.
Add `−κ |dφ∧dψ|²/4` to their Lorentzian Lagrangian (full index sum,
κ positive), and add `φ(s−1)²/2+ψ(s−1)³/3` to SC-1 bulk energy.
OURS, normalized units, flat η, both masses, intact smooth start.
Predict that the first spatial gradients are parallel but varying the
longitudinal drive in time produces nonzero spatial wedge at the next
order. Test signed reversal, a planar control, relativistic density
jets, reciprocal feedback, static readjustment and the cost of tying
this to PP. No prepared field, simulation or physical admission.

## Result · independent spatial gradients are generated

At a point where the first two density coefficients vary in independent
directions, the spatial wedge starts at order **15**, not 14. It is
nonzero also in the instantaneous material frame of the example below.
The leading spacetime two-form is nevertheless electric dominated.
This is a local onset result for smooth solutions, not a bound state.

### Equations and price

Use `δ=s−1`, `F=dφ∧dψ`, `F_μν=φ_μ ψ_ν−φ_ν ψ_μ`. These are independent
fields with their own values and rates, not a Maxwell potential and not
the [PP Clebsch split](AMT-CHANNELS.md). F is reconstructed. With
`e=ms+s²/2+φδ²/2+ψδ³/3` and `p=s e_s−e`, reciprocal variation gives

    ∂μ(φ^μ + κ F^{μν} ψ_ν) = δ²/2,
    ∂μ(ψ^μ − κ F^{μν} φ_ν) = δ³/3,
    ∂μ T_m^{μν} = f^ν − (δ²/2) φ^ν − (δ³/3) ψ^ν.

Here superscripts on gradients use η, `f·u=0`, and the cold material
current is `(e+p)uu+pη`. The two canonical stresses plus
`κ(F^{μα}F^ν_α−η^{μν}F²/4)` have the opposite exchange: expand using
`dF=0` and the two equations. The total is symmetric, so no torque
is hidden in a scalar source. Label conservation is unchanged. As
in [the one-field calculation](AST-SCALAR-BULK.md), acceleration
responds to `∇⊥ e_s`, with

    e_s=m+1+(1+φ)δ+ψδ²,     e_ss=1+φ+2ψδ.

Projection of the material equation gives the cold sound speed squared
`s e_ss/e_s`, initially `1/(m+1)`; include `4α/3` in the numerator
at unit relaxed density for R1 frozen longitudinal sound. No extra
source enters its shear heating since neither coupling uses memory.
At zero gradients the field block is two free light waves; the
coupling to material variables is lower order in first-order gradient
variables. This does not certify the loaded field cone. The unit
kinetic coefficients, two chosen coupling strengths and κ are proposed
normalized choices, not measured constants or consequences of PP.

### Direct onset calculation

In the initial η lab frame let `a=v_t(0)`, `j=v_tt(0)`. For smooth
one-sided forcing `f_sp=(m+1)(a+t j)+O(t²)` the named rates follow
from momentum: initially all gradients of state vanish and the first
derivatives of pressure, inertia and shear stress vanish. The spatial
flux from velocity products starts quadratically. Define A,B by

    δ = A t²+B t³+O(t⁴),
    A = −(div a+|a|²)/2,        B = −(div j+3a·j)/6.

Indeed `∂t(sΓ)=−div(sΓv)` gives lab density coefficients
`−div a/2,−div j/6`; dividing by Γ supplies the two other terms.
With sufficiently smooth spatial jets the forced wave equations give

    φ = −A² t⁶/60 − A B t⁷/42 + O(t⁸),
    ψ = −A³ t⁸/168 − A² B t⁹/72 + O(t¹⁰).

Spatial Laplacians first change the next orders. The wedge corrections
are cubic in field derivatives counting the differentiated factor:
the currents `F dψ,F dφ` start no earlier than orders 19 and 17,
respectively, before the divergence. These jet orders follow
recursively because the coefficient of the second time derivatives
at rest is invertible. No small-speed law replaces the exact equations.

On lab slices write d₃ for the spatial differential. The candidate
order-14 term cancels because both leading gradients are multiples
of `d₃A`. At the next order

    F_sp = t¹⁵ A³ (1/2160−1/2352) d₃A∧d₃B + O(t¹⁶)
         = t¹⁵ A³ d₃A∧d₃B / 26460 + O(t¹⁶),
    F_0i = t¹³ A⁴ ∂i A / 5040 + O(t¹⁴).

The second line is the difference of the time and space products,
not just the time derivative of φ times the gradient of ψ. In particular
`F²=2(|F_sp|²−|F_0i|²)` with each spatial pair counted once. Where
the displayed spatial coefficient is nonzero, `F²<0` for sufficiently
small positive time. Since `F∧F=0`, there exists a local inertial
frame removing the spatial part. Do not count this as a frame-independent
magnetic core or infer a rotation rate.

### Controls and static limit

Take locally `a=(x+x²,0,0)`, `j=(0,y²,0)` by using gradients of
`x²/2+x³/3` and `y³/3` times a smooth compact cutoff equal to one
near the origin (multiply the potentials before differentiation).
This is a force test, not initial structure. At the origin
`A=−1/2`, `d₃A=−dx`, `B=0`, `d₃B=−dy/3`. Thus the coefficient of
`F_xy` is `−1/635040`. The local velocity is `O(t³)` because both
a and j vanish there; the boost correction from `F_0i` begins at
order 16. Reversing both drives reverses the order-15 coefficient;
rescaling both by any common nonzero amplitude scales it by its
fifth power. A planar history depending on only one spatial variable
has identically zero spatial wedge by symmetry, even with lagged
time dependence. These are analytic discriminators, not seed data.

For static material at rest, relaxed shear, connected positive
density and the same far rest, `∇e_s=0` requires
`δ(1+φ+ψδ)=0`. On a branch with `1+φ>0` and `e_ss>0` the nonzero
root would have `e_ss=−(1+φ)<0`, so both sources vanish. The static
φ equation then tested against φ gives

    ∫ (|∇φ|²+κ|∇φ×∇ψ|²) = 0

if the surface term vanishes, for example for smooth decaying `1/r`
tails with gradients `O(r⁻²)`. Then ψ is harmonic and also vanishes.
The quartic term permits a balance under spatial dilation but not
under this field-amplitude variation. This argument would change with
a constrained target, a different potential, a nonrelaxing stress
or material motion. Analytic result after freeze `742bcc2`.
