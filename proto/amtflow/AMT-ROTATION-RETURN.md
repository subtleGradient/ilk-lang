# Can moving material or a moving center carry the periodic rotation?

## Freeze AT88

For [AT65](AMT-ROTATION-RECOIL.md) drop imposed material rest.
Test a whole-state return up to a fixed sublight translation
using relative energy, entropy, the shear identity and actual
axis reaction. Require finite squared deviations but no L¹
entropy hypothesis. Treat stationary and translating patterns
separately and locate exactly where the longitudinal mode and
the [AT87](AMT-ROTATION-SPECTRUM.md) spectral inputs matter.
Analytic only.

## Result · translation fails even with longitudinal excitation

For a smooth localized return of the whole coupled comparison,
the material equations enforce cold rest. A pattern translating
by any nonzero displacement per cycle then has zero field, even
including longitudinal modes. At zero displacement the energy
density is stationary for either polarization class; the transverse
case is excluded with [AT87's derivative hypothesis](AMT-ROTATION-SPECTRUM.md).
The longitudinal stationary-spectrum case requires more work.

### 1. Hypotheses and production

Use the unforced [AT65 action and proper rates](AMT-ROTATION-RECOIL.md)
on a smooth regular range with bounded rapidity, n and the
eigenvalues of B bounded above and away from zero, `2/3<g≤1`.
Use `U=(1,0,0,0)` in the inertial far bath. Assume uniformly
bounded spatial first derivatives of u and uniformly finite
spatial L² norms of `u−U,n−1,log B,r,d,b,p`, the latter
entries in rotation-free rest frames. Require these physical
entries to repeat under `(t,x)↦(t+T,x+L)` with `T>0` and
`|L|<T`. No return of the material coordinates themselves is
required. A future return can be extended to all times for
the reduced physical equations by this symmetry.

Subtract the far current and `(m+1)` times the excess entropy
current from the time column of total stress-energy, as in
[AT40](AMT-ENTROPY-DECAY.md#1-the-decreasing-quantity-is-not-total-energy).
The resulting spacetime current is uniformly spatial L¹:
the mechanical linear terms cancel and the field action and
metric variation start at second order in field entries.
Its divergence is `−(m+1)Q/Θ`. There is no assumption on
the sign of that current or integrability of the separate
entropy excess. The actual field action depends on labels
only through u, not the natural metric or entropy, so the
production and temperature are precisely those of AT36.

Integrate over one period against an expanding family of
spatial cutoffs centered at `t L/T`, with derivatives bounded
by a constant times inverse radius. The time ends cancel by
the return; the remaining derivative error tends to zero by
the L¹ bound. Nonnegative production gives `Q=0` everywhere,
hence `B=I`. The maintained shape equation forces vanishing
projected trace-free symmetric velocity gradient.

### 2. Material and axis response

Apply the [AT40 kinematic identity](AMT-ENTROPY-DECAY.md#3-eliminate-rotation-and-expansion-without-a-period)
on all spacetime to `z=u−U`. With shear zero it bounds the
integral of squared expansion and projected rotation inside
a spacetime box of size R by
`c R⁻² ∫_{double box}|z|²=O(1/R)`. Therefore
`∂νu^μ=−(D u^μ)u_ν`. At any event take a spatial direction
perpendicular to the spatial velocity. Along that whole line
the velocity remains constant by uniqueness of the resulting
linear equation for its component along the line. Smoothness
gives the local coefficients on each finite segment. A nonzero
constant deviation contradicts spatial L² and the uniform
spatial derivative bound by disjoint balls. Thus `u=U`.

Entropy balance now gives `n_t=0`. In this tetrad put w for
the **temporal one-form component**, not fluid velocity, and
write

    E=g d,      w=−g p,      P=(1/g−g)(E×b+w r).

By [the full axis variation](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables)
the material momentum equation becomes

    grad(n²/2) + N ∂t P=0.

Indeed a variation of the time label gradient induces minus
its contraction with the inverse spatial label matrix as
axis velocity; that matrix is time independent at rest.
Only this temporal derivative of the field label momentum
enters the spatial row. The remaining isotropic mechanical
pressure is `n²/2`. Since P is bounded for all time, its
time derivative cannot be a nonzero time-independent vector
at any point. Therefore `n=1` by the far L² bound and
`∂t P=0` everywhere. This argument does not average a moving
pattern as if it were periodic at a fixed detector.

### 3. Nonzero translation and the remaining stationary case

In the now constant bath the exact field work flux, including
the scalar rate, is

    F=−g² d×b+g² p r=−g(E×b+w r).

Where g is below one it is `−g² P/(1−g²)`, and at g one
all field entries vanish. In particular P zero implies F
zero, not merely zero transverse Poynting flux. The normalized
energy H satisfies `H_t+div F=0`.

For `L≠0`, stationary P is spatially L¹ and invariant under
translation by L, so zero by summing over disjoint translated
fundamental strips. Then F is identically zero, H is stationary
and the same translation argument gives H zero. Positivity
forces the entire field to vanish. This step uses neither a
frequency expansion nor a spectral theorem.

For `L=0`, [AT86](AMT-ROTATION-CLOCK.md) works unchanged
with the displayed P and F: the scalar flux ratio is identical,
`|F|≤cH`, and all periodicity and integrability hypotheses
hold. Hence H and g are stationary. If p vanishes and the
second spatial derivatives of r,d,b are bounded on one slice,
[AT87](AMT-ROTATION-SPECTRUM.md) completes the exclusion. If
p is allowed to vary, the transverse divergence and level
geometry used there no longer follow. This is a genuine
remaining polarization test, not evidence of a bound state.

The bath and displacement four-vector transform together.
The split between stationary and translating is relative
to U. The result does not exclude a nonrepeating core with
escaping radiation or continuation through a singularity.
Analytic deduction after `66bfd26`.
