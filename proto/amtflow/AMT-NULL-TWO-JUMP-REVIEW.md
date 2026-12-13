# AT234 independent audit · conservative planar jumps

## Freeze

Test [AT234](AMT-NULL-TWO-JUMP.md) at fixed nonzero coupling and
fixed sufficiently small nonzero left parameter of [AT233](AMT-NULL-TWO-RESONANT.md).
Recover all constrained jump rows from [AT229](AMT-NULL-TWO-CONE.md).
Reject an assumed longitudinal right state, a missing nearby branch
at the selected speed, or an identification based only on coincidence
of rest speeds. Independently compute right-minus-left translation
residuals, including sign, leading coefficient, remainder scope and
boost behavior. Check expansion and zero-strength controls. Separate
family identification from selection of a post-break solution.
Analytic falsifier only under [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes locally

Reviewed `a106f97` (AT234 blob `6555f97`). The clock and gauge
Hugoniot branch exists. Its punctured neighborhood fails translation
conservation on **both** sides. The sign of energy loss refers to the
exterior apparatus. Here is a separate calculation using the action
rather than the entropy-pair expansion.

### Eliminate transverse jumps before solving the clock equations

Take normal `n` along x and `Δ=right−left`. Spatial closure fixes
both transverse clock gradients; the two divergences fix `b_x,D_x`.
All six entries are zero. With [lower-index conventions](AMT-NULL-PUMP.md)
the eight remaining conditions are

    Δa_i = −s Δg_i,                 Δ(j_i^x−s j_i⁰) = 0,
    s Δb_T = −n×ΔE,                 s ΔD_T = n×ΔH.

At rest the transverse linearization has `δE_T=δD_T, δH_T=δb_T`:
the wedge has no transverse perturbation here and N starts at
fourth order. The last four equations have determinant `(s²−1)²`
in the transverse unknowns. The [regular time inverse](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables)
also permits coordinates `(a,g,b_T,D_T)` (solve for E at fixed
rates). Thus near rest and `s=c=1/√3` the curl equations uniquely
determine the right transverse entries for each nearby pair of
clock states with axial left data. Zero solves them by rotation
symmetry. This rules out even a higher-order transverse departure.
The longitudinal electric entry can jump: `D_x=0` fixes it by
[stationarity](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics),
not continuity. This leaves the full clock currents of the reduced L.

### Identify and exhaust the differential branch

For left rates A and gradients G set `d=Δg` and define

    Φ_s(d) = L(A−s d,G+d),       K_s = Φ_s″(0).

The remaining equations are exactly `Φ_s′(d)=Φ_s′(0)`. At the
AT233 left state, `A_i=1−c G_i+O(w³)`, `G=w(−1,1)+O(w²)`.
In the [clock pencil](AMT-NULL-TWO-STEEP.md#2-follow-the-actual-characteristic)
each pure diagonal at c is therefore `O(w³)` by exceptional
cancellation. With `e=(−1,1)` and `J=2w+O(w²)`,

    K_(c+w²μ) / w² = 6c μ Id + 12 h⁴ e eᵀ + O(w).

The shifts are `0` and `−4h⁴/c=−12c h⁴` to leading order.
The latter simple root λ has kernel `u=e+O(w)`, `u₂=1`;
this picks the tangent of AT233, not the common mode.
Fix w and isolate λ in a closed speed interval excluding every
other root. For `d=z v, v₂=1`, divide the current difference by z
using the integral of `Φ_s″(t z v)v` over `0≤t≤1`. At zero the
two derivative columns are `K_λ(1,0)ᵀ` and `(∂s K_λ)u`.
The first spans the line perpendicular to u and the second has
contraction `B=uᵀ(∂s K_λ)u=12c+O(w)` with u. This gives one
analytic branch. Any shrinking nonzero sequence in this interval
has limiting unit directions in the kernel at λ by the same integral
with `d/|d|`; hence z cannot vanish and the chart exhausts it.

### Direct signed stress check

Write `T=Φ_λ‴(0)[u,u,u]`. The pure pressure term for each clock
is `−6m_i²(A_i λ+G_i) u_i³ B_i`, by differentiating the pure
pencil entry `B_i` along `δ(a_i,g_i)=(−λ,1)`. It is `O(w²)`.
J is affine along the jump line with derivative
`(−A₂−λG₂,A₁+λG₁)·u=2+O(w)`. Thus the interaction contributes
`V‴(J)(2+O(w))³`, giving `T=96 h⁴ w+O(w²)`. Projecting the
differentiated divided equations on u gives `s′(0)=−T/(2B)`.
Differentiating the kernel equation along the simple curve gives
`λ′=−T/B` since its state derivative is precisely `(−λu,u)`.
Hence the right characteristic speed is `λ+λ′z+O_w(z²)`;
the shock speed lies strictly between the two speeds for small
nonzero z, compressive exactly when `w z>0`.

With `k=Φ_s′(0)=Φ_s′(d)` the conserved moving clock flux,
the normal momentum density and stress are `−Σ j_i⁰ g_i`
and `L−Σ j_i^x g_i` (zero displacement). The energy density
and flux are `Σ j_i⁰ a_i−L` and `Σ j_i^x a_i`. Consequently

    D_P = Φ_s(d)−Φ_s(0)−k·d,       D_E = k·Δa+s ΔL = s D_P.

For `f(t)=Φ_s(td)` the endpoint slopes agree. Subtracting their
average from `∫₀¹ f′ dt` gives exactly `−∫₀¹ t(1−t) f‴(t) dt/2`.
This cancels the quadratic term without approximating the right
state by a simple wave:

    D_P = −T z³/12 + O_w(z⁴) = [−8 h⁴ w+O(w²)] z³ + O_w(z⁴),
    D_E = [−8 c h⁴ w+O(w²)] z³ + O_w(z⁴).

For momentum the fourth-order bound is `|z|⁴/12` times the local
supremum of the absolute z derivative of `Φ_s‴(t z v)[v,v,v]`
along the branch; include s inside that derivative for energy.
These bounds need not be uniform at the double root. Both defects
vanish at zero strength, are negative in compression and positive
in expansion for sufficiently small jumps at fixed w.

The normal contraction of the stress jump is `(s,1,0,0) D_P`,
spacelike when nonzero. A boost to the interface frame kills its
energy component but leaves a traction imbalance; no joint boost
restores conservation. The calculation identifies a family, not
the actual traces at breakdown. It neither selects a weak continuation
nor tests jumps spanning the degeneracy, other families, or extra
carriers of stress. No physical admission follows.
