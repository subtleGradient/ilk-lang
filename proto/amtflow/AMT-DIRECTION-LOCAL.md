# Does the directional comparison admit nonlinear causal evolution?

## Freeze AT54

Combine [AT53](AMT-REFERENCE-DIRECTION.md) with [AT39](AMT-ENTROPY-LOCAL.md).
Require a smooth symmetric hyperbolic extension for exact compatible
label gradients, six gauge entries, entropy and relaxing metric in
the weak domain. Include stationary-parameter gradients, nonzero
background field, moving Gauss constraints and the material null
correction. Test whether the prescribed first-curl motion is realizable
locally with a spatial body force. Distinguish a sufficient regular
domain, the η cone and PP identification. No campaign.

## Result · short-time evolution of the proposed coupled model

The directional action and relaxation law give a local smooth
initial value problem with η support in the weak domain. The
first-curl control is realizable by a calculated force in this
model. The initial material reference, gauge variables and specific
entropy are **not** recovered from an arbitrary PP tensor slice
by this theorem.

### 1. State and off-constraint system

Use [the moving action](AMT-ENTROPY-EXCHANGE.md) with
[the directional polarization and work](AMT-REFERENCE-DIRECTION.md).
In Cartesian reference labels keep the reference metric constant
identity. Take 12 components of three independent spacetime
one-forms Ψ with spacelike span, six components of the gauge
two-form K and six material parameters z (specific entropy ζ
and log of the unimodular natural metric γ). The future normal
u and all rest projections are algebraic. These 24 coordinates
are for evolution, before constraints. They need not be separately
archived when recoverable by replay.

Let ℒ be the scalar action excluding the volume element. Take the
proper parameter rates of AT45 with the directional derivatives of
AT53. Write `D=u·∂`, use spatial rest legs `E_i`, and set
`P^A_i=Ψ^A(E_i)`, `F=P⁻¹`. Use these equations also off constraint:

* `i_u dΨ^A=0` and the prescribed six rates `Dz=source`.
* Set the spatial projections of `div (*K)` and
  `div(∂ℒ/∂K)` to zero, with * the η Hodge dual. For each
  antisymmetric tensor this leaves its divergence parallel to u.
* For each rest direction i set

      −P^A_i ∂μ(∂ℒ/∂Ψ^A_μ) + ℒ_z·∂i z
        + (1/2) N_ijkl F^k_A (dΨ^A)(E_j,E_l) = f_i.

