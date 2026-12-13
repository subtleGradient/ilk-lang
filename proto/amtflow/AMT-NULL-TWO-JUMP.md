# Can a conservative shock replace the steepening wave?

## Freeze AT234

At a small nonzero state along [AT233](AMT-NULL-TWO-RESONANT.md),
test nearby two-state planar jumps of the differential
family in [AT229](AMT-NULL-TWO-CONE.md). Require gradient
compatibility, full gauge fluxes, both clock currents,
translation energy and momentum. Permit transverse field
variations and departures from the simple-wave curve.
Seek a signed leading conservation defect and distinguish
local rejection from nonexistence of weak solutions.
Analytic only.

## Result · the local compressive shock loses translation work

Fix sufficiently small **nonzero** w on the outgoing
[AT233 differential curve](AMT-NULL-TWO-RESONANT.md).
For every sufficiently small nontrivial jump from
that left state in this characteristic family, the
clock and gauge conservation laws force a nonzero
translation work defect. In particular a compressive
jump dissipates energy. The conclusion includes nearby
right states not assumed to be on the simple curve.

### 1. Include all physical rows before restricting the shock

Use the original canonical chart of [AT229](AMT-NULL-TWO-CONE.md)
and the conservation law `U_t+f(U)_x=0` in planar
geometry. Across a surface of speed s the longitudinal
b,D entries agree by the divergence constraints,
and each transverse clock gradient agrees by spatial
compatibility. All these fixed entries are zero on
the left. The dynamical U comprises both longitudinal
clock gradients, both temporal momenta and the two
transverse components each of b,D. The gradient flux
is minus the rate, the clock momentum flux is the
spatial current, and the other four rows are the
Maxwell curls. Thus `Δf=s ΔU` includes time-gradient
compatibility, induction, Ampère and both shift
currents. Here Δ means right minus left.

The Legendre energy η is strictly convex and has
translation flux Q with `Q′=η′ f′` in these variables
by the local work identity (or the constant symmetric
Hamiltonian matrices). Removing tangent terms and their
conserved fluxes does not affect the jump residual.
The temporal and normal stresses are the full symmetric
translation currents. No entropy-production channel
has been introduced.

At the axial left state the longitudinal rows decouple
to first order from transverse polarizations by rotations.
The latter have speeds near ±1 by continuity, separated
from c. In the divided longitudinal pencil of AT233
the two outgoing roots have scaled shifts tending to
`−12 c h⁴` and zero. Thus for fixed sufficiently small
nonzero w the differential eigenvalue λ is simple
in the full eight-row system. Its gradient direction
r is the derivative of the canonical simple curve,
normalized by `r_g₂=1`.

### 2. The actual nearby jump family

Put `z=Δg₂`. Write `ΔU=z V` with `V_g₂=1`. The
equation to solve is

    [∫₀¹ f′(U_L+t z V) dt − s Id] V=0.

At z zero its solution `(V,s)=(r,λ)` is regular:
the derivative in V on the normalization hyperplane
maps bijectively to the range of `f′−λ Id`, and
the speed derivative supplies the missing direction
−r by simplicity and symmetrizability. Thus there
is a unique smooth local branch. It exhausts small
jumps with speed near λ: normalized limiting jump
directions must belong to this one-dimensional
eigenspace. Axial rotation is a symmetry preserving
the left state and z, so uniqueness forces both
transverse vectors to vanish **on the branch**.
This is a conclusion, not an imposed polarization.

Differentiating at zero and contracting with a left
eigenvector normalized on r gives

    s′(0)=½ ∂r λ=½ λ′(w).

Indeed the derivative of the averaged Jacobian is
`f″[r,·]/2`; the last equality uses the simple
curve's own normalization. Constants and the
admissible jump radius may depend on the small
spectral gap at w. This is not uniform through w zero.

### 3. Signed defect

Define `D_E(z)=ΔQ−s Δη`. Differentiating the actual
jump equations and using the entropy pair gives

    D_E′=s′(z) [η′(U_R)·ΔU−Δη].

The bracket is positive for z nonzero by strict
convexity and equals `z² rᵀη″(U_L)r/2+O_w(z³)`.
Therefore

    D_E=λ′(w) [rᵀη″(U_L)r] z³/12 + O_w(z⁴).

The fourth-order error is bounded by the local
supremum of the fourth derivative divided by 24
times `|z|⁴`. At zero displacement the reduced
longitudinal energy at rest has quadratic form
`Σ(3 δa_i²+δg_i²)` for its Hessian, since the
interaction V starts at fourth order and the
partial elimination is stationary. With gradient
direction `(−1,1)` and rates `−c` times it the
contraction tends to four. Using AT233,

    D_E = [−8 c h⁴ w+O(w²)] z³ + O_w(z⁴).

For each such w the sign is strict for sufficiently
small z. A compressive jump has `λ′(w) z<0`,
so `D_E<0` in this right-minus-left convention.
Adopting just an entropy inequality would lose the
measured work, not supply a conservative completion.

For completeness on the now longitudinal branch let
`J_i=j_i^x−s j_i⁰`, constant across the jump. At
zero gauge displacement and vanishing transverse fields,
the momentum residual is `D_P=ΔL−Σ J_i Δg_i` and
`D_E=Σ J_i Δa_i+s ΔL=s D_P` by compatibility.
Transverse traction and transverse momentum are zero.
Thus normal momentum also fails at these nonzero
speeds. The applied stresses include the algebraic
electric response through the reduced L; the gauge
displacement term itself is zero. A nonzero residual
four-vector cannot be removed by jointly boosting
the surface and the clocks.

This excludes a nearby two-state conservative shock
in the breaking family. It does not exclude compound
waves, radiation over a finite interaction region,
new state carrying the missing work, or measure-valued
limits; none is derived here. In particular no weak
continuation is admitted. Analytic deduction after
`4f64c81`.
