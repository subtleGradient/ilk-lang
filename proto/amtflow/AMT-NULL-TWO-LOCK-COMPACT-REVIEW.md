# Independent audit of AT254 · compact optical exit

## Freeze

Review [AT254](AMT-NULL-TWO-LOCK-COMPACT.md), working-tree Git blob
`6dc6a372e709013a98351833d66b816764275fd4`, conditional on the
[periodic exit](AMT-NULL-TWO-LOCK-EXIT-REVIEW.md). Analytic only;
no [physical admission](../../.tasks/task-shatter-relativity.md).

Reject the transfer if any of these checks fails:

1. Reconstruct the slow and fast recursions. Look for a growing edge
   mode, including zero amplitude, transverse and off-constraint modes,
   loss of harmonic support or an unpaid secular factor.
2. Close a local energy estimate with no volume or time dependence in
   its constants. Check derivative loss, exact continuation and the
   order of choosing the truncation, threshold and seed.
3. Check preparation in original variables, constraint propagation,
   global seed size and total work including interference.
4. Recover the integrated lower bound by causal comparison, checking
   the unseeded control, phase choice and what stays fixed as ε shrinks.

## Verdict · pass for fixed weak pump and fixed exponent

The frozen blob matches `64b9579`. For each fixed `0<α<2/3` the
construction works through the measurement on the entire slice.
Even the **increment in initial work** tends to zero, although both
preparations cost diverging total work. The response is a local
optical load in the [locked comparison](AMT-NULL-TWO-LOCK.md).
No fixed-work instability or persistence follows.

### 1. Two edges, two propagators

Write the G evolution as `U_t + Σ ∂i B_i(U) = S(U)`. With fast
coordinate y, the coefficient at `(p,q)` of positive total degree
has left side

    ∂t V + B₁′(U₀₀) ∂y V − S′(U₀₀)V,     V=U_pq.

The slow flux forcing is `−Σ ∂Xi [B_i]_(p,q−1)` (zero for q zero).
All remaining forcing comes from products of lower positive degrees.
Thus pure slow terms have no fast harmonics. For p positive every
forcing path contains a seed factor or its derivative. Neither
differentiation nor the pointwise-in-X solve enlarges its closed
support. There the orbit is independent of X, and the pure slow
corrections vanish. This argument would not justify using the plateau
exponent for a seed extending into the pump taper.

At zero fast frequency, let d be the mean momentum variation and
u,v the variations of j,z. With `c±=H″(1±j)` the temporal rows are

    d′=0,    u′=−3v/2,    v′=(c+ + c−)u + (c+ − c−)d.

The homogeneous pair has zero trace and a periodic tangent vector
for nonzero amplitude. At zero it rotates with frequency one over
the limiting `2π` period. Thus the three-row period map M satisfies
`(M−I)³=0` even there. Its powers cost at most quadratic growth,
uniformly by the [period bounds](AMT-NULL-TWO-SIDEBAND.md).
No division by orbit amplitude is needed. All spatial rows at this
frequency are constant. Differentiating the ODE in X puts lower
derivatives on the right with polynomial coefficients, so repeated
forced integration costs only finite powers of time.

