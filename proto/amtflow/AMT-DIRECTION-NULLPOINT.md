# Can a mechanical launch create a regular zero with no smooth Clebsch chart?

## Freeze AT77

Use disjoint compact gradient forces in the [AT76](AMT-DIRECTION-EXTERIOR.md)
comparison. Seek a stable isolated magnetic zero of invertible
spatial derivative in a cold exterior, with no slip or wedge
initialized. Test whether it obstructs a local smooth pair,
the physical velocity itself or neither. Include a singular-chart
control, relative perturbations, and precise source scope.

## Result · four copies give a stable chart obstruction

An isolated magnetic zero with nonsingular spatial derivative is
accessible from cold rest in the directional comparison. It rules
out even a **local** regular Clebsch pair covering that point.
Unlike the [helicity test](AMT-DIRECTION-EXTERIOR.md), this test
alone does not rule out a smooth physical velocity represented
using a singular angular chart.

### 1. Pick an event and orient the sources

Use one [AT57](AMT-DIRECTION-EMISSION.md) compact force, radius R,
duration T, and the emitted fourth-order magnetic field b.
There are arbitrarily late times at which b is not identically
zero, since vanishing throughout a late interval would force
the compact free electric field to have zero curl and divergence,
contradicting positive energy. At each such time there is a
point p with `S=sym ∇b(p)≠0`: otherwise the Euclidean Killing
equation gives zero second derivatives and compactness forces
b zero. The trace of S is zero by Gauss. Its support lies in
the late shell `t−T−R≤|p|≤t+R`.

Choose an oriented orthonormal basis with all three `S_ii≠0`
and `|p_i|>|p|/3`. The second condition holds on a nonempty
open set of rotations. For each i the first excludes the zero
set of a nontrivial real analytic function of the basis, since
a nonzero symmetric form cannot vanish on the whole sphere.
Thus a common choice exists. Fix `c_L<V<1` and t large enough
that `|p|>R+Vt` and `2|p|/3>2(R+T)`.

Translate the copy to put p at the origin and apply each of
the four proper diagonal sign matrices Q with determinant one
in that basis, identity included. The force potentials are
`P(time,Qᵀx+p)` with the original time profile. The centers
`−Qp` are mutually separated by more than `2(R+T)` and equally
far from the origin. The summed spatial force is a gradient
with zero integrated force and torque. Power follows the actual
velocity. At the chosen observation time a ball about zero is
exactly cold in its material entries by [AT76 §1](AMT-DIRECTION-EXTERIOR.md#1-an-exact-slower-domain-for-material-variables).

### 2. A magnetic zero in the actual solution

The disjoint first-order histories give fourth-order magnetic
coefficient `Σ Q b(t,Qᵀx+p)`. At zero its value is zero since
`Σ Q=0`; its Jacobian is

    Σ Q (∇b)(p) Qᵀ = 4 diag(S₁₁,S₂₂,S₃₃).

This is invertible by construction. The full force is invariant
under the four rotations about zero. Uniqueness of the smooth
coupled solution implies that the actual magnetic field vanishes
exactly at zero as well. Its spatial derivative is ε⁴ times the
displayed matrix plus `O(|ε|⁵)` by the fixed-time expansion with
one extra spatial derivative. Thus the zero is simple for all
sufficiently small nonzero ε. Each such zero persists, possibly
shifted, under small C¹ perturbations of the field relative to
that amplitude scale, by the implicit function theorem. The
same conclusion holds for nearby smooth drive profiles within
the original launch cylinders by continuous dependence of the
coefficient and the controlled remainder. Exact symmetry is
needed to pin the location, not to keep a zero. All statements
use the specified simultaneous rest slice, also under joint boosts.

### 3. Failure of a chart is not failure of a velocity

For smooth λ,β, `b=grad λ×grad β` vanishing at a point requires
the two gradients there to be collinear. If both vanish the
Jacobian is zero. Otherwise every column of the derivative of
their cross product is perpendicular to their common nonzero
direction. Its rank is at most two. A nonzero constant conversion
of b does not alter this contradiction. There is no need to
assume gradient orthogonality or a particular rotational cost.
This uses the ordinary spatial wedge because the material frame
is exactly stationary in a neighbourhood.

But consider the regular local velocity

    r=(zy,−zx,0),     curl r=(x,y,−2z),     r·curl r=0.

Off the axis it equals `−z(x²+y²) grad θ` with θ the azimuth.
The gradients of the two potentials are even orthogonal there.
The physical r and curl extend smoothly across the axis, with
an invertible curl Jacobian at zero, although no smooth pair
covers the origin. This is the kind of distinction needed at
[angular charts](AMT-TOPOLOGY.md#L139). A simple zero neither
certifies a material defect nor forces q to vanish. The test
does not determine whether such a singular representation
exists for the particular collision; a circulation or integrated
helicity test is needed to obstruct the physical velocity itself.
Analytic deduction after `6f928a4`.
