# How many Clebsch pairs give a regular cold response?

## Freeze AT71

Challenge [AT70](AMT-WEDGE-ERROR.md) by allowing a sum of pairs
for a single rotational one-form. Require smooth dependence at
one common cold chart, both free transverse polarizations in all
directions without derivative loss, and no prescribed physical
axes. Test two pairs including cancellations of nonzero background
gradients, exact gradient freedoms, a sufficient construction and
the stronger per-pair gradient orthogonality. Distinguish a chart
from independent physical loads and rates. Analytic only.

## Result · three suffice as coordinates, two lose a polarization

If only the total rotational velocity is physical, three pairs
are sufficient and necessary for the regular response specified
below. They need not introduce any new stored fields. This is
a change to the [single-pair source representation](AMT-CHANNELS.md#L79),
not a derivation of it. Requiring the orthogonal-gradient radius
conversion separately on each coordinate pair changes the answer.

### 1. What regularity is being counted

Use a fixed inertial material rest slice and the proposed chart

    r=Σ λ_i dβ_i,       Ω=dr=Σ dλ_i∧dβ_i.

Here d is spatial. The same chart is to respond differentiably
at cold `r=0` to different small disturbances. To test a spatial
wedge at short wavelengths require a bounded first-order right
inverse: a unit wedge oscillation at frequency k should cost
`O(1/|k|)` in the potential variations. Equivalently at principal
symbol level the first-order map to closed wedges must be onto
with that scaling, in all directions. This is the order expected
of inversion of one curl, not an assumption that the inverse is
a local causal evolution. A time evolution claiming arbitrary
free transverse wave packets in this class needs at least this
spatial test. For a physical rest frame transformed by a joint
boost all spatial covectors and tests are transported with it.

### 2. Cancellations do not increase the cold rank

At a point put `a_i=dλ_i`, `b_i=dβ_i` for the background.
The span S of these covectors has dimension at most the number
m of pairs. Indeed the differential of the map to `(λ,β)`
has image in a `2m` dimensional symplectic space on which
`Σ dλ_i∧dβ_i` pulls back to zero. Its image is isotropic,
hence contained in its symplectic orthogonal of complementary
dimension. The rank of that differential is exactly `dim S`.
Only zero total wedge was used, not zero individual summands.

For scalar variations u_i,v_i,

    δr=Σ(u_i b_i−v_i a_i)+dΣ λ_i v_i,
    δΩ=dΣ(u_i b_i−v_i a_i).

Thus at nonzero frequency k the wedge symbol has image `k∧S`.
The required plane `k∧ℝ³` has dimension two. For `dim S≤2`
choose k in S when S is nonzero; at most one polarization is
then accessible. For S zero neither is. An independent exact
gradient in the velocity makes no difference to this argument.

This is also a localized norm obstruction. In a small ball about
the point use a smooth cutoff χ and test a missing unit transverse
dual direction e times `χ exp(iK k·x)`, with k unit. Exact
solenoidal targets are curls of `i(k×e)χ exp(iK k·x)/K`,
whose leading term is that test. Pair with the conjugate test
and integrate by parts. The target pairing tends to `‖χ‖₂²`.
The term with differentiated phase in the adjoint has magnitude
at most `C K ω(ball) ‖χ‖₂` times the L² norm of the variations,
where ω bounds the changes of all background gradients from
their central values. The remaining term costs a fixed cutoff
constant times the same norm. A uniform `C′‖χ‖₂/K` bound
would contradict the pairing by shrinking the ball first and
then taking K large. Real and imaginary parts are ordinary real
probes. This does not forbid a singular chart, retuning the
background for each ray, or a representation losing derivatives.

### 3. Three-pair construction and its costs

In Cartesian coordinates take `β_i=x_i`, `λ_i=r_i`, i from
one to three. This is an exact representation for any smooth
velocity, including compact velocities with nonzero helicity.
For a transverse Fourier wedge dual B the choice
`r̂=i k×B/|k|²` has the required order. A longitudinal part
and any harmonic data are additional velocity information if
physically charged. No division at k zero is implied. For
the full velocity itself the chart is the identity on its
components. No new physical direction is selected: rotate the
coordinate coframe and transform the coefficients contragrediently.
The chart is reconstructed, not an extra set of six histories.

This conclusion requires charging `|Σ λ_i dβ_i|²`, not a
sum of independent squared velocities. For example the pair
of contributions `(a,0)` can be repartitioned as `(a/2,a/2)`
for the same simple form a, changing the latter cost by half.
Even in a basis chart a nonorthogonal basis change preserves the
total but not that sum of norms. A law selecting physical
subchannels owes a basis and work rule. Merely reexpressing r
does not determine it from b or fix [AT62's long-wave cost](AMT-DIRECTION-LONG.md).

### 4. The orthogonal-gradient qualification

If each pair separately obeys `dλ_i·dβ_i=0`, its linearized
symbol imposes

    (k·b_i)u_i+(k·a_i)v_i=0.

In a chart with all λ identically zero at rest this forces
`u_i=0` for generic k whenever b_i is nonzero. The other
summands give no response. This rules out **any finite number**
of such zero-coefficient charts with that extra condition.
For the Cartesian example it says `∂i r_i=0` separately,
not just zero divergence. For compact r it would force every
component to vanish.

Do not extend this last failure to arbitrary canceling charts.
Here is a principal-symbol control. Choose five orthogonal
unit pairs a,b such that `a⊗b+b⊗a` span the symmetric trace-free
matrices: three coordinate off-diagonals and two pairs
`(e_i+e_j)/√2,(e_i−e_j)/√2` for ij=12,23. For each use
`λ=a·x,β=b·x` and a second pair with λ negated. All ten
individual dot products and the total velocity vanish. Vary
only the first member of each duplicate by
`(u,v)=s_i(k·a,−k·b)`. This respects the linearized orthogonality
symbol and gives the velocity modulo gradients `S k` for an
arbitrary symmetric trace-free S. For unit k and transverse
target h use `S=h⊗k+k⊗h`. This passes the wedge symbol test
uniformly, but uses canceling background forms and need not
control the exact gradient contribution to velocity. It is
neither a nonlinear lift theorem nor an admissible cold state
if individual channels carry positive energy.

The extra per-pair rule is not established for a sum of pairs
by [the source conversion](AMT-ORTHOGONAL-SOURCE.md). The
minimal three-pair result concerns the velocity ledger alone.
It retains the full set of possible curls by dropping a physical
restriction, not by explaining its preservation. Analytic
deduction after `ab582ab`.
