# Can the proposed shock heat law support a planar weak evolution?

## Freeze CJ2

For [CJ1](AST-CUBIC-SHOCK.md) near cold rest in flat η, fixed
positive proper R1 time, bounded C3, axial motion only, test
existence on each fixed finite horizon for sufficiently small
bounded-variation data on the line. Require conservative stress,
label and memory equations, finite propagation, field-gradient
compatibility, no extra stored physical state and nonnegative
heat production including the shock part. Test a transported
reduction of the field value to avoid a spurious stationary
characteristic. Address repeated speeds and approximation errors
explicitly. No uniqueness, 3D closure or admission presumed.

## Result · small planar BV existence for a proposed extension

On any prescribed finite time interval there is a weak solution
for sufficiently small total variation of compatible compact
perturbations of rest, with initially nonnegative heat. The allowed
variation depends on the horizon and law. This uses a **new weak
admissibility assumption**: transport memory without an impulse,
conserve stress, and allow positive singular production of retained
heat. No claim of uniqueness among weak solutions is needed. This
is a one-dimensional theorem per unit transverse area, not a
continuation theorem for the compact 3D cutoff in CR4.

### 1. A conservative enlargement with no new physical variable

Use coordinates `(t,x)` in the far-rest bath, `c_light=1`,
`n=sΓ`, `Γ=(1−v²)^(−1/2)`. The frozen axial memory is
`γ=diag(exp l,exp(−l/2),exp(−l/2))`. Let `e=e(s,l,χ,U)` be
the [R1 energy](SC1-RELAX.md#L61) plus bounded C3 interaction H,
with `C=diag(s^(−4/3),s^(2/3),s^(2/3))`. Write

    p=s e_s−e,   h=e_s,   J=shΓ² v,   E=shΓ²−p,
    U=(φ,ψ),    Π=U_t,    D=U_x,    A=H_U.

J and E contain the material interaction, not the canonical wave.
For axial proper rate `u·∂l=L(s,l)`, R1 gives
`L=(dev(γ⁻¹C))₁₁/τ`, `−e_l L=R_loss≥0`. The transverse
log rates are then `−L/2`. Use the following balance law, columns
being density, flux and source:

    n       nv          0
    J       Jv+p        −A·D
    E       J            A·Π
    nl      nvl          s L
    nU      nvU          n(Π+vD)
    Π       −D          −V_U−A
    D       −Π           0

The last three rows are doublets. The independent scalar value is
represented by `nU` **instead of** U. D is a first-order reduction
constraint reconstructed from U, not extra physical history. The
other inversion is smooth near rest: after n,l,U, the momentum
derivative in v is `m+1`, and the energy derivative in χ is one.
The axial label is a primitive of `(−nv,n)` in `(t,x)`.

Why transport nU? Making U a static family in the homogeneous
solver would put a speed zero through the material contact at
v zero. The displayed choice joins the existing contact family
and makes the homogeneous material system ordinary axial relativistic
elasticity with advected parameters. It does **not** change the
physical propagation of the field, as proved below. In smooth
solutions projection of stress divergence onto the four-velocity
gives

    s u·∂χ + e_l u·∂l + A·(u·∂U) = Γ A·(Π+vD).

The U terms cancel even before derivative compatibility is used.
Thus `(nχ,nvχ)` is a smooth companion current with production
`R_loss`, zero for the homogeneous system. This cancellation would
fail if the reciprocal force were dropped in the source step.

### 2. The homogeneous local Riemann solver

In the small neighbourhood take χ provisionally on both sides of
zero for smooth coordinates. The material speeds are
`(v±c_s)/(1±v c_s)` and v of multiplicity four, where
`c_s²=s e_ss/e_s` at fixed l,χ,U. This follows by linearizing
number and momentum in the material rest frame and transforming
the normal covector. The two simple acoustic fields are genuinely
nonlinear: at cold rest the derivative of the right speed along
the right rarefaction parametrized by s is
`c(1−c²)+(C₃−(K−w)c²)/(2wc)=G/(2wc)>0`
in [CJ1 notation](AST-CUBIC-SHOCK.md#3-weak-shocks-and-the-sign-test)
with `C₃=e_sss`; reflection handles the left. This strict condition
and all spectral gaps persist on a sufficiently small open set.
The wave block is independent in the homogeneous step, with
constant speeds ±1 each of multiplicity two.

The v eigenspace is exactly the tangent of `v,p` constant.
Indeed arbitrary changes of l,χ,U there determine s by `p_s>0`,
and the jump equations hold at speed v. These four parameters give
one contact fan, not four ordered waves at infinitesimally different
speeds. Two successive pure contacts compose exactly by addition
of their parameter differences; the two light families likewise
compose by vector addition. The acoustic curves keep l,U fixed
by the nonzero through-flux. Use the local Lax shock and rarefaction
curves for the two simple fields, parametrized by signed density
change with orientation chosen positive for rarefactions. Equivalently
the shocks follow from the [two normal flux equations](AST-CUBIC-SHOCK.md#2-energy-and-momentum-require-a-different-jump)
at the given upstream state; the weak branch for h is smooth and
the j² quotient extends smoothly by cancelling the common density
difference. The curves agree to second order at zero strength as
for a simple genuinely nonlinear field (differentiate the
Rankine–Hugoniot identity twice). Their speed ordering, including
the contacts, is strict between families. The combined tangent
frame is invertible, giving the local solver by the inverse function
theorem. No eigenvector selection inside a repeated cone is needed.

Heat is constant on acoustic rarefactions. A compressive shock
in its own through-flow orientation has `[χ]>0`: the first two
Taylor coefficients vanish for every nearby upstream state,
not merely at the reference. Indeed expand
`h₂²−h₁²−(p₂−p₁)(h₂/s₂+h₁/s₁)` at fixed upstream χ using
`p_s=s h_s`; the linear and quadratic terms cancel. The implicit
derivative in downstream χ at zero strength is `2h₁>0`.
The cubic coefficient is continuous and strictly positive for
the required heat at rest by CJ1. Both Lax shocks have increasing
density in the material through-flow direction. The contact has
zero through-flux. Thus the homogeneous solver preserves χ≥0 and
produces nonnegative heat as a distribution. The source ODE also
preserves this sign since it fixes n and gives `(nχ)_t=R_loss`.

### 3. Small variation and existence

Here are details of the Glimm random-choice argument to specify
how multiplicity and the source enter. This is an existence proof,
not a numerical campaign. Use Cartesian vector strengths on each
repeated contact, signed scalar strengths on the acoustic curves,
and their norm sum for fan size. A split rarefaction has additive
strength by the density parameter. Splitting a contact by sampling
means taking the entire jump on one side. For two consecutive
small fans of strengths α,β the outgoing strengths differ from
componentwise sums by at most

    C D(α,β),    D=Σ_{i>j}|α_i||β_j|
                   + Σ_{i acoustic, at least one shock} |α_i||β_i|.

This includes shock–shock interactions as required by the
[independent review](AST-CUBIC-BV-REVIEW.md).

Indeed reorder the curves into increasing speed order. Interchanging
two out-of-order curves costs their strength product by bounded
mixed derivatives and equality when either is absent. Merging like
curves has the same product bound, zero for successive rarefactions
or contacts of one family. Applying the uniformly Lipschitz inverse
fan map transfers the endpoint error to strengths. The estimate
also holds for partial fans. This is the interaction argument that
would be missing from a direct appeal to strict hyperbolicity.

Take piecewise constant cell data, evolve disjoint Riemann fans
with time step below half a cell width, and sample at one common
uniform random offset per row, independent between rows. The new
Riemann problem between consecutive samples joins the remaining
tail and head of adjacent fans (possibly empty). Each old wave is
partitioned exactly once. Let V₁ be total strength and Q₁ the sum
of products over approaching pairs as in D. The unsourced step
increases V₁ by at most `C ΣD` and changes Q₁ by at most
`−ΣD+C V₁ ΣD` for small V₁. To see the second estimate, all
approaching products inside a joined pair disappear; the outgoing
fan is ordered. Products against other waves cannot increase under
componentwise addition and cancellation except for the strength
errors above, since positive and negative parts are subadditive.
Splitting a rarefaction adds no approaching self-pairs. Hence
`V₁+C₁Q₁` does not increase for large fixed C₁ and small variation.
Initial sampling can use cell averages of the primitive states
with nonnegative heat; the constraints need hold only in the limit.

Apply the exact local source flow for one time step Δt to the
sampled states. It fixes the background and is identity plus
`O(Δt)` in C¹. Each outgoing fan changes by `O(Δt)` times its
strength, by smooth dependence of the inverse solver and its
vanishing on identical states. Thus the functional grows by at
most a factor `1+C Δt`. For a fixed horizon choose initial
variation sufficiently small that this estimate keeps the solution
within the solver neighbourhood. Distance from the far rest state
is bounded by total variation. This argument does not require
small support length, but uses compact support for the following
global compactness estimates.

For clarity, a sampled step need not conserve cell totals exactly.
The spatial L¹ change at each sampling is bounded by cell width
times total variation; homogeneous flow and the source cost
`O(Δt)` in L¹ on the bounded affected region. Use a fixed positive
time-step/width ratio below 1/2. These estimates give subsequential
local L¹ compactness and a time-continuous L¹ limit by BV spatial
compactness and the time modulus `C(|t−s|+Δt)`. For any smooth
compact test the sampling error in a density integral has conditional
mean `O(width²)` (cell averaging against test variation) and absolute
size `O(width)` per row. The centered sum has variance `O(width)`
by martingale orthogonality. Along dyadic widths it tends to zero
almost surely for a countable dense test family, also for the
heat density. Source ODE quadrature costs `O(Δt²)` per row in
the weak balance. Thus in the limit all displayed equations hold
and `∂t(nχ)+∂x(nvχ)≥R_loss`. Finite support bounds used here
follow even from the coarse cell stencil on a fixed time interval;
that stencil is not the physical cone.

### 4. Remove the auxiliary transport and identify the defect

The last row gives a Lipschitz primitive W with `W_t=Π,W_x=D`,
initialized with the compatible field value. Then
`∂t[n(U−W)]+∂x[nv(U−W)]=0` by the weak product rule, with zero
data. Test against smooth functions of time and the axial label
`a_x=n,a_t=−nv`. This Lipschitz coordinate is bi-Lipschitz on
each slice since n is bounded away from zero. Lipschitz tests
are justified by smooth approximation in W¹,¹ against bounded
currents. Changing variables to a shows `U−W` is time constant
there, hence zero. The identity also gives the correct initial
trace. Thus U is continuous and the physical wave equation holds
without an artificial material-speed field branch. Its stress has
the usual exchange by the linear wave energy identity with bounded
source (mollify Π,D); the material and scalar energy and momentum
sources cancel exactly.

The solution is BV in spacetime locally by the variation and time
estimates. The diffuse BV chain rule for the companion current
therefore gives equality with `R_loss` away from the jump part,
including the Cantor derivative. At jumps use the conserved
currents. A material jump near rest is a contact or belongs to
one of the two local Hugoniot branches; a light jump can change
wave derivatives but not the material state by the spectral gap.
Thus the heat defect is precisely the positive through-flux times
the heat increment on shocks with the [CJ1 proper measure](AST-CUBIC-SHOCK.md#5-proposed-repair-and-remaining-stop).
No undetermined sink remains. The transported log memory then
also gives the tensor memory current by the same chain rule and
zero memory increment at nonzero flux.

Finally the [recoverable light-cone estimate](AST-CUBIC-APERTURE.md)
applies after shrinking the neighbourhood, with a nonpositive
shock contribution. On a backward cone initially at undisturbed
rest the nonnegative recoverable energy remains zero, so the
material is at rest, the scalar vanishes and shape is relaxed.
The label density is then one, and heat is constant there by the
full energy equation. This proves exterior support inside the
physical light cone from compact rest perturbations, not a general
domain-of-dependence uniqueness result between arbitrary BV flows.

The result supplies a proposed **existence** class. It does not
select a unique continuation of the CR3 launch, bound variation
for its long slab, or extend a planar solution through a three-
dimensional edge. A shock is not a fracture or a contact law.
Analytic deduction after `16354fd`.
