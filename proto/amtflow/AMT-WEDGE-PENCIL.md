# Can a regular constitutive change cure the direct pair near zero?

## Freeze AT111

Extend [AT110](AMT-WEDGE-ACTION.md) beyond quadratic polynomials
to smooth scalar actions of R,F and material variables, with
an isotropic positive electric and magnetic cold block. Check
arbitrary cold slowing, mixed terms, parity, material principal
coupling, chart dependence and compatibility at and near λ zero.
Require a nonreal constrained root changing an observable, or
locate the precise escape. No campaign.

## Result · the bad branch survives smooth changes of the constitutive law

Regular nonlinear slowing, a different finite rotation inertia
and the recoil of the single-shape isotropic medium cannot
repair the direct-pair comparison on an open cold neighbourhood.
There are compatible arbitrarily small data with a nonreal
principal frequency even where λ, both spatial gradients,
the wedge and rotational velocity are nonzero. This result
is about which variables are **varied**, not a ban on using
Clebsch charts to represent an independently evolved field.

### 1. Assumptions that matter

Use `R=λ dβ`, `F=dλ∧dβ` and a real C² local scalar L of
R,F and the material variables, with no separate dependence
on the derivatives of the pair. Allow mixed R,F Hessians,
terms linear in R and arbitrary higher terms consistent with
that regularity. In a fixed inertial tetrad at cold rest
assume the F-only Hessian has quadratic form

    A |δE|²−C |δB|²+2D δE·δB,        A,C>0.

All constants here are finite. Even `C/A<1` is permitted:
the countertest does not require optical saturation. Assume
the material equations have regular propagating principal
rows at the reference and zero mixed principal Hessian
between F and material there. For a covariant action with
only density, isotropic scalar parameters, axis u and one
symmetric rest shape, this last property follows from the
[AT46 half-turn argument](AMT-ENTROPY-ONSET.md#1-no-vector-from-one-shape):
at `R=F=0`, the F derivative vanishes identically as those
material variables vary. The same holds in fixed coordinates
since the zero tensor transforms to zero. No supplied second
axis or independent directional order is assumed.

The two field equations are the scalar Euler equations,
not those equations plus an independent one-form variation,
Gauss multiplier or extra gradient constraint. Material
examples include the [AT36](AMT-ENTROPY-CURRENT.md) labels
with algebraic proper parameter rates and compatible spatial
momenta. At nonzero frequency their stationary parameters
have zero principal increment; the remaining material block
is the label displacement pencil. More generally the proof
needs the material block to be smoothly eliminable near the
nonreal frequency tested below, with any extra mixed terms
vanishing after the scaling in §2. Singular changes to the
principal equations are outside these assumptions.

### 2. An open chart with arbitrarily weak load

At a rest event take first jets

    λ=ε²,    dβ=ε dy,    dλ=ε(dx+T dt),      T>√(C/A),

with fixed T and positive ε tending to zero. These give
`|E|=ε² T`, `|B|=ε²`, `r=ε³ dy`, `w=0`. Both field and
spatial Clebsch-orthogonality tests `E·B=0`, `Dλ·Dβ=0`
hold at the event. No restriction of the perturbations to
preserve the latter is imposed. The data are realized on a
ball about the origin by affine spatial functions and constant
initial rates, smoothly extended by cutoffs. Material data
may be the reference there. This tests the frozen system
on an open data domain, not preparation by an actual drive
from an entirely zero chart. Even if one excludes λ zero,
a smaller ball about the event stays off that set.

For phase `k=dz−ω dt` rescale the two scalar amplitudes to
`a/ε,b/ε`. This is an invertible change at each tested
state before taking a limit. The principal variations are

    δF=k∧[a dy−b(dx+T dt)],         δR=ε b k.

The undifferentiated increment of λ in R is lower order.
The second variation of F against aligned phase gradients
vanishes exactly, and R has no second derivative with respect
to gradient variables. Consequently no first derivative of
L contributes to the field principal quadratic form. Every
bounded R Hessian term now disappears in the limit, including
mixed material or area terms. The F-material entries tend
to zero by §1. For an aligned phase `δE·δB=0` identically,
even for complex amplitudes with bilinear contraction. The
remaining two-by-two pencil is diagonal:

    (Aω²−C) a² + [A(ω²+T²)−C] b².

Indeed the electric increments are proportional to
`(ω b,−ω a,T b)` and the magnetic squared norm is `a²+b²`.
The b branch has a simple root `ω₀=i√(T²−C/A)` strictly
off the real axis. Its δF is nonzero. The vacuum light or
slowed branch is not being used to infer the failure.

### 3. Constraint and recoil check

The material pencil is invertible near ω₀ by the stated
regularity (in AT36 all its reference speeds are real).
Eliminating it costs a term tending uniformly to zero on a
small complex disk about ω₀. All entries are polynomial in
ω before elimination and continuous in the background. Thus
on a circle containing only that simple root, the coupled
reduced determinant has the same zero count for sufficiently
small ε by Rouché's theorem. Its null vector tends, after
normalization, to the b polarization. In particular the
skew field changes at principal order, not just the chart.
The time kinetic block after rescaling tends to the positive
diagonal field block A together with the regular material
kinetic block. There is no vanishing highest-time coefficient
to turn the displayed root into a constraint at these events.

The scalar jets automatically satisfy spatial curl compatibility
and simple-form linearization. Label displacement amplitudes
automatically satisfy the label-gradient constraints. Any
Gauss equation of the independent massive vector would change
the allowed jets; as [AT110](AMT-WEDGE-ACTION.md) makes
explicit, it is not an equation of this direct action.
An invertible point reparametrization of the two scalars
acts by congruence on the principal symbol and cannot remove
the root. At fixed ε, increasing the spatial wave number
scales the imaginary frequency without bound. This is a
necessary hyperbolicity failure in the physical bath frame,
not a comparison of a massive phase speed with a signal cone.

### 4. Pivot

For this mechanism a regular choice of radial coefficient
or higher powers of measured slots does not address the
failure. To evade it one must change an assumption, for
example constrain the accessible gradient sector, include
independent gradient stiffness for the scalar variables,
change the cold mixed principal block, or vary a different
physical field. Each has costs: excluding the electric side
in particular needs a preservation and onset argument at
the cold zero field. No such positive gate follows here.
Analytic deduction after `2602d2b`.
