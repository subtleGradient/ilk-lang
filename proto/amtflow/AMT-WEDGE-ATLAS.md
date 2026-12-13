# Can a regular atlas evade the pair birth test?

## Freeze AT115

Drop the global map from [AT112](AMT-WEDGE-BIRTH.md) and
[AT114](AMT-WEDGE-FAST.md). At a first onset test a single
regular local spacetime chart extending across the cold
boundary, using curved test caps inside the chart. Account
for changed time normals, compatibility of the temporal
Hessian and the distinction between a lab-time test and
relativistic admission. Identify the singular escape. No run.

## Result · a single chart through one first-onset point suffices

A regular atlas does not remove either the electric-sector
test or the direct scalar propagation failure. The potentials
need not be global, and transition functions away from the
onset patch play no role. In the massive comparison the
affected time normals can be taken arbitrarily close to the
launch normal. This is a relativistic obstruction, not a
claim about the exact lab frequency polynomial at every point.

### 1. Localize the first appearance

Consider a smooth field zero initially, nonzero later, with
bounded spatial support through the finite time interval.
For the area-only test use F; for the massive test use R.
Let t₀ be the infimum of nonzero times. By continuity the
field vanishes throughout the slice t₀. Compactness supplies
a point x₀ approached by nonzero events from immediately
later times. Only this local first-onset property is needed
below. Assume a smooth potential chart in a neighbourhood
of `(t₀,x₀)` including its bottom slice, one-sided at an
initial boundary. Pick a spatial radius r fixed inside this
chart. With small δ positive take the cap

    t≥t₀,       τ=t−t₀+δ |x−x₀|²/r² ≤ δ.

It contains interior nonzero events for every small δ.
On the cap `|∇ₓ τ|≤2δ/r`, so dτ is timelike and its
normalized covector tends uniformly to dt. Here τ labels
test surfaces; it is not the material relaxation time.

### 2. Area only

For `F=dλ∧dβ` choose a regular pair value attained at an
interior nonzero event, avoiding the image of the bottom
slice as in [AT112](AMT-WEDGE-BIRTH.md). Minimize τ on
its preimage in the closed cap. The minimum is interior,
since the value occurs below δ and cannot occur on the
bottom. At that minimum dτ is in the span of the two
independent differentials. Consequently F is a nonzero
wedge of dτ with another covector. In an orthonormal frame
with time covector proportional to dτ it is purely electric.
The negative invariant is observer independent. Unlike the
global argument, the magnetic field in the original lab
need not vanish exactly. No positive field amplitude or
chart radius uniform across different histories was assumed.

### 3. Massive direct pair

Suppose `R=λ dβ` in the chart. Choose a regular β value
attained where R is nonzero inside the cap, also regular
on the bottom slice. The latter implies λ zero there on
this level. Maximize `(δ−τ)|λ|` on the level within the
closed cap. Its positive maximum is interior. Thus

    dλ=λ dτ/(δ−τ)+c dβ.

Use a **fixed inertial tetrad at this event** with time
covector `dt′=dτ/√(1−|∇ₓτ|²)`. Then AT113's jet identity
holds with

    L=√(1−|∇ₓτ|²)/(δ−τ) ≥ √(1−4δ²/r²)/δ.

This diverges along shrinking caps. Differentiating the
test foliation is not part of the frozen principal calculation.
Nor can one discard the small tilt while retaining the large
L: the product of the two need not tend to zero.

For [AT114](AMT-WEDGE-FAST.md), the change of tetrad tends
to the identity. Boundedness of the full Hessian and uniform
positive definiteness of its independent temporal restriction
therefore persist, with a possibly smaller positive constant.
Indeed each column of the new temporal inclusion differs by
`O(δ/r)` in the old component space, and the full Hessian
bound controls the change of the restricted form. Transform
all material arguments and supplied axes with the tetrad.
The scaled Gram proof applies to this sequence of events
and frames unchanged. Either the scalar kinetic matrix is
singular for such a timelike covector or nonreal frequencies
occur for such time normals.

For a regular real hyperbolic principal determinant whose
signals stay inside the baseline light cone, all future
timelike conormals must be admissible. Equivalently if
hyperbolic at dt with no timelike characteristics, every
such conormal is in the same hyperbolicity cone (the
connected component of the nonzero determinant containing
dt). Hence a nonreal root in the tilted frame cannot be
dismissed as a coordinate choice in a causal system. This
argument concerns the compatible principal rows, not a
gauge-fixed determinant enlarged by arbitrary constraint
speeds. A rank failure of the chosen time formulation is
reported as such, not automatically as imaginary roots.

### 4. What remains possible

A representation existing only on the nonzero set with
no smooth chart through first onset is outside this proof.
The [angular control](AMT-ORTHOGONAL-RADIATION.md#1-a-wave-with-no-imposed-rotational-velocity-at-release)
illustrates why a singular scalar chart need not mean singular
physical fields. But evolving the scalars through that loss
of chart requires an actual continuation law. A purely
spatial pair, multiple independent areas, a separate temporal
slot or a system in the physical fields rather than direct
variation of the potentials changes the hypotheses. No
field is initialized by the cap construction; it tests
regularity of any proposed birth. Analytic deduction after
`3d94d45`.
