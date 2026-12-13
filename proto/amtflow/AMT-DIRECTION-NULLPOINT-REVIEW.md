# Independent review of the directional magnetic null (AT77)

## Analytic freeze

Review [AT77](AMT-DIRECTION-NULLPOINT.md) against [AT57](AMT-DIRECTION-EMISSION.md)
and [AT76](AMT-DIRECTION-EXTERIOR.md). Require one finite observation
event satisfying both separation and cold-domain bounds, a proper
rotation argument for the nonlinear field distinct from superposition
of coefficients, and a nonsingular zero stable on an explicit relative
scale. Try to defeat the chart obstruction with dependent gradients;
check the angular control including its axis and the scope of the
velocity inference. Reject any step needing a uniform late-time
expansion or an unproved extension through a chart singularity.
Analytic only; no campaign.

## Verdict · pass for a regular chart, with a signed angular control

Reviewed AT77 blob `cb74fc1` after freeze `f068d05`. The null excludes
a smooth pair on any neighbourhood. It does impose a condition on a
smooth orthogonal velocity: **both its value and first spatial derivative
must vanish there**. That condition is attainable.

### One event and four launches

For the nonzero coupling and profiles of AT57, the nonzero transverse
Fourier moment gives strictly positive free coefficient energy. If
the magnetic coefficient vanished for an entire late interval, its
time derivative would give curl-free electric data, already solenoidal
and compact, hence zero. Choose a finite magnetic nonzero slice with

    t−T−R > max(R+Vt, 3(R+T)),     c_L < V < 1.

On that slice `div(sym Db)=Δb/2` by Gauss, so identically zero
symmetric derivative would again imply a compact harmonic field.
Pick p where it is nonzero. AT57's retarded **source** shell gives
`|p|≥t−T−R`; the weaker Cauchy shell of AT76 would also work by
increasing the time threshold. In a basis with equal positive
components of p the component inequalities are strict. Perturb inside
this open set: each diagonal quadratic form is analytic on connected
SO(3) and somewhere nonzero, so all three can be made nonzero together.

Distinct sign rotations differ in two signs, giving center distance
at least `2√2 min_i |p_i| > 2(R+T)`. Every material ball misses
the open ball of radius `|p|−R−Vt` at the origin by AT76. Rotate
the entire AT57 force, including its differential operator on P.
Disjoint linear histories make the local quartic source additive;
the subsequent coefficient propagation is linear. In contrast, for
the exact equations each group element permutes the drives and
preserves the rest data (rotate material axes along with space).
Proper rotations act on axial b as on a vector. Uniqueness puts
the origin value in the common fixed space, which is zero. The
derivative commutes with every sign rotation, hence is diagonal.
At fourth order conjugation sums each diagonal entry four times
and cancels every off-diagonal entry. The resulting matrix M is
invertible and traceless; opposite signs are required, not a zero
eigenvalue.

### Relative stability

Let F be the summed magnetic coefficient, `σ=1/‖M⁻¹‖`. Fix a closed
ball of radius a strictly inside the cold ball with `‖DF−M‖∞≤σ/4`.
For a candidate actual field H let `G=H/ε⁴`. Sufficient conditions are

    ‖DG−DF‖∞ ≤ σ/4,     |G(0)| ≤ aσ/4.

Then `x ↦ x−M⁻¹G(x)` is a contraction with constant at most 1/2
mapping the ball strictly inside itself. Its unique fixed point
lies within `2|G(0)|/σ` of zero and the least singular value of
DH there is at least `|ε|⁴σ/2`. AT57's fixed-time residual estimate
in spatial H³ or higher embeds into C¹, yielding normalized error
`O(|ε|)` with smooth data. First fix t and the geometry, then shrink
ε. Nearby normalized profiles in the same cylinders retain the
strict margins by continuity of the coefficient and uniform bounds
on sufficiently many smooth drive derivatives for the residual.
This is neither amplitude-independent absolute tolerance nor
stability for all future times.

### What must vanish

At a null of `∇λ×∇β`, an invertible linear recombination of the
pair can set one gradient to zero. Differentiation now gives a
cross product with the other fixed gradient, of rank at most two.
This rules out even C² pairs for any nonzero constant conversion
on the stationary slice.

Independently put `B=curl r` equal to that converted field and
`N=DB` at its simple zero. If `r·B=0` nearby, use `y=B(x)` as
coordinates. The constant term of r must vanish by testing every
direction of y; the linear term is skew by the quadratic identity,
so `r=c×B+O(|B|²)` for constant c. Taking curl at the null gives
`0=c div B−Nc=−Nc`, hence c vanishes. This proves the first-jet
condition without assuming smooth potentials.

AT77's polynomial r meets it: in cylindrical coordinates it is
`−zρ e_θ`, with circulation `−2πzρ²` on a horizontal circle,
equal to the disk flux of `curl r=(x,y,−2z)`. No line curl survives
on the axis. Off it `dθ` is single-valued even though real angle
branches are local, and `d(−zρ²)` has no azimuthal component.
The multiplier changes sign across the equator. This is **not**
one smooth [complex polar lift](AMT-TOPOLOGY.md#L141):
indeed for any smooth `ψ=u+iv`, the curl of `½ Im(ψ̄ dψ)` is
`∇u×∇v`, already excluded. The example establishes kinematic
compatibility with a smooth velocity only. Existence of such a
velocity for the four launches remains open; AT76's integrated
test concerns a different drive. No physical admission follows
for the [directional comparison](AMT-DIRECTION-LOCAL.md).
