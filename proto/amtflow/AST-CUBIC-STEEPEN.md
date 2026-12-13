# Does longitudinal steepening outrun weak acoustic conversion?

## Freeze CR3

Use the single periodic longitudinal velocity launch of
[CR2](AST-CUBIC-SELF-HARMONIC.md) as an interior control in the
proposed bounded C3 law. Keep k fixed, `4c_L k=M`, amplitude ε,
positive finite proper rate `0<ν≤ε²` in the fixed units. Predict
incompatibility of smooth continuation through `C/ε` lab time with
scalar energy fraction still small at the first failure. Require
both acoustic families, transported memory and heat, full massive
field reaction, nonlinear characteristic speeds and compact launch
interpretation. Do not assume a derivative bound through focusing.
No claim at fixed ν as ε tends to zero, no shock continuation,
no discovery launch.

## Result · a finite upper lifetime in the weak-loss regime

For either mass, in the periodic planar interior and for all
sufficiently small positive ε, smooth evolution cannot last to
`T=C₀/ε` for a fixed sufficiently large C₀. Up to the smooth
endpoint the material amplitudes stay small, the scalar energy
per period is `O(ε⁴)` and the available initial excess per period
is of order ε². This is a gradient obstruction, not a vanishing
density, a cone exit or evidence of what comes after a shock.

### 1. System and launch

