# Can the rotating sheet close around a finite three-dimensional core?

## Freeze AT83

Generalize [AT82](AMT-ROTATION-SLAB.md) to smooth spatially
varying circular frames at a common frequency, stationary g,
transverse d and zero pointwise axis reaction. Allow zeros of
the amplitude and arbitrary topology of polarization planes.
Seek finite total energy and decay at infinity. Test integrability
of the spatial curl, regular level surfaces, and an explicit
escape condition. Do not infer a general breather exclusion.

## Result · bending the recoil-free circular family does not close it

There is no nonzero smooth finite-energy member of this family
on all three-space. Every regular positive amplitude level would
be both intrinsically flat and totally umbilic, hence planar.
The argument does not require the polarization axes to be
specified in advance, or a single frame through nodes.

### 1. Derive the spatial frame equations

In [AT65](AMT-ROTATION-RECOIL.md) take cold stationary mechanics,
the [AT82 radial law](AMT-ROTATION-SLAB.md), `a>0`, and
`r=A(x) cos ωt+B(x) sin ωt` with ω nonzero. Here A,B denote
ordinary spatial vectors with `|A|=|B|=R`, `A·B=0`, not
material metrics. Require positive time-independent g in the
convex domain, `p=div d=0` and zero field derivative with
respect to the material axis at every event. These are stronger
than just zero divergence of the total momentum.

On `R>0` define `s=r_t/ω`, `N=A×B/R²`. Then `d=ω s/g`
and `w=−g p=0` in AT65 notation. The axis derivative is
proportional to `(1/g−g) E×b` with `E=ωs`; g is strictly
below one on this open set. Thus `b=curl r` is parallel to s
for every phase. At phases zero and π/2 the two curls are
respectively multiples of B and −A, and at π/4 the multipliers
must agree. For some smooth real h there,

    curl A=h B,      curl B=−h A,      b=h s.

No division by h has been used. From `div d=0` and its rate
`div(g r)=0` one obtains `div(A/g)=div(g A)=0`, likewise
for B. Therefore both are divergence free and orthogonal to
`∇g`. Taking the divergence of their curl equations implies
`A·∇h=B·∇h=0` as well. The algebraic load relation reads

    1−g=a R²(1+ω²/g²+h²).

Hence A,B are tangent to every regular level of R in this
open set. Using R instead of g avoids assumptions about h or
the direction of the frame at zeros of rotation.

### 2. Two independent curvature conditions

Write α,β for the Euclidean one-forms dual to A,B here.
With the indicated orientation the curl equations give

    dα=h N♭∧α,       dβ=h N♭∧β.

On a regular positive level surface these forms restrict to
closed forms. Since R is constant on the surface, their
restrictions divided by R form a closed orthonormal coframe.
Locally both are coordinate differentials; the induced metric
is Euclidean in these coordinates. In particular its Gaussian
curvature vanishes. Flatness alone would not rule out a
cylindrical level.

For the second condition set `e₁=A/R`, `e₂=B/R`. The normal
N is defined throughout a neighbourhood of the surface.
Evaluating the exterior derivatives on `(N,e_j)` gives

    ⟨∇_N e_i,e_j⟩ + ⟨e_i,∇_{e_j}N⟩
        = (h−∂_N log R) δij,       i,j in {1,2}.

The first term is skew by orthonormality and the second
symmetric by surface integrability. The second fundamental
form is therefore scalar. The Euclidean Gauss equation now
gives `0=(h−∂_N log R)²`. Thus the normal is constant along
each connected component, and every such component lies in
an affine plane. This is consistent with both flanks of AT82,
where h equals the signed normal logarithmic derivative.

### 3. Global conclusion and escape conditions

With spatial decay at infinity any nonzero R has a regular
positive level between zero and a positive value by Sard's
theorem on `R>0`. Its level set is compact. A connected
component would be a nonempty compact surface without boundary
open in its containing plane by the inverse function theorem,
impossible.

Even the decay hypothesis can be dropped if total energy is
finite. For a regular positive value the level is closed in
three-space by continuity of R, and its connected components
are closed there. Each planar component is then both open and
closed in its plane and fills the plane. If R varies, choose
two distinct regular values within a positive interval of its
range. Their planes must be parallel since the levels are
disjoint. Every other regular positive level is parallel to
the same planes by disjointness. On a fixed normal line
through a point with R positive there is an open interval
with a positive lower bound. At each height in that interval
R is constant across the plane: otherwise a segment in the
plane would attain an intermediate globally regular positive
value by Sard, forcing that whole plane to have that value.
Hence an infinite slab has a positive lower bound, contradicting
finite energy since `H≥c R²` in the convex domain. A nonzero
constant R already has infinite energy. With R identically
zero the remaining fields vanish by the equations.

This result concerns exact spatially circular polarization with
a common clock, transverse d and zero pointwise axis reaction
in one inertial bath. A joint boost transports the complete
solution and the chosen slice. Elliptic or multi-frequency
motion, a longitudinal mode, local exchange with moving matter
or even a nonzero but divergence-free axis response is not
covered. The argument needs neither a potential chart nor
any topological premise about how a sheet should close.
Analytic deduction after `a72fdc1`.
