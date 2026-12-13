# Can mechanical work alone drive Q1 out of its acoustic domain?

## CM1 freeze · analytic falsifier

Challenge [CF1](AST-CHARGE-FOCUS.md) at `b355230f93f8` with the original
[Q1](AST-CHARGE.md) couplings, both masses, `α=1/137`, fixed finite
positive [R1](SC1-RELAX.md) clock. OURS, flat η, `c=1`, bath frame on
R³. [Source gaps](RELATIVITY.md) and [independent admission](../../.tasks/task-shatter-relativity.md)
remain open. No campaign.

Predict existence for **some** allowed potential: scale the field mass
small and use weak compact label displacements on a broad plateau.
Generate a negative excursion then positive overshoot by free oscillation.
Require uniform estimates including the compensating shell, both drive
signs, exact reciprocal mechanical force, work and heat, strict loaded
material margins through release, then first upper acoustic exit with
positive bulk stiffness. Check a reduced drive and zero drive. No claim
of small work, generic forcing, or arbitrary fixed potential.

## CM1 result · freeze `53de780`

**Yes for an open range of laws.** The source for φ has only one
sign. It first pushes φ down; inertia takes it above zero on the
return. There is room even for `m=1`: the upper limit `1−4α/3` is
strictly below the magnitude one that would destroy bulk stiffness
on the negative swing. The construction uses that narrow gap.

### A compact motion, not an imposed proper density

Take `M=ε`, `g=λ=η₀ ε²` with small **positive** η₀ (so Q1's potential
inequality holds). Use `z=εt`, `y=εx/L`, large fixed L. In scaled label
coordinates a prescribe the forward map

    y = a + σ ε p(z) B(a),                 σ = ±1.

Choose smooth radial `d=div B`, one on the unit ball, `|d|≤1`,
compact with zero integral. Taper the plateau and compensate with a
disjoint sufficiently broad negative annulus of magnitude below 1/4.
Use `B(a)=a |a|⁻³ ∫₀^{|a|} r² d(r) dr`, smooth and compact. The center
is exactly affine. Take p a nonnegative smooth bump symmetric about
`z₀=0.2`, supported in `|z−z₀|<0.1`, normalized by

    ∫ cos(z−z₀) p(z)² dz / 2 = A = 0.995.

Start at zero time with identity labels, rest, `γ=I`, `χ=0`, and zero
doublet and rates. For fixed L and sufficiently small ε this is a
diffeomorphism, with

    v = σ ε L p′ B,     J = det(∂y/∂a),     s = √(1−|v|²)/J,
    δ = −σ ε p(z) d(y) + O_L(ε²).

These bounds hold with any fixed finite number of scaled derivatives
on the finite slab ending at `Z=z₀+3π/2`. In particular the integral
of `sΓ−1` vanishes; ignoring Γ would not give the stated exact motion.
An infinite synchronous dilation would fail the timelike test.

