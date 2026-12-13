# Can a new orthogonal pair on each slice preserve the printed radius?

## Freeze AT118

Use only the Euclidean spatial wedge of [PP 103–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103).
Allow unrestricted temporal reassignment, offsets and rotations.
Test a local geometric obstruction independent of all choices
of initial pair. Require a regular nonzero magnetic control,
exact induction, solenoidal slip and slip perpendicular to
vorticity throughout if possible. Distinguish forced history
from a free Maxwell wave. No campaign.

## Result · a free wave can erase every local orthogonal chart

There is a smooth exact solution of the **linear** free curl
pair whose electric and magnetic vectors stay perpendicular
throughout a detector, and whose magnetic component never
vanishes there. Before a pulse arrives an orthogonal spatial
pair exists. Inside the pulse there are events where no such
pair exists on any spatial neighbourhood, even with arbitrary
temporal reassignment. An ordinary nonorthogonal pair still
exists explicitly. This distinguishes loss of the radius
formula from loss of a spatial wedge.

### 1. A spatial test independent of the velocity primitive

On one flat rest slice let `B=∇a×∇b` be smooth and nonzero
on a flow box. Both a,b are constant along B. Any competing
pair with the same wedge is locally `λ(a,b),β(a,b)` with
Jacobian one: both components must also be constant along
the same lines. On a single magnetic line measure the
two-by-two Gram matrix

    G_ij=∇y_i·∇y_j,       (y₁,y₂)=(a,b).

Orthogonality would require `vᵀ G w=0` all along the line,
with the **same** independent two-vectors `v=∂y λ`,
`w=∂y β`. Thus G must lie in a plane in the three-dimensional
space of symmetric matrices, orthogonal to the nonzero
`sym(v⊗w)`. In particular independence of G and its first
two derivatives along the line at one point is fatal. A
reparametrization of the line changes the three rows by
an invertible triangular operation; a change of initial
pair acts by a fixed congruence along the line. This is
the spatial analogue of [AT105](AMT-WEDGE-LOAD.md#3-independent-geometry-check),
with no requirement on the spacetime kernel of any extension.

### 2. Exact free pulse

In [bath units](AMT-CHANNELS.md#c1--first-order-orientation)
write `X=(x,y)ᵀ`, `s=t−z` and `J(v₁,v₂)=(−v₂,v₁)`.
Let S(s) be any smooth symmetric trace-free two-by-two
matrix with compact support in s. Use

    E=(J S X,0),         B=(S X,1).

These are local fields; a common nonzero small factor may
multiply both. Direct differentiation gives

    div E=div B=0,       E·B=0,
    ∂t B=curl E,         ∂t E=−curl B.

Indeed `tr S=tr(JS)=0`, the axial curl entries vanish by
symmetry of S and JS, and the transverse curls are `S′X`
and `−JS′X`. This is the matrix sign convention; reversing
the paired signs only requires negating E. This tests the
free leading equations, not a finite-amplitude loaded cone
or the full asymmetric current. The unit speed is the
baseline light speed, with the bath and wave transformed
together under a joint boost.

Solve `M′=M S`, taking M identity before the pulse.
Its determinant stays one. Set `(a,b)ᵀ=M(s) X`. Then

    da∧db=dx∧dy+ds∧[(J S X)·dX]

using spacetime differentials. In particular on each spatial
slice its dual is B. This is an exact simple closed extension;
the obstruction below does **not** require that competing
potentials reproduce its temporal part. The displayed pair
is orthogonal before the pulse. The magnetic field on the
axis is always the unit axial vector, so the axis is a
regular magnetic line even as the gradients evolve.

### 3. A point where no orthogonal replacement works

Along the axis `X=0`, the spatial z derivatives of a,b
vanish. At fixed t the coordinate s parametrizes the line
with the reversed orientation. There

    G=M Mᵀ,     G′=2 M S Mᵀ,    G″=2 M(S′+2S²)Mᵀ.

Choose S equal to

    [ 1   s ]
    [ s  −1 ]

near s zero and smoothly cut off outside a finite interval.
At zero, `S²=I`, while S and S′ span the two independent
traceless symmetric directions. Thus the three matrices
are independent by invertibility of M. The test in §1
excludes every regular orthogonal pair near that event.
The same holds in an open spatial neighbourhood by continuity
of the directional determinant. The strength can be reduced
without changing the rank conclusion: for a common positive
field factor scale a,b by its square root. Even S itself
may be multiplied by any nonzero constant.

### 4. What is localized

The analytic expression grows in transverse distance and
has a constant background. It is not a finite-energy global
packet as written. On any finite detector time interval
one can reproduce it there with compact smooth free data:
take an earlier slice and a ball containing all backward
light sections of the detector. For each divergence-free
field on a larger ball take a smooth local vector potential
by the Poincaré lemma, cut off the potential outside the
required ball and take its curl. The resulting compact
data satisfy both divergences and agree on the ball.
Each component obeys the unit-speed wave equation, so
the detector solution is unchanged. No global orthogonality
or wedge condition in the cutoff region is inferred.

This is a receiver test, not spontaneous cold creation or
an initial-value counterexample with an everywhere orthogonal
incoming chart. The [printed speed](AMT-CHANNELS.md#L83)
`|λ Dβ|²` is still definable from a chosen ordinary pair.
Substituting the orthogonal radius expression where no
such gradients exist would impose a different load. Analytic
deduction after `4c5d4c8`.