Here spacetime divergences are in inertial coordinates, `∂i=E_i·∂`
in the parameter term, and f is an algebraic four-force orthogonal
to u, e.g. a prescribed lab spatial profile with power set by the
actual velocity. N is the constant rest-frame **addition to the
positive spatial stiffness** defined below. With closed Ψ and both
gauge laws, the [diffeomorphism identity](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
gives exactly this spatial equation without the correction. In
detail the label Euler derivative is `−∂μ ℒ_Ψμ` since the
reference metric is constant in label coordinates. The scalar
parameters contribute `+ℒ_z·∂i z`, not zero: they are not
extremized. The temporal projection vanishes by their rates.

### 2. Tangent changes, not changes of physical variables

At any event freeze the material tetrad while taking variations.
For the principal part write

    v_i=−F^i_A δΨ^A(u),       P_ij^var=−F^i_A δΨ^A(E_j),
    x=(v,e),    y=(P^var,g),     p=δz,

where e,g are electric and magnetic variations of K in that
**fixed** inertial tetrad. Boost effects in the constitutive
rest fields are included by differentiating ℒ. This linear
map on amplitudes is invertible. The compatibility equations
give `D y=T_j ∂j x` where
`T_l(v,e)=(v⊗l,l×e)` on contraction with a spatial normal l.
Use the full action Hessian for fixed parameters, before correction,

    δ²ℒ = x·U x+2 x·V y−y·H₀ y     (p=0).

In particular the electric momentum is the varied inertial
displacement, not just the comoving electric entry. Set
`H=H₀+N` where N acts only on the gradient block: subtract the
bare cold reference material spatial stiffness there and replace
it by `α|P^var|²+(1+α/3)(tr P^var)²`. The [reference acoustic
form](SC1-CONE.md) is identical for every rank-one increment,
so `N_ijkl=−N_ilkj`. In the spatial equation above the correction
has symbol `−N_ijkl ∂j P^var_kl`. This is precisely the change
`−H₀→−H` in the action's spatial derivative. The multiplication
by F is outside the derivative; no derivative of F or N was
added to the original compatible equations.

Let `L_yz` denote the matrix of mixed y,z derivatives of ℒ in
the fixed linear amplitude coordinates. Define a map Q into y
by

    (Q p)_P,ij = (L_yz p)_P,ij + δij ℒ_z·p,
    (Q p)_g    = (L_yz p)_g.

The extra trace term is exactly the explicit parameter force.
The temporal mixed term `L_xz Dp` is removable because `Dp=0`
in the principal system. In the label rows the sign follows
from `δΨ=−P(v,P^var)` in the fixed basis. In the gauge rows
`ℒ_g=−H_magnetic`, `ℒ_e=d` and the adjoint of `l×` is `−l×`.
Thus the complete principal equations are

    Dp=0,          Dy=T_j ∂j x,
    U Dx+V Dy=T_jᵀ ∂j(H y−Vᵀ x−Q p).

All coefficient derivatives here are understood in the original
quasilinear rows before freezing. This is a principal calculation
at every state, not a prescription to differentiate a state-dependent
tangent transformation as though it were a new field.

### 3. Absorb stationary gradients and bound the cone

Use `Y=y−H⁻¹Q p` on variations. In the [weak frozen domain](AMT-REFERENCE-DIRECTION.md#4-full-weak-frozen-symbol-not-just-the-selected-pole)
U and H are positive definite. Then `D Y=T_j ∂j x` at principal
order. Eliminate Dy from the last row and multiply the Y equation
by H. The block matrices in direction l are now symmetric:

    time:     diag(U,H,I),
    spatial:  [ V T_l+T_lᵀ Vᵀ    −T_lᵀ H    0
                −H T_l              0         0
                 0                  0         0 ].

In particular no derivative of a stationary entropy or memory
offset remains unmatched. On adding either sign σ of the spatial
form to the time form, the result is

    |p|² + (Y−σ T_l x)·H(Y−σ T_l x)
         + x·U x+2σ x·V T_l x−(T_l x)·H(T_l x).

The last three terms are the [null action test](AMT-ENTROPY-COMMUTATOR-MARGIN.md#2-uniform-null-estimate)
with the directional derivative bounds of AT53. They are nonnegative
for all unit l. Hence any η timelike time covector of the future
orientation gives a strictly positive matrix. A congruence as in
[AT39](AMT-ENTROPY-LOCAL.md#2-a-positive-principal-system-on-all-18-variables)
returns smooth symmetric matrices in the original coordinates.
No integrated change of variables or simultaneous diagonalization
of the material metrics is needed.

### 4. Compatibility and actual local solutions

Use data on an inertial plane, `H^k` deviations from a constant
cold rest state on all space, integer `k≥3`, range in a compact
regular subset of the weak domain. Require the initial spatial
pullbacks of Ψ closed, and both Gauss constraints, i.e. the normal
components of the two inertial gauge divergences vanish. These
constraints contain only tangential derivatives by antisymmetry.
They do not require a nonlocal update after each time step.

The quasilinear symmetric hyperbolic Cauchy theorem yields a unique
short-time solution continuous in `H^k` relative to rest with
time derivative in `H^(k−1)` for zero or smooth compact prescribed
spatial force. Smooth data give smooth solutions. Uniform positive
time bounds are required only on compact state ranges; the result
does not claim a uniform lifespan in raw label conditioning.
Integrating the symmetric difference energy on shrinking η balls
gives finite dependence: the lateral flux has the required sign
by §3, coefficient derivatives and differences times a known
solution gradient cost at most a bounded multiple of the energy.

For each gauge divergence `j^μ` the spatial equations give
`j^μ=c u^μ`, while `∂μ j^μ=0` identically. The initial normal
constraint implies c zero and the transport equation preserves
it. The material forms satisfy `Lie_u Ψ=0` by Cartan's identity;
initial closure including the temporal components from `i_u dΨ=0`
therefore persists. The constrained solution solves the original
stress balance. Every smooth compatible solution conversely
satisfies the extended equations. Unlike auxiliary labels in
AT39, the reference metric here is physically used: no claim
of equivalence under resetting the reference is made.

For the [first-curl drive](AMT-ENTROPY-COMMUTATOR.md#3-exact-early-time-shape-jets)
first solve the prescribed-motion equations locally. The [AT51
effort formulation](AMT-REFERENCE-PREPARE.md#2-remove-the-apparent-loss-of-a-derivative)
works with M reconstructed from the advected reference, since its
material rate is algebraic in the prescribed gradient and shape.
Only local positivity of S near rest is needed. With smooth compact
velocity data and cold exterior this gives a smooth short-time
solution, compatible Ψ and compact spatial residual `div T`.
Prescribe that spatial force as a function of bath position and
time, setting power by the evolving velocity. The temporal identity
and uniqueness now realize this motion in the coupled system.
Thus the nonzero AT53 coefficient is more than a formal recurrence
of jets in this **proposed** model. It is still a specifically
controlled start, with no claim of free capture.

The proof does not establish the [PP velocity sum](AMT-ENTROPY-VELOCITY.md),
the instantaneous load work, the `cq` optical cone, a global
smooth domain or physical continuation through shocks. It is a
local analytic gate for one comparison only. Analytic deduction
after `4f6cdba`.
