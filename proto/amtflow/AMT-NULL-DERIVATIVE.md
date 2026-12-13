# Does single-clock derivative mixing emit, or just change the field variable?

## Freeze AT215

Return to [AT179](AMT-NULL-EXCEPTIONAL.md) with one
clock and closed F. Test the OURS shift
`F̃=F+d(H(Y)dφ)` for smooth H of proper rate squared Y.
Derive the full variational equations, constraint,
independent data, stress and actual characteristics.
Compare zero F and zero F̃ mechanical launches, emission
outside clock support and the loaded cone if read
from F. Distinguish a redefinition from a new law.
Analytic only.

## Result · the apparent skew can switch on with no radiated field

The completed shift is an invertible differential
change of variables. The physical radiative sector
is still homogeneous at zero. On flat initial clock
slices a nonconstant compact rate disturbance generally
cannot have zero unshifted F even at launch. On a
different compatible slice **both** fields can start
at zero and the unshifted F can subsequently become
nonzero. Reading the optical charge from that F gives
the wrong cone.

### 1. Change variables before counting derivatives

Take exactly the [AT179 action](AMT-NULL-EXCEPTIONAL.md)
in variables `φ, Ã=A+H(Y)dφ`, so that

    F̃=dÃ=F+H′(Y)dY∧dφ,     Y=−η⁻¹[dφ,dφ].

H is OURS. This statement includes all powers of the
shift in the nonlinear action. Truncating at the term
linear in the shift would be a different theory.
Denote the old variational coefficients in the first
variation by `C δφ + G^μ δÃ_μ` after integration by
parts. In particular `G^ν=−∂μ P̃^μν` with
`δL_wave=P̃^μν δF̃_μν/2`. In the new variables the
equations are

    G^μ=0,
    C−∂ν[H G^ν−2H′(G^μ ∂μ φ) ∂^ν φ]=0.

This follows directly from varying the one-form shift.
The second equation reduces to C zero by the first,
including derivatives of G on smooth solutions. The
inverse is subtraction of the very same one-form.
Likewise at fixed A the metric variation of Y contributes
`−H′(G·dφ) ∂μ φ ∂ν φ δη^μν` to the action variation
besides the old Hilbert term. Thus on shell the full
symmetric stress, energy and torque are precisely those
of [AT175](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction)
with the matched pressure and F̃. No derivative work
reservoir has been added.

Independent first-order data can be the original
clock momentum, spatial gradient, D̃ and b̃ with
`div D̃=div b̃=0` and gradient compatibility. Recover
the temporal rate by the same regular inverse as before.
Spatial derivatives and the old evolution determine
dY, including its time derivative. Hence F is a
derivative readout; storing both fields would double
count. Classical histories in either direction have
the same domains of dependence, though recovering F
costs one derivative of the clock state. The old
constrained modes remain measurable in F for a pure
gauge-sector variation at F̃ zero. Higher formal
roots from an unconstrained higher derivative scalar
equation would not be independent modes.

### 2. A Gauss obstruction on the requested rate launch

Take `φ=const` on an initial laboratory slice with
`φ_t=s(x)>0` equal to one outside a compact set. If
F is zero, then b̃ is zero and, using `F₀ᵢ=−E_i`,

    Ẽ=s ∇H(s²)=∇U(s),    U(s)=∫₁ˢ 2r² H′(r²) dr.

The clock axis is at rest there. In the regular chart
`D̃=(Ã+C̃) Ẽ` with strictly positive coefficient.
Gauss tested by the compact U gives `∫ Ẽ·D̃=0`.
Thus Ẽ vanishes as well. If `H′(1)≠0` no nonconstant
small compact rate launch is possible with F zero.
If H is flat on the entire excited interval the
shift does nothing there. Conversely setting F̃ zero
allows those launches but assigns F by the negative
shift. There is no free choice to reset it.

By uniqueness, F̃ zero stays zero for every smooth
pure clock history. In particular F vanishes wherever
the clock has returned to an affine state, carries
no independent field stress, and produces no detached
light pulse. Even at nonzero shift it is purely
electric in the clock tetrad, since one factor is dφ.

### 3. A compatible both-zero start and an observable failure

Here is a reverse control without a flat initial clock
slice. Use a spherical shell away from the origin,
radius r, `φ(0,r)=ε ψ(r)` for smooth compact shell
profile ψ, `h=εψ′`, `s=φ_t(0,r)`. Set F̃ zero.
The exact exceptional clock equation determines
`φ_tt=B(r,s,h,h′,s′)` by

    ∂t [s m(Y)] = r⁻² ∂r [r² h m(Y)],
    m(Y)=(3−2Y)^(−1/2),    Y=s²−h².

In this display the right and left derivatives also
contain `s′=h_t`, so more explicitly

    (m+2s² m′) B = m(h′+2h/r) − 2m′ h² h′ + 4m′ s h s′.

The initial condition `dY∧dφ=0` is just

    (s²+h²) s′ = s h (h′+B).

Substitute the preceding expression and solve for s′:
the coefficient tends to one at rest and all functions
are smooth on this fixed shell. Integrate inward from
s one at the outer edge. Smooth ODE dependence gives
`s=1+O(ε²)` with all fixed spatial derivatives, since
the forcing at s′ zero is quadratic. Continue by a
constant inside the shell where h vanishes, and one
outside. This produces smooth compact deviations with
both F and F̃ zero, satisfying the exact constraints.

At first order the clock displacement u has data
`(ψ,0)` and speed `1/√3`. For `H′(1)≠0`, at fixed
small positive time the unshifted electric entry is

    E=−2ε H′(1) ∇u_t + O_T(ε²),
    ∇u_t=(t/3)∇Δψ + O(t³).

The first error is bounded by the fixed-time smooth
solution estimate with two parameter derivatives and
one additional spatial derivative for the readout;
the second by the third time derivative on the fixed
window. Choose a point with `∇Δψ≠0`, then t small
and fixed, then ε small. The magnetic entry is
`O_T(ε²)` and `R(F)=4 ε⁴ H′(1)⁴ |∇u_t|⁴+O_T(|ε|⁵)`
is strictly positive. Nevertheless the actual linear
gauge principal part about this F̃-zero history is
exactly Maxwell, with both polarizations at light
speed in the instantaneous clock frame. The proposed
unshifted `q²=1−R(F)` would put them outside its
cone. Reading q from F̃ instead agrees with the
original cone and gives zero depletion throughout.

The clock, detector and slice are carried under joint
boosts. This rejects attributing physical emission and
the unshifted load to the **completed shift**. It
does not classify inequivalent higher derivative
actions or establish a PP identification. Analytic
deduction after `817b7f9`.