Evolve the [R1 rates](SC1-RELAX.md#2-state-and-algebraic-rates) along
this map. `C−I=O_L(ε)`; in trace-free log coordinates G for γ the
proper-time equation reads `τ DG=−G+O_L(ε)+O(|G|²+ε|G|)`.
An inward bound on a sphere of radius `const_L ε` gives `G=O_L(ε)`.
Hence `0≤χ=O_L(ε)` even integrating the quadratic dissipation over
`Z/ε`. After `z=0.3`, C is identity and G decays at least as
`exp[−(z−0.3)/(2τε)]` times its release-of-displacement bound.
This also holds for its first label derivatives (differentiate the
stable ODE, with uniformly contracting linear part near zero; during
motion the differentiated forcing is `O_L(ε)` in physical time).

Solve the exact canonical equations with this s. Compute the lab
actuator **on that solution**, then prescribe it as a spacetime
function, not as feedback on perturbations:

    H=(δ²/2,δ³/3),   f^ν = ∂μ T_mat^{μν} + H·∂^ν U.

Use the full [CD1 stress and exchange](AST-CHARGE-DRIVE.md#what-supplies-the-charge-and-pays-for-the-motion),
including `U·H` in e and `s U·H_s−U·H` in pressure. Label conservation
and the rates imply `u·f=0`. Thus `f⁰=v·f_sp`; total excess energy
changes by its integral, with opposite actuator impulse and no flux
at infinity on this slab. Radial symmetry gives zero net spatial
force and torque. Internal charge has source `−det(U,H)`, not an
independent drive. The compact actuator does **no work** after the
map returns to identity, but may still balance residual shear.
Actual removal of that force is addressed below.

### Bounding the whole field, including the shell

In scaled coordinates the zero-data problem is

    U_zz − L⁻² Δ_y U + U = −H/ε² + η₀ (|U|²−|U|⁴) U.

Compare with `U₀=(−d² ∫₀^z sin(z−r) p(r)² dr/2, 0)`. Uniformly through
Z the error in `H³_y` for both U and its z derivative is

    O(L⁻² + η₀ + C_L ε).

Indeed the source discrepancy from the map is `O_L(ε)` in that norm,
including the cubic source. The omitted Laplacian of the smooth
comparison costs `O(L⁻²)`. Bootstrap the error below one: the polynomial
is then bounded in the Sobolev algebra, and the sine propagator divided
by frequency and its time derivative have norm at most one because
frequency is at least one. Integrate through Z and close by continuity,
first taking L large, then η₀ and ε small. This gives smooth existence
by semilinear continuation for fixed parameters, finite propagation
and uniform pointwise errors as small as desired. No limit law with
zero mass or zero interaction is needed.

During the pulse `−0.2 A/cos(0.1) ≤ φ₀ ≤ 0`. Afterwards exactly

    φ₀ = −A d² sin(z−z₀).

Thus the maximum at Z exceeds both `h_m=m−4α/3`, while the minimum
throughout exceeds `−1`. Take pointwise errors below `0.0005`.
Reversing σ leaves the leading rebound unchanged, not the complete
doublet. Halving p quarters its leading amplitude and stays strictly
safe on the held slab. Zero p gives permanent rest.

### Which boundary is reached? Can the actuator really be off?

At fixed shape `e_ss=1+φ+2δψ+2αΦ` stays positive. In local rest axes
the [compatible frozen pencil](SC1-RELAX.md#2-state-and-algebraic-rates)
has inertia `(m+1)I+O_L(ε)` and stiffness

    α I + (1+φ+α/3) n⊗n + O_L(ε)

uniformly in unit n, by smoothness about identity, including heat.
The two transverse eigenvalues stay positive and slow, and the top
one is simple. Memory and heat advect, field derivatives are lower
order in first-order field variables, and the field fronts are lightlike.
The material dominant energy inequalities remain strict by continuity
from `e=m+1/2`, pressure `1/2`; the canonical potential is nonnegative.
This uses the [compressible branch](SC1-DOMAIN.md), not a separate
ban on `s>1`. All speeds are comoving; timelike motion and inclusion
of cones are invariant under joint boosts.

Let R be `(m+1)` times the largest squared material speed minus
`(m+1)`, at a point and direction. On the held trajectory
`R=φ−h_m+O_L(ε)`. The first zero of `max_{x,n} R` exists by compact
support and continuity, after `z₀+π` and before Z. Near that zero
`R_z=φ_z+o(1)` because the remaining memory and its scaled rate are
exponentially small and heat production is quadratic. The crossing
is transverse: by `z−z₀=π+arcsin((h_m+0.002)/A)` the center is
already over, taking the total error below `0.001`. Up to that time
on the rising branch, any near-contact point has `A d²≥h_m−0.003`
and `−cos(z−z₀)` bounded away from zero on the positive side.
Thus `R_z` has a uniform positive lower bound there. At the center
the deformation is isotropic throughout by symmetry, so `γ=I`, `χ=0`
there and the held rebound crosses exactly `φ=h_m`. Elsewhere the
first exit test is the loaded eigenvalue, not that cold threshold.

Now fix these finite parameters. Switch the actuator completely off
an arbitrarily short time **before** held first contact. There is
no impulse. At the switching slice the velocity and its spatial
gradient vanish; even though acceleration changes, the first time
derivative of h (the body Gram matrix) is zero because the temporal
label gradients vanish. The field rates and R1 rates are unchanged.
Thus the right derivative of the comoving eigenvalue in smoothly
boosted rest axes is the same as on the held path.

For clarity, the local smooth restart used here does not require a
strict gap to light. In lab label variables use `P=∇labels`,
`w=∂t labels`, the material Lagrangian `−e`, and `P_t=∇w`. Near the
switch `−e` has positive w Hessian. Make the P Hessian of e positive
by adding a constant spatial null Lagrangian: at identity its
quadratic expansion in `D=P−I` is

    (m+1) N/2 + (1+φ)(tr D)²/2 + α |dev sym D|²,
    N=(tr D)²−tr(D²).

Replace the first coefficient by `α/2` (N is a sum of minors).
This gives `α|D|²/2 + (1+φ+α/3)(tr D)²/2`, uniformly positive.
The Hessian bounds persist in a neighborhood. The label equations
are Euler–Lagrange at principal elastic order, with extra first
derivatives of memory and heat from [R1 momentum balance](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter).
For a first-order reduction multiply compatibility by the positive
spatial Hessian and substitute compatibility in the mixed terms of
momentum: the mixed w block is symmetric (sum with transpose), the
w–P blocks transpose each other. Memory gradients enter only momentum
after substituting their transport rates. At rest the elastic zero
modes have w zero by compatibility, so this coupling has no projection
onto them. More explicitly, at transport speed `v·n` solve the forced
elastic symbol with `δP=b⊗n`, `δw=−(v·n)b`; the resulting acoustic
matrix is uniformly invertible at rest and nearby. These smooth
particular columns triangularly diagonalize the transport coupling
even at coincident zero speeds. The canonical first-order wave block
is separate. This supplies a smooth positive directional symmetrizer
for the local quasilinear Cauchy theorem; curl compatibility propagates.

Consequently nearby switching data have a common short smooth lifespan
and continuous first derivatives, even at the limiting contact slice.
At a held maximizing point and direction the deficit at switch tends
to zero while the right slope stays positive on a common short interval.
Hence sufficiently late switch-off forces an upper crossing **without
further forcing**. Stop at the first global equality; other strict
margins persist by continuity. The mathematical overshoot diagnoses
failure, not admitted evolution. The same short restart preserves
the reduced-drive margin locally.

This is a timed, distributed mechanical countercontrol. The free
interval need not be long. Weak strain over a huge volume does not
recover CF1's vanishing-energy claim. Neither a fixed arbitrary Q1
potential, generic birth, nor an operational superluminal message
has been demonstrated.
