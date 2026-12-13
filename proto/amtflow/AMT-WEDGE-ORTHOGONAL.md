# Can the radius conversion and velocity recovery coexist?

## Freeze AT106

For [AT105](AMT-WEDGE-LOAD.md) on an open rank-two projected
metric family, require orthogonal projected gradients. Test
whether the area form and resolved squared speed select the
orientation and normalization of the velocity. Include the
integrability of the area density, the remaining ambiguity
without separate loads, and explicit moving controls with
unique spacetime area. Analytic only.

## Result · yes, with a separability test before the load test

For a nonzero projected wedge with the prescribed rank two
on every nearby kernel leaf, orthogonality fixes two unordered
gradient directions on the quotient. A single mixed derivative
then decides whether any such pair can yield the required area.
If a pair exists, a resolved rotational speed on the patch
determines its velocity uniquely. The potentials themselves
still have a normalization freedom.

### 1. The directions and the density

Use [AT105](AMT-WEDGE-LOAD.md) with a known F, for instance
from [AT104](AMT-WEDGE-TRANSPORT.md). In a local quotient
choose two smooth transverse sections whose projected
contravariant metrics `G₀,G₁` are independent. Every other
G along the same leaf is in their span. On the cotangent
plane diagonalize G₁ relative to the positive G₀. The two
eigenvalues are distinct, since equality would make the
metrics proportional. A pair orthogonal for every G must
therefore use those two unique eigenlines, in either order.

Locally each covector line is spanned by a coordinate
differential: straighten its one-dimensional kernel and
use the transverse coordinate. Since the lines are distinct,
the resulting functions a,b are coordinates together
(b in this note denotes a quotient coordinate, not the
magnetic vector). Write

    F=f(a,b) da∧db,      G=diag(g_a,g_b)

in that basis, f nowhere zero. A pair must have either
`λ=P(a),β=Q(b)` or `λ=Q(b),β=−P(a)` with the appropriate
one-variable functions. In either case `P′Q′=f`. On a small
rectangle this is possible exactly when

    ∂a ∂b log |f|=0.

Indeed integrate the mixed derivative and absorb the fixed
sign into one factor. Separate reparametrizations of a,b
add only single-variable log Jacobians and rescale the
mixed derivative; its vanishing is invariant. This step
does not follow from pointwise diagonalization alone.

### 2. The residual primitive and speed

Fix one such factorization and primitives P,Q. All others
rescale the two derivatives by reciprocal nonzero constants,
since a function of a equal to a function of b on a rectangle
is constant. Including both integration constants leaves
only these possible spacetime velocities:

    A₁=(P+c) Q′ db,          A₂=−(Q+d) P′ da.

The constants c,d are alternatives, not independent state
fields. Either form differentiates to F. The respective
required squared speeds on every leaf are

    m₁=(P+c)² (Q′)² g_b,     m₂=(Q+d)² (P′)² g_a.

For nonzero speed the two branches cannot both fit the same
measurements: that would make `g_a/g_b` constant on a leaf,
contradicting rank two. Within one branch two different
offsets agreeing on an open set would force P or Q constant,
contradicting f nonzero. Thus test the branch and one common
offset on the patch, rather than choosing independent signs
at different samples. This also permits a regular zero curve
of the velocity: the eigenlines do not merge there, and
continuity fixes the same ordering. Identically zero speed
is incompatible with nonzero F. If only an upper bound is
available from q, it may leave an interval of offsets; it
does not identify the longitudinal field or establish its
integrability.

For a passing pair, `|Dλ|>0` and `Dλ·Dβ=0` by construction.
The printed regular identity `m=λ² |Dλ×Dβ|²/|Dλ|²` now holds
with no denominator modification. It is still a derived
quantity. Slip perpendicularity, if required, is another
measurement test on the selected velocity.

### 3. Moving controls with uniquely determined F

In baseline inertial coordinates take `a=x, b=y−c₀ x`,
`p=exp z`, `c₀≠0` and

    u=Γ ∂t+p ∂x+c₀(p+p⁻¹) ∂y,
    Γ²=1+p²+c₀²(p+p⁻¹)²,       F=f(a,b) dx∧dy.

Use positive f and measured magnetic vector `Γ f ∂z`.
The normalization follows from the corrected
[AT104 volume control](AMT-WEDGE-TRANSPORT.md#3-controls-separating-transport-divergence-and-freedom).
The three coefficient functions of the material covector
in the transverse t,x,y coordinates span the same space
as `Γ,p,p⁻¹`. Their value and two z derivatives are independent
since `Γ″−Γ=−1/Γ³`, whereas `p″=p` and `(p⁻¹)″=p⁻¹`.
Multiplying all three by one nonzero function and replacing
z by a smooth flow parameter preserve this Wronskian rank.
Thus AT104 fixes F uniquely; it is not being chosen from
an undetected family of temporal extensions.

The projected metric in the a,b basis has

    g_a=1+p²,     g_b=1+c₀²+c₀²/p²,     G(da,db)=0.

The ratio varies, giving rank two. At `f=1` the load
`m=a² g_b` selects `A=a db`, even across a zero. The same
area with `m=4 g_b` fails since no constant offset makes
`(a+c)²=4` throughout an open patch. At `f=exp(ab)` the
mixed derivative is one, so **every** orthogonal lift fails
before using m, although the ordinary wedge exists. On a
bounded patch a common small factor on F and A and its
square on m may be used to place the controls inside a
positive budget. These examples neither prescribe an
evolution nor identify moving projected gradients with
derivatives on the printed fixed Euclidean slice. Analytic
deduction after `b1f80f2`.
