# What can start the first turn in a tensor-only model?

## Freeze AT1

Test whether a smooth local scale-only disturbance can source the
first PP slip or spatial skew under exact solenoidal slip and closed
skew in a fixed inertial congruence. Include reflections, a planar
compression, a genuinely multidirectional scalar, and the exchange
symmetry of identical inputs. Predict an obstruction for first
spatial derivatives and determine the least derivative cost of a
quadratic local escape, with and without independent scale rate.
Check induction, the load restriction, the cone and reaction separately.
Analytic filter only, not a proposed simulation.

## Result · one gradient cannot pick a transverse direction

In the class below, **even a collision of arbitrarily shaped scale
profiles cannot start either skew channel**. This is stronger than
the planar symmetry test. Allowing more derivatives changes the
answer, but the first allowed instantaneous source has a restrictive
angular and frequency signature. These are necessary tests, not a
closure of AMT.

### What is being tested

At [pinned PP §13](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1838)
the restorative force in the stated frame is a gradient of `P_c/q`.
The weak defect-free pair is homogeneous in the skew channels.
Use the [channel ledger](AMT-CHANNELS.md#source-and-assumption-ledger)
for the Lean matrix signs and the distinction between assumptions and
derived equations. The test needs only zero slip implying zero initial
induction, independent of the divergence convention. Extending the
constraints to nonlinear loads is **our test assumption**.

Set `c=1`, use a constant future unit timelike congruence u in flat η,
`D=(I+u⊗u♭)∂`, `dot=u·∂`, and the spatial volume tensor contracted
from u and the spacetime orientation for curls. All products below
are in that positive rest space. Thus the test transforms with the
whole background under a joint boost. In particular vanishing skew
is frame independent. A varying congruence, its acceleration or a
physical drift through another background can provide more inputs.
Do not hold a lab time slice fixed during a boost.

Let `V=v_perp`, `B=t_p ⋆Ω`, `a=1−q`. Impose

    div V = 0,   div B = 0,   dot B = −curl V

using the printed induction convention. Assume initially V and B
vanish on a rest-slice open set, and that no independently specified
skew rates, external vectors, handedness or incoming skew signal
are supplied. An explicit deterministic first-order law must specify
`dot V=J` there. A constraint propagated for all such data requires
`div J=0`. This is a test of a local evolution, not a request to
project away the longitudinal mode.

### Exact obstruction

With only a and Da available, rotation and reflection covariance
force `J=f(a,|Da|²) Da`. At a point with nonzero gradient choose
one transverse coordinate y. The coefficient of `a_yy` in `div J`
is f, and that second derivative can be varied independently.
Thus f vanishes. At zero gradient isotropy gives zero directly.
The same conclusion holds if the scalar rate b is an independent
scalar input with Db: write `J=f Da+g Db` for independent gradients,
and vary `a_yy,b_yy` in the direction normal to both. Extend by
continuity. An axial `Da×Db` is not a polar slip acceleration;
putting it directly into induction changes the Bianchi equation.

The PP load bound does not by itself remove the first test's
freedom. Locally at `0<a<1`, take only the longitudinal load
`|Dh|²=a`. Smooth local eikonal data exist by solving for the
normal derivative on the positive branch with constant tangential
initial h and using noncharacteristic characteristics. This is a
local representation witness, not a physical preparation. Extra
equations restricting the jets, especially of b, must be tested
separately. No division by a at cold rest is needed. If a smooth
unique evolution admits the pure scalar subsystem, its zero-skew
subspace is invariant until boundary influence or loss of regularity.

For exact planar data there is an even simpler check. Rotations
around the normal forbid transverse polar motion, reflection in a
plane containing the normal forbids axial B along it, and a
longitudinal solenoidal V is spatially constant, zero for localized
data. This symmetry also constrains any unique symmetry-preserving
continuation. In [CM's 45° argument](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169)
resolving stress on an inclined plane is valid, but choosing sliding
layers is a further step. Even in rotated coordinates a symmetric
velocity gradient remains symmetric: the other off-diagonal entry
cancels its contribution to curl. The pressure-gradient cross
product vanishes if both scalars are functions of q alone. Material
curl would still require a separate bridge to the PP wedge. None
of this rules out instability to perturbations breaking the symmetry.

### First local quadratic escape

Consider a finite spatial differential polynomial quadratic in a
single scalar around a uniform background. For input wavevectors
k,l the polar bilinear symbol lies in their plane by reflection.
Put `P=k+l`, `R=k−l`. Write it as `A P+C R`; A and C are scalar
polynomials in `P²,R²,P·R` by contraction of isotropic tensors
(pairs of volume tensors reduce to deltas). Solenoidality gives
`P² A+(P·R)C=0`. The three invariants vary on an open set, and
`P²,P·R` are relatively prime as polynomial variables. Consequently
the symbol is proportional to

    [P² R−(P·R)P] F(P²,R²,P·R).

The bracket is odd under interchange. For identical inputs the
symmetrized F must also be odd, hence divisible by
`P·R=|k|²−|l|²`. The least total spatial derivative count is
**five**, attained by

    J₅ = curl(Da × DΔa).

Indeed the cross product of the gradients on the two modes gives
`(|l|²−|k|²) k×l` up to Fourier convention, and the outer curl
contributes `iP×`. It vanishes on collinear inputs or on one
wavenumber shell, even for oblique intersection. For example
`a=a₀+δ(cos x+cos 2y)` gives an inner z component
`−6δ² sin x sin 2y`, hence nonzero curl. Choose the background
strictly interior and δ small. This illustrates a symbol, not
a launch from rest.

With b independently available the exchange restriction disappears:
`J₃=curl(Da×Db)` attains **three spatial derivatives**. For
`b=dot a` the symmetrized cross term contains the difference of
signed proper frequencies. Even same-frequency real beams can
mix with the negative-frequency conjugate. For a common real
standing time factor, b is spatially proportional to a after
subtracting the constant background, and this term vanishes.
For `a=a₀+δ[cos(x−ωt)+cos(y−ωt)]`, the inner z component is
`−ωδ² sin(x−y)`, so the outer curl survives even on one shell.
Here t is rest time. For either escape the first induced curvature
is `ddot B=−curl J`, not `dot B=J`. The divergence constraint holds
identically. For compact data both sources integrate to zero.

### What this costs

The examples are unnormalized differential operators. In light
units their coefficients in `dot V` need length powers four and
three respectively when `b=dot a`. Neither coefficient, its sign,
nor the reciprocal work and torque follows from this calculation.
Treating the symbol as forcing in a light-speed wave equation does
not certify the coupled cone. For example a reciprocal off-diagonal
principal coupling of order higher than the diagonal spatial wave
operators can overwhelm their positive energy at high frequency.
No such term is admitted. If a itself starts at second order in
velocity amplitude with fixed smooth scales, these quadratic tests
start at fourth order, not second. The load split and existence
of a compatible evolving Clebsch lift still need verification.

The lower-cost alternative to investigate first is whether a
**moving metric frame already encoded by U** supplies a second
direction or derivative. That changes the fixed-u hypothesis and
requires differentiating the projectors as well as the fields.
It is not permission to identify slip with ordinary translation.
Analytic deduction after `07ae56e`.