Use lab time in flat η, light speed one, per unit transverse area.
Write `y=(p,r)=(ξ_x,ξ_t)` for the label variables of
[CR2](AST-CUBIC-SELF-HARMONIC.md#1-second-order-sound-in-the-bath-frame),
and `z` for the axial log natural metric and heat. Transverse
symmetry and determinant one fix the other memory entries.
`v=−r/(1+p)`, `s²=(1+p)²−r²`. Write U for the scalar doublet.
On the unforced periodic slab the material system has form

    Y_t + A(Y,U) Y_x = S(Y,U,U_t,U_x),    Y=(y,z),
    A = [ A₀  C ; 0  vI ],             p_t=r_x,
    z_t+v z_x=ν g(Y),                    g(0)=0.

Here `S=ν f(Y,U)+B^μ(Y,U)∂μU`, `f(0,U)=0`, `B^μ=O(|y|²)`,
with zero B rows for z. Indeed the [R1 equations](SC1-RELAX.md)
give the displayed transport block in proper time divided by Γ.
Substitute these rates and compatibility into spatial momentum
balance and solve for `r_t`; its time coefficient is invertible
at rest. The [added stress](AST-CUBIC.md#L29) is quadratic in
`s−1`, including after differentiation with respect to field
values, and the exchanged four-force is cubic in `s−1`. Thus
the coefficients and the indicated factorizations are smooth.
The speeds of A₀ at zero are `±c`, strictly separated from v and
from light. All estimates below are in a fixed small neighbourhood
with these gaps. The full equations preserve the planar ansatz.

First take the periodic rate start `p=z=U=U_t=0`,
`r=ε c sin(kx)`. A short smooth force from rest also works:
fix the [longitudinal pulse](AST-CUBIC-RINGDOWN-REVIEW.md#L97)
of width h sufficiently short. At release y differs from the
rate start by `O(hε+ε²)` in C², `z=O(νε)` in C², and the
scalar data are `O(ε³)` in C³. These follow by integration
in pulse time as in CR2. Initial label displacement is periodic.
The total lab momentum per period is zero since the spatial
force has zero integral. The initial relative energy is comparable
to ε² by the nonzero velocity and coercivity. Constants may depend
on fixed h, k, law coefficients and C₀, but not on ε or ν.

### 2. Bounds that do not require a uniform pointwise slope

Work on any smooth prefix of `[0,T]`. Bootstrap `‖Y‖∞≤Kε` and
`TV(Y)≤Kε` per period with K fixed large. Constants in error
terms here may also depend on K. First the one-dimensional massive
energy estimate for U gives

    ‖U‖_{H¹}+‖U_t‖₂ ≤ C ε².

Indeed use the full positive potential and bounded cubic source
over time `C₀/ε`. Thus `‖U‖∞≤Cε²`. Treating the mass as a source
in the one-dimensional wave formula gives

    ‖∂U‖∞ ≤ Cε,        ‖∂U_x‖₁ ≤ Cε,

where ∂ includes time and space, and L¹ is per period. For the
second estimate the spatial derivative of the right side costs
`C(‖U_x‖₁+ε² TV(Y))=O(ε²)` per slice. The two traveling wave
translations preserve periodic L¹. No bound on `‖Y_x‖∞` occurs.

By transport `‖z‖∞≤Cε²`. Put `Z=|z_x|` with componentwise
absolute values summed. Differentiating in conservation form gives

    ∂t Z+∂x(vZ) ≤ Cν |Y_x|,        sup_t ∫ Z ≤ Cε².

Along **every** acoustic characteristic X of either sign, including
subintervals, `∫Z(t,X(t))dt≤Cε`. To see this, lift to the line.
Transport initial absolute derivative and the positive source by
the material flow. Each trajectory crosses the acoustic curve at
most once, with relative speed bounded below. Its crossing density
integral is therefore bounded by the transported mass divided by
that gap. Only `O(1+T)` periodic copies can contribute, each with
initial plus source mass `O(ε²)`. This uses no bound on the flow
Jacobian; in the transport integral the Jacobian cancels.

### 3. Why total variation stays small

For frozen z,U the strictly hyperbolic two-variable block admits
smooth local Riemann coordinates `R_i(y,z,U)`: make each constant
along the other right eigenvector by solving the ordinary differential
equation with transverse data. Choose `R_i(0,z,U)=0` and at rest
linear parts `r∓cp` for the ± families. Complete each y-gradient
to a left eigenform `l_i=(∂y R_i, ∂y R_i C/(λ_i−v))` of A.
These and the z coordinate rows are a uniformly invertible frame.
Set `w_i=l_i Y_x`. The differentiated equations obey

    ∂t w_i+∂x(λ_i w_i)=F_i,
    |F_i| ≤ C[ |Y_x| Z + (ν+|∂U|)|Y_x|
                  + ε² |∂U_x| + ε² |∂U|² + νε |∂U| ].

For detail, differentiating `l_i Y_x` and using `λ_i l_i=l_i A`
leaves `l_i S_x`, derivatives of l against S and ∂U, and the
alternating derivative of l evaluated on `AY_x,Y_x`. Its pure
y–y component is zero because `∂y R_i` is exact at fixed z,U.
The z–z contribution vanishes on two transport eigenvectors of
the same speed. More explicitly, split `Y_x` into the two pure
acoustic eigenvectors and the transport eigenspace (the latter
has size `O(Z)` by the speed gap). The alternating expression
is bounded by `C Σ|w_i| Z`, with **no** `Z²` needed. Terms with
S and its derivatives have the displayed bounds by §1. This
cancellation avoids an uncontrolled same-family steepening term
in the L¹ budget.

Let `P=Σ(‖w_i(0)‖₁+∫₀ᵗ‖F_i‖₁)`. Transporting absolute acoustic
mass with its source, the characteristic estimate of §2 gives
`∫∫Σ|w_i| Z≤Cε P` on the periodic cylinder. This follows by
integrating the Z trace against each starting mass element, also
for mass injected at later times. The remaining terms integrate
to `O(ε²)`: for `|∂U||Y_x|` the crude sup bound alone would
only give `O(ε)`. Here one needs the sharper fact
`∂U A=O(|y|)` for the elastic block since `H_ss=O(δ)`, and
the coefficient of `∂U` in S has y-derivative `O(|y|)`.
Choose R_i by the frozen ODE with U-independent normalization
at `y=0`; the tangent A₀ there is independent of U even at fixed
small z. Thus `∂U∂y R_i=O(|y|)`. Likewise `∂U C=O(|y|)`:
the interaction has no memory or heat derivative, and the time
matrix at `y=0` is independent of U. Hence `∂U l_i=O(|y|)`.
This improves that coefficient to `Cε|∂U|` throughout. Therefore

    P ≤ C_initial ε + C ε P + C ε².

After absorption the variation bootstrap improves for K large and
then ε small. The leading constant comes only from the initial data
and fixed frame bounds. The amplitude bootstrap improves too:
the means of p and of total momentum vanish, and material momentum
is `−w r+O(|Y|²)` while integrated field momentum is `O(ε⁴)`.
Thus mean r is `O(ε²)` and §2 controls z. This closes the bounds
on every smooth prefix, including those with large peak slopes.

### 4. Characteristic crossing

There is a further smallness needed for tracking the **values** of
the Riemann coordinates. The trace estimate `O(ε)` alone is not
little-o of the launch amplitude when `ν=ε²`. Use the signed
transport equation instead. Along `X′=λ_i`,

    dR_i/dt = l_i S + (∂z R_i−l_{i,z}) dz/dt
                         + ∂U R_i (U_t+λ_i U_x).

The coefficient multiplying dz differs from its rest constant by
`O(ε)`. The constant integrates to `O(ε²)` by the z amplitude,
and the difference costs `O(ε²)` by the Z trace. Also
`∂U R_i=O(|y|²)` from §3. Hence the coordinates change by
`O(ε²)` along their own characteristics, uniformly up to T.

From the [cubic action](AST-CUBIC-SELF-HARMONIC.md#1-second-order-sound-in-the-bath-frame)
the right speed at first order is

    λ₊=c+(B₁/w)r+(C−B₁c²)p/(2wc)+O(ε²)
       =c+g₊ R₊+g₋ R₋+O(ε²),
    g₊=(3B₁c²−C)/(4wc²)<0,

where `B₁=K_el−w`, `K_el=1+4α/3`, `C=28α/9`. The other
coefficient is finite. Along the right ray
`dξ/dt=r+λ₊p=R₋+O(ε²)`. Its integral change is `O(ε)`:
the periodic oscillation of ξ is `O(ε)` and its mean changes by
`∫mean r dt=O(ε)`. This bounds the signed contribution of the
opposite wave without discarding that wave. Therefore

    X(t;x)=x+ct+g₊ t R₊(0,x)+O(ε).

Take `x₁=−π/(2k)`, `x₂=π/(2k)`. The initial right-coordinate
difference is at least `cε` for fixed short h. Choose
`C₀>π/(k|g₊|c)`. At `C₀/ε` the right rays would have reversed
order, impossible for a smooth speed field. All estimates were
on smooth prefixes only. The local hyperbolic continuation criterion
and the small amplitude bounds exclude mere loss of the physical
cone; the proof supplies no discontinuous continuation.

### Scope

Total energy including R1 heat is conserved after the pulse.
The scalar fraction per period is at most `O(ε²)` through the
smooth lifetime. This is not a bound on arbitrarily focused local
fractions or on the total energy of an unbounded train. A finite
three-dimensional potential cutoff can include a planar backward
domain wider than the light travel distance through T, with several
periods to spare. If the compact solution remained smooth in the
admitted domain through T there, uniqueness would reproduce the
periodic obstruction (cover a period and use periodicity). Earlier
edge failure cannot authorize continuation. This argument concerns
the specified weak-loss family, not generic noise, the fixed-rate
small-amplitude limit, or irreversible conversion at a shock.
Analytic deduction after `3b96e26`.
