# Can a compact mechanical drive prescribe fast density profiles?

## Freeze CA1 · analytic reverse control only

OURS. Use [bounded C3](AST-CUBIC.md), flat η, `c=1`, both masses,
`α=1/137`, fixed positive proper [R1](SC1-RELAX.md) time τ. Start on
R³ at cold rest with identity labels and memory, zero doublet and zero
rates. On a fixed finite slab test arbitrary smooth time histories of
periodic longitudinal **lab** density with unit cell mean and strict
`1/12` amplitude margin. Predict a smooth compact label loop, exact
net label compensation, speed `O(k⁻¹)`, proper-density error `O(k⁻²)`
in the core, uniform acoustic margins, bounded heat, rates and local
power despite possibly order-k neutral force. Test the taper too.
Distinguish ending displacement, holding and removing the force.
Reject an independent field drive, memory reset, hidden heat sink or
uniform post-release regularity inferred from amplitude alone. No
field target, physical admission or campaign; see [source distinctions](RELATIVITY.md)
and [admission](../../.tasks/task-shatter-relativity.md).

## CA1 result · the loop closes in labels, not generally in stress

The predicted bounds hold for a sufficiently wide fixed collar and
then sufficiently large k. Constants may depend on the finite duration
T, smooth profile, law and strict margins, **not** on cube size or k.
The actuator is manufactured throughout the volume. It requires
spatial resolution and force capacity increasing with k.

### 1. Cut off a primitive, not a density

Let `d(t,θ)` be smooth, `2π` periodic, supported in time inside `(0,T)`,
with `〈d〉=0` at every time and `a=sup|d|<1/12`. Let `B_θ=d`,
`〈B〉=0`. Use `Q_R=[−R,R]³`, `R≥L≥1`, and a smooth product cutoff
`b∈[0,1]` equal to one on `Q_R`, zero outside `Q_{R+L}`, with
`|∇^j b|≤C_j L⁻ʲ` (rescale a fixed flat step on each face).
With `θ=kx₁` prescribe the inverse material map A:

    A=x+e₁ b B/k,         P=∇A,           A_t=e₁ b B_t/k,
    n=det P=1+b d+B ∂₁b/k,               v=−e₁ b B_t/(kn).

For large k, n is positive, so the map on each longitudinal line is
strictly increasing and onto. `A_t+Pv=0` and `∂t n+div(nv)=0`
exactly. The body Gram matrix `h=P(I−vvᵀ)Pᵀ` is positive definite;
`s=√det h=n/Γ`, `Γ=(1−|v|²)^(−1/2)`. Thus

    ∫(sΓ−1) dx=0,        s−1=b d+O(1/(kL)+1/k²).

In fact the integral vanishes on each full line by the fundamental
theorem. In the cube the first error term is absent; `n=1+d`
exactly. The proper mean need not be one: `s−n=−n|v|²/(1+1/Γ)`.
The cell mean condition avoids a secular primitive; a persistent
nonzero mean on a long interval would require growing end displacement.
All error bounds hold also after any fixed number of `∂t,k⁻¹∇`
derivatives by the formulas. In particular `v,v_t=O(k⁻¹)`,
`∇v=O(1)`, `Dv=O(k⁻¹)` for `D=Γ(∂t+v·∇)`, whereas `∇s=O(k)`.
Labels and velocity are exactly identity and zero outside the loop.

**Several fast axes (additional sufficient condition).** For smooth
mean-zero d on the three-torus one can instead choose a periodic lift
`G(t,p,y)=y+B(t,p,y)` with `det G_y=1+p d(t,y)` for `0≤p≤1`.
For example set `ρ_l=1+(1−l)p d`, `0≤l≤1`; flow from l zero to one
by `p∇Δ⁻¹d/ρ_l` on the cell. The auxiliary continuity equation
`∂lρ_l+div(ρ_l velocity)=0` gives the determinant and the lift is
identity for zero input. This is a recipe for labels, not dynamics.
Use `A=x+B(t,b(x),kx)/k`. Then `P=G_y+O(1/(kL))`,
`v=−P⁻¹A_t`, and the same estimates follow with global compensation
by change of variables (no linewise claim). The compact local
diffeomorphism perturbing identity is global by properness and degree
one. Require additionally

    sup λ_max[(1+p d)^(2/3)(G_y G_yᵀ)⁻¹] < 1.15

