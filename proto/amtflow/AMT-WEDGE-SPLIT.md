# Can one total load determine both longitudinal and rotational speeds?

## Freeze AT107

Keep [AT106](AMT-WEDGE-ORTHOGONAL.md) with unknown `L=D h`
and known background. Compare the sum-of-squares budget alone
against pairwise perpendicular velocities, retaining the
orthogonal Clebsch gradients in both. Test actual integrability
of h, slip selection, sign freedom and the effect of a turning
axis. Seek controls identical in all measured tensor components
and a positive recovery class. No campaign.

## Result · magnetic-axis slip can separate the two speeds

Suppose the [AT104](AMT-WEDGE-TRANSPORT.md) three rows are
independent throughout a patch and the [AT106](AMT-WEDGE-ORTHOGONAL.md)
projected metrics span dimension two on its kernel leaves.
Impose the orthogonal Clebsch gradients. The printed sum of
squares **alone** leaves a continuum of possible splits on
regular patches with spare longitudinal budget. But if the
nonzero slip lies along the magnetic vector and all three
velocities are pairwise perpendicular, the total budget fixes
the rotational velocity and longitudinal speed, whenever a
regular split exists. The signed longitudinal velocity need
not be fixed. These are different kinematic hypotheses, not
two readings assumed simultaneously in the source.

### 1. A freely chosen longitudinal gradient can absorb the difference

Use a,b for the AT106 quotient coordinates, B for the
measured magnetic vector, V for slip, `θ=−u♭`. All terms
are in matching physical units with the known conversion
from the measured magnetic entry to the vorticity of a
velocity. Let

    M=α[c²(1−q)−v₀²]−|V|² = |R|²+α |D h|².

If the area density factors as `P′(a) Q′(b)`, take one
branch `R=(P+c₁) Q′ D b`, with constant offset c₁. Suppose
the residual `S=(M−|R|²)/α` is positive at the event.
The equation

    (η⁻¹+u⊗u)(dh,dh)=S

has local smooth solutions. For example choose a covector
p at the event with projected squared norm S; the derivative
of the left side in p is the nonzero vector twice its rest
projection. Choose a hypersurface transverse to that vector
and prescribe h there with matching tangential differential.
The implicit function theorem solves for the normal derivative
on the chosen branch. The characteristic ODEs of the smooth
first-order equation give a local graph because the initial
characteristic map has invertible differential. No global
potential or elliptic signal is invoked.

The same construction works on a smaller common neighbourhood
for an interval of offsets by continuous dependence of the
noncharacteristic construction. One can even hold the value
and tangential derivatives on the initial hypersurface fixed.
All measured `q,u,V,B` are identical, including their spacetime
derivatives; changing the primitive by `c₁ dQ` changes no
wedge. This conclusion uses no pairwise condition on D h.
If V is along B it already respects `V·R=0`. It is not a
statement about a separately observed total velocity.

### 2. How the moving planes remove the longitudinal freedom

Now require nonzero `V∥B` and pairwise orthogonality on
a patch with nonzero R. For the branch of §1, `D h` must
be parallel to `D a`: it is orthogonal to B and `D b`.
Thus for smooth scalars χ,τ,

    dh=χ da+τ θ.

In fact τ vanishes. Take the exterior derivative and wedge
with `da∧θ` to obtain `τ dθ∧da∧θ=0`. If τ is nonzero on
an open patch, contraction with B gives
`(ℒ_B θ)∧da∧θ=0` there since `B(a)=θ(B)=0`.
The two covectors da,θ are independent, so `ℒ_B θ` belongs
to their span there. But `ℒ_B da=0`, hence the second
Lie derivative stays in that span too. Subtracting the
divergence terms of AT104 cannot change the span. This
contradicts rank three. Therefore `h=H(a)` locally. This
step rules out an arbitrary time derivative without treating
the moving rest planes as spatial slices.

More generally a nonzero V with a component in the projected
gradient plane can rule out one or both orderings directly:
for the branch in §1 one needs `V(b)=0`, and for the other
`V(a)=0`. Both equalities together force V along B. The
recovery theorem here does not apply to every oblique V.

### 3. Reconstruction including branch selection

On each leaf first solve for the two coefficients

    M=A(a,b) g_a + C(a,b) g_b.

Two independent samples suffice but require consistency on
the entire patch. By §2 the two possible branches require
respectively

    A=α H′(a)²,              C=(P(a)+c₁)² Q′(b)²;
    A=(Q(b)+c₂)² P′(a)²,    C=α H′(b)².

The two cannot both hold on an open rectangle: the second
row's A depends nontrivially on b whereas the first row's
does not. Each offset is unique by the AT106 derivative
test. For the remaining one-variable coefficient require a
smooth square root after division by α, and integrate it
to obtain H. If positive, either sign works, so the tensor
does not determine the sign of this longitudinal flow. At
zeros test smooth signed roots rather than inserting a floor.
Passing all the rows suffices locally for the stated kinematics.

For an explicit common control use the moving example in
[AT106 §3](AMT-WEDGE-ORTHOGONAL.md#3-moving-controls-with-uniquely-determined-f)
with area `ε da∧db`, `a>0`, V a small constant multiple of
the unit z direction, `v₀=0`, and

    M=ε² a² g_b + α δ² g_a,       ε,δ>0.

Choose small constants on a bounded patch for positive q.
The strict split is `R=ε a D b`, `h=±δ a+constant`. The
looser split in §1 allows nearby offsets on exactly this
same tensor. The example is full occupancy kinematics only;
no material evolution, transverse wave law or onset is assumed.
The tests transform the covectors and observer together.
They do not justify storing reconstructed loads, or dropping
the sign when it is needed to advance a physical state.
Analytic deduction after `0cb0dee`.