At nonzero fast frequency ξ the defect
`iξ z−gχ₁+gφ₁` is constant, as are transverse clock gradients.
On the defect kernel the longitudinal rows reduce to the
[periodic pair](AMT-NULL-TWO-LOCK-EXIT.md#1-a-fastest-longitudinal-exponent-exists).
In the [G action](AMT-NULL-TWO-CONE.md), F vanishes along the orbit
and N has zero Hessian there. The remaining gauge block is free
Maxwell, including stationary longitudinal fluxes. Thus extra rows
add no multiplier outside the unit circle. Mixed slow derivatives
can force transverse waves; they are included in the slow flux above.

Harmonic addition bounds `|ξ|≤p|k|`. On this finite set a forcing
bounded by `poly(t) exp(pγt)` retains that form under convolution
with `poly(t−s) exp(γ(t−s))` for p positive. At q zero, p one is
the actual symmetrized mode, and for p at least two the kernel
polynomial is integrable against `exp(−(p−1)γ(t−s))`. Hence no
polynomial is needed at q zero. This does not assume a spectral
bound γ for arbitrary three-dimensional wave vectors.

### 2. Remainder and continuation

Put `λ=αγ/2`, `w=ε^(α/2) exp(λt)`. For q positive the ratio of a
weighted profile bound to `w^(p+q)` is at most a constant times

    (ε exp(γt))^[p(1−α/2)] ε^(αq/2) (1+t)^M exp(−qλt).

It is bounded through exit, also after fixed spatial derivatives.
Positive physical derivatives of the leading orbit carry at least
one δ. Taylor-expand the flux **before** taking its divergence:
the integral remainder differentiated through `s+1` retains at
least `J+1` small factors, since physical differentiation of each
positive-order factor preserves its bound. The extra slow divergence
on degree J costs δ, with any polynomial absorbed as above. The
source needs only s derivatives. This yields `C_J w^(J+1)` in
uniform local Hˢ without integrating over the growing support.

For error e use the exact-state principal matrices. The right side
besides residual is a source difference and matrix differences times
`∂i U_app`. On each doubled unit ball their Hˢ cost is at most
`C ‖e‖_Hˢ` there given a fixed comparison `W^(s+1,∞)` bound.
In the differentiated principal commutator each product contains
an error derivative and at most s derivatives on any one factor.
For `s≥5` all but one factor fit in local L∞ by embedding. The
exact symmetrizer has bounded first derivatives by the evolution
and the same bootstrap; its positivity in G variables also follows
by continuity from the decoupled positive Hessian at rest.

Let Y be the supremum of the square-root weighted energies in AT254
and L the supremum of unit-ball residual norms. Summing the squared
local product bounds with the exponential weights costs a uniform
constant. Integration by parts costs another such constant since
`|∇weight|≤weight`. Integrate at each center **before** taking the
supremum. Young's inequality and zero initial error give directly

    Y(t)² ≤ C ∫₀ᵗ (Y(r)² + L(r)²) dr,
    Y(t)² ≤ C C_J² w(t)^[2(J+1)] / (2(J+1)λ−C)

when the denominator is positive. This avoids differentiating a
supremum or assuming an L¹ forcing estimate from a squared one.
Fix the chart, bootstrap radius and comparison bound first, then
J, then η small enough for both comparison and error, finally ε.
Uniform first derivatives and chart margin propagate finite global
higher norms for each individual compact launch by the tame energy
estimate about rest. No uniform global bound is required. The same
proof with all seeded terms deleted covers the control.

### 3. Exact preparation and its price

At release the wedge vanishes, so `F=G=0`, D vanishes and the two
momentum charts agree. The exact rate is
`a(π)=√3 π/√(1+2π²)`. Spatial variation of a temporal rate violates
no initial gradient constraint. Curl evolution preserves both flux
divergences; the gradient rows preserve integrability and
`∇z−gχ+gφ=0`. Only the exact solution needs these identities.

On the seed support the base momenta are constant `P=(1+A,1−A)`.
Every fixed derivative of the rate difference is `O_l(ε)` by smooth
inversion and fixed k. Its Hˡ norm is `O_l(ε^(1−3α/2))`. The
[conserved relative work](AMT-NULL-TWO-LOCK-RELEASE-REVIEW.md)
at launch sums `H(π)−H(1)−(π−1)` over clocks. Strict convexity
and the seed-free shell `2<|X|<3` give a lower bound of order
`A²δ⁻³`; support and `ε≪A` give the matching upper bound.

More precisely, the linear term in the work difference integrates
to ε times a bounded coefficient times

    δ⁻³ ∫ f(X) cos(k X₁/δ + phase) d³X.

Integration by parts n times bounds this contribution by
`C_n ε δ^(n−3)` uniformly in phase. Choose `n>1/α`. The quadratic
remainder costs `O(ε²δ⁻³)`, so the total change vanishes. The
subtraction uses the conserved diagonal charge; the opposite lock
sources exchange work with the z potential. There is no later input.

### 4. Detector and control

For fixed weak A, admissible nonzero h, mass and α, take η also
within the periodic proof's margin. With `ρ=exp(γP_period)` the
last allowed strobe gives `η/ρ < ε exp(γT) ≤ η`. The real seed
pair may depend on that strobe to align a complex multiplier.
The periodic lower bound therefore uses the **reduced** threshold
`e_* = η b_vis exp(−γt₀)/(4ρ)` with `b_vis` the nonzero variation
magnitude before symmetrization. No single phase for all ε is needed.

Since `δ(T+1)→0`, the backward unit cones of the entire unit ball
fit inside the flat plateaus. [Causal uniqueness](AMT-NULL-TWO-LOCK-REVIEW.md#2-local-reduction-and-launch)
gives the exact plane field there and the homogeneous zero field
for the unseeded preparation. A uniform gradient bound M allows
fixed `0<r₀≤1` with `M r₀≤e_*/2`. On that ball the longitudinal
electric field is at least `e_*/2`, magnetic field zero. Thus
`R=E_F⁴/4` integrates to at least `π r₀³ e_*⁴/48` in mass units.
This is a bath-slice integral of optical response, not an energy
conversion fraction or an observer-independent spatial volume.