over time, p and cell, for the shape argument below. This holds for
sufficiently small multiples of each fixed smooth profile by smooth
flow dependence; amplitude alone is not used to bound general shape.
The harmonic estimate below rotates the polar axis per Fourier vector
and sums with `N>3`. Constants in amplitude estimates for this extension
may depend on the normalized profile.

### 2. Whole-slab R1 bounds

Write `C=s^(2/3)h⁻¹`, `Y=γ⁻¹C`. Up to a uniformly vanishing error,
C has eigenvalues `r^(−4/3),r^(2/3),r^(2/3)` with `r=1+b d`.
Thus `C≤βI` with `β=1.15` for sufficiently large k, including corners.
Also `|s−1|<1/12`. Along each parcel use the exact equations

    τ Dγ=C−(tr Y/3)γ,          Dχ=α s tr[(dev Y)²]/(2τ).

While γ is positive its determinant stays one and `tr Y≥3` by
similarity to a positive symmetric matrix of determinant one. Hence
`τ Dγ≤βI−γ`, giving `β⁻² I≤γ≤βI` by integration and determinant.
This closes continuation and gives `tr Y≤3β³<5`. Heat is nonnegative.
These are the [bounded acoustic box](AST-CUBIC.md#all-directions-including-anisotropic-material)
hypotheses for every field value. On this finite slab heat is bounded
above too, so compactness gives strict uniform speed margins for the
material. The canonical fronts remain luminal.

More quantitatively `C−I=O(a)` for k large enough for the chosen
profile (zero profile trivial). Applying the same comparison with
`1+O(a)` gives `γ−I,Y−I=O(a)`, `Φ=(tr Y−3)/2=O(a²)` by determinant.
Thus shear stress is `O(αa)`, `Dγ=O(a/τ)` and
`0≤Dχ≤C₀ αa²/τ`, `0≤χ≤C₀ αa²T/τ`. No fast spatial derivative enters
the production law. In coordinates `y=kx` the transport velocity kv
and all coefficients from A's gradients are uniformly smooth. Smooth
ODE dependence along the flow (differentiate in y and apply Gronwall
on `[0,T]`, then use transport for time derivatives) bounds all fixed
scaled derivatives of γ and χ. In particular lab rates are bounded;
ordinary spatial gradients can cost k per derivative.

### 3. Why the reciprocal force has bounded power

One must control field derivatives too. Here is a sufficient estimate
from zero data, independent of any desired field outcome. Put
`z=s−1`, `F(U,z)=−V_U(U)−H_U(U,z)` with [Q1 potential](AST-CHARGE.md)
and `H=sin φ z³/3+sin ψ z⁴/4`. Solve `U_tt−ΔU=F(U,z)` exactly.
For comparison only, at each `p∈[0,1]` solve the zero-data ODE

    W_tt=〈F(W,p d(t,θ))〉.

Its energy `|W_t|²/2+V(W)` has derivative bounded by a constant times
its square root since `H_U` is bounded. Coercivity and smooth parameter
dependence bound W and its fixed derivatives through T. Set `A₀=W(t,b(x))`;
`ΔA₀=O(L⁻²)`. In the wave equation for `U−A₀` the source consists of
the Lipschitz difference in U while `|U−A₀|≤1`, errors
`O(L⁻²+1/(kL)+k⁻²)`, and the zero-mean part of `F(A₀,b d)`.

The retarded wave integral of this last part is `O_T(k⁻¹)` uniformly.
Indeed expand in nonzero θ harmonics j; coefficients and their first
slow spatial derivatives are `O_N(|j|⁻ᴺ)`. On the sphere of radius ρ
parametrize by `u=ω₁` and azimuth, measure `du dϕ`. Integrate
`exp(ijkρu)` once by parts in u. Endpoint terms are bounded and
`|∂uω|=(1−u²)^(−1/2)` is integrable. The spherical average costs at
most `C_N(1+ρ)|j|⁻ᴺ/(|j|kρ)`; Kirchhoff's factor ρ cancels the
denominator in radius. Summation and time integration prove the bound.
The other terms use the absolute kernel of mass ρ. Volterra Gronwall
therefore gives `‖U−A₀‖∞≤C_T(L⁻²+k⁻¹)`, closing the bootstrap by
choosing L then k. For each finite k bounded U continues the smooth
semilinear solution: successive spatial derivatives satisfy linear
wave integral estimates with bounded lower derivatives.

Differentiate the retarded formula in time at fixed integration radius.
The initial source vanishes; `z_t=O(1)` and another Gronwall estimate
gives `U_t=O(1)`. For space differentiate instead in
`∫_{|x−y|≤t} F(t−|x−y|,y)/(4π|x−y|) dy`, abbreviating the composed
source by F. Again the boundary term vanishes; the two kernels are
bounded by constants times `|x−y|⁻²` and `|x−y|⁻¹` against bounded F
and its total lab time derivative. Hence `∇U=O(1)` as well.

Now prescribe the spacetime four-force evaluated on this solution:

    f^ν=∂μ T_m^{μν}+H_U·∂^ν U.

Use [full R1 stress](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter)
with energy addition H and pressure addition `sH_s−H`. Label continuity
and the rates cancel the comoving energy equation including exchange,
so `u_material·f=0`, `f⁰=v·f_sp`. The actuator supplies no direct
doublet source. Stress is smooth on the bounded state range, with
bounded time derivative and `O(k)` spatial derivatives. Consequently

    |f_sp|≤C k,       |f⁰|≤C,       ∫₀ᵀ∫ |f⁰| dx dt ≤ C T |Q_{R+L}|.

Outside the patch the bath stays at rest and H and its first derivatives
vanish even where waves arrive. The collar costs `O_T(R²L)` absolute
work and at most that order in stored heat; a fixed additional buffer
of width T costs `O_T(R²T)` for `R≥T`. Wave comparisons to a periodic
interior are exact inside `Q_{R−t}` by finite propagation for identical
proper-density input. These volume bounds do not make absolute collar
energy small as R grows. Neutral means mechanical only, not zero
instantaneous total thrust. If needed, use disjoint reflected copies
under all signed coordinate permutations about a common origin with
trivial stabilizer of the cube center. Symmetry cancels integrated
polar force and axial torque (transform labels too); separate by more
than `2T` to preserve each local history.

### 4. Work at closure and true release

At T, `P=I,v=0,s=1,C=I`. The [signed work identity](AST-CHARGE-COST.md)
reduces exactly to

    ∫₀ᵀ∫ f⁰ = E_field(T)+∫ [χ(T)+α Φ(T)] dx.

No cold density or kinetic residue remains. Neither γ nor χ was
prescribed at closure. In particular a nontrivial strain excursion
with `C≠I` somewhere must produce heat: zero production throughout
would imply `γ=C` and `Dγ=0` everywhere. A residual spatial stress
generally requires nonzero holding force even though power is zero.

If held at identity for time H₀, the doublet evolves autonomously
and `χ+αΦ` is pointwise constant. By [held relaxation](SC1-RELAX.md#2-state-and-algebraic-rates)
the eigenvalue spread of γ decays at least as `exp(−H₀/τ)`.
Determinant one gives the same order for `γ−I`; hence the limiting
heat is `χ(T)+αΦ(T)`. For fixed scaled derivative order the decay
also holds with exponent `−H₀/(2τ)`: after uniform entry near I the
trace-free log equation has linear part `−I/τ` and quadratic remainder;
differentiate, use contraction at rate `3/(4τ)` and induct on order
with products of lower derivatives. Thus holding force costs at most
`O(k exp(−H₀/(2τ)))` locally; heat gradients do not enter the static
pressure. These holding statements apply through smooth field evolution.

Removing f at T gives continuous Cauchy data, no impulse, generally
an acceleration jump. Identity thereafter is **not** an unforced
solution unless residual stress stays balanced. For a smooth cutoff
at fixed finite k,R one may instead continue the computed holding
force multiplied by a flat step from one to zero over time ε. Prescribe
its spatial components and use `f⁰=v·f_sp` on the actual motion.
The labels then need not close exactly at the end of that extra step.
For short smooth restart one may first hold until γ is close to I:
at rest the [local label reduction](AST-CHARGE-MECH-EXIT.md#L158)
applies with unit bulk tangent and added heat inertia (the heat
coefficient of `det P` is a spatial null minor at frozen χ; equivalently
subtract its local frozen Taylor quadratic in the symbol). Transport
couplings use the same invertible acoustic matrix. For fixed smooth
data, spatial Sobolev energy estimates on a short common interval use
bounded spatial force norms, not time derivatives of the step. Relative
to holding, the integrated forcing difference is `O_{k,R}(ε)`, hence
so is the state difference in one lower Sobolev order by the linear
difference estimate, taking order high enough for C¹ control. This
only describes the switch, conditional on smooth data at its start.
No k-uniform free lifespan, small released gradients, cold return or
field selection follows.
