# Can exact torsion recoil support a smooth compact edge?

## Freeze AT150

Keep the [four PP connection choices](AMT-CONNECTION.md#two-completions-and-the-free-case)
with uncorrected η-raised deviation, exact ordinary skew
closure and slip budget. Allow finite-amplitude interiors
and a smoothly varying material axis returning to bath rest
outside the pulse. Use a curved spatial and temporal cap
near the cold boundary. Bound the implicit torsion solve,
its trace, Maxwell divergence and all remainder terms
without bounding curl by rotation speed. Distinguish full
exterior closure from leading closure and source assumptions.
Analytic only.

## Result · no smooth compact edge under exact closure and a resting exterior

The [AT147](AMT-RECOIL-SLAB.md) obstruction extends beyond
Taylor coefficients under the following extra assumptions.
An arbitrarily strong smooth interior cannot end in a
compact cold exterior on a nonzero time slab for these
four connection readings. The argument only needs the
connection equations and closure near the exposed edge.
It does not require a small-amplitude family or any
comparison between the sizes of the wedge and its primitive.

### 1. Equations and hypotheses

Use the [pinned PP choices](AMT-CONNECTION.md#two-completions-and-the-free-case)
in flat inertial bath coordinates. Let `D=1−q≥0`,
`q>0`, and u be the smooth unit timelike metric axis.
Use the symmetric metric `S=η/q+(1/q−q)u♭⊗u♭`, lower
skew A, and uncorrected current divided by `P_c`

    J=B+A^♯,   B=η(S−η)η,   A^♯=η A η,
    ∂μ J^μν + Γ^μ_μλ J^λν + Γ^ν_μλ J^μλ = 0.

The metric formula here requires care with signature:
in the u rest frame its 00 entry is `−1/q+(1/q−q)=−q`.
Thus B in that frame has entries `D,D/q,D/q,D/q`.
Require the actual skew electric and magnetic entries
e,b in that same rest frame to obey `|e|²≤aD`, `a=α³`.
Use **ordinary spacetime closure** `dA=0`. This is stronger
than leading Maxwell closure; a spatial wedge alone or
torsion-covariant cyclic equation does not imply it.

On an open finite slab suppose D,A are smooth and vanish
outside a common spatial ball. On the open exterior of
their joint spacetime support require u to be the constant
bath axis. This is a condition on a smooth continuation of
the frame through cold points, not a deduction of u from
an unloaded tensor. The connection is either PP-S or PP-eta
torsion with either metric or half completion:

    T^r_ij=G^rs(∂s A_ij−Γ^k_si A_kj−Γ^k_sj A_ik),
    G=S⁻¹ or η,        Γ=LC(S)+K(T).

K is the [linear contortion map](AMT-CONNECTION.md#two-completions-and-the-free-case)
for the chosen completion. There is no unspecified symmetric
connection, external force, additional stress or interface
measure in this test.

### 2. Exact residual near a cold edge

Work near a compact subset of the boundary approached from
an open region of identically zero D,A. Measure coefficient
norms in the fixed bath chart. Write `w=√D+|A|`, so
`w²` is comparable to `D+|b|²` there by bounded boosts and
the electric bound. All little-o estimates below are local
uniform bounds as the edge is approached, with the errors
zero at cold zeros where appropriate. In particular

    |∂D|=o(√D),    |∂A|=o(1),    |∂S|+|∂B|=o(w).

For the first bound, every second derivative of D vanishes
on this boundary by continuity. On a small surrounding
neighbourhood bound the Hessian norm by any fixed positive
δ. At nearby points move opposite the gradient a distance
`√(2D/δ)` inside that neighbourhood. Nonnegativity and
Taylor's inequality give `|∂D|≤√(2δD)`; the gradient
at a zero already vanishes. Shrinking the neighbourhood
proves the assertion. Terms differentiating u in S are
multiplied by `O(D)`.

Both completions have bounded linear maps K at rest.
The implicit equation has the form `Γ=LC+K(G∂A)+O(|A||Γ|)`.
The operator on Γ in the remainder has norm tending to
zero, so the exact local solve is unique there and

    Γ=o(1),       T^r_ij=∂^r A_ij+o(w).

Indeed `G−η=O(D)` and `|A||Γ|=o(w)`. The contraction
on the free index of the conservation law becomes

    Γ^ν_μλ J^μλ = ∂^ν Z + o(w²),     Z=A:A/4,

since the symmetric term is `O(D)|Γ|` and the skew
term is half the torsion contraction. Here `A:A` uses η.
The connection trace needs a separate estimate: the
initial crude bound `Γ=o(1)` in conservation first gives

    j^ν=∂μ (A^♯)^μν=o(w).

This uses `∂B=o(w)` and `|J|=O(w)`. Now
`T^μ_μλ=∂^μ A_μλ+o(w)=o(w)`. The metric completion
adds this trace to the Levi-Civita trace, the half
completion adds half of it. Consequently `Γ^μ_μλ=o(w)`
and its product with J is `o(w²)`. Merely bounding Γ
without this second step would not suffice.

Finally the ordinary Maxwell stress `M(A)` has divergence
bounded by a constant times `|A||j|` by `dA=0` and the
product rule. Thus the symmetric tensor

    Q=B+Zη+M(A)

obeys `∂μ(Q^μν+(A^♯)^μν)=F^ν` with `|F|=o(w²)`.
This is a local estimate on the exact equations, not
a replacement of the conserved current by a new source
energy. In particular a compact scalar test ψ in this
region satisfies `∫ Q:∂²ψ=−∫ F·∂ψ`.

### 3. Two different positive controls

In the u rest tetrad Q has temporal coefficient `D+|e|²`,
mixed vector of magnitude and orientation `±e×b` and
spatial matrix `(D/q+|b|²)I−e⊗e−b⊗b`. For any covector
`(τ,z)`, absorb the mixed term against `|z×b|²`:

    Q[(τ,z)] ≥ D τ²+(1−a)D |z|².

Indeed the magnetic spatial square, electric temporal
square and cross term form `|z×b ± τ e|²`. Hence on
the edge neighbourhood in bath coordinates
`Q[ξ]≥c D |ξ|²` for some fixed c positive. This alone
does not control `|b|²` for all directions.

For the latter cost use spatial **curvature**. Put
`f=|x−y|²/2−K₀(t−t₀)²` with fixed positive K₀.
At exact alignment of bath and material axes,

    Q:∂²f = 3D/q−|e|²+2|b|²−2K₀(D+|e|²).

A boost approaching the identity changes this by
`o(D+|b|²)` for fixed K₀, since all entries of Q are
`O(D+|b|²)`. Thus sufficiently near the edge,

    Q:∂²f ≥ |b|²−C D.

It matters here that u tends to the bath axis; arbitrary
bounded boosts need not retain this curvature sign.

### 4. Close the cap

If there is a nonzero event, take t₀ at that event and
y outside the common spatial support ball. Choose K₀
large enough to separate the maximum H of f over the
joint support from both time ends, as in the
[AT145 cap](AMT-CONE-EDGE.md#1-choose-a-cap-on-a-finite-slab).
All maximizers border the open zero region `f>H` since
`|∇ₓ f|` is bounded below on the support. They form a
compact set, so the estimates apply uniformly on occupied
points of the thin cap `g=f−H+δ>0` as δ decreases to
zero. Smooth spatial and temporal test cutoffs can be
placed off the occupied portion.

Use `ψ=(g₊)^k` with integer `k≥3` and these cutoffs.
Divide the integrand of `Q:∂²ψ+F·∂ψ` in the cap by
`k g^(k−2)`. It is at least

    (k−1)c D |df|² + g [|b|²−C D−o(D+|b|²)|df|].

The norm of df is bounded above and below there. For
small enough δ this expression is positive at every
occupied point with D or b nonzero: absorb the magnetic
error by the curvature term and `g C D` by the first
term. The electric bound leaves no other occupied points
with A nonzero. Every such cap has an open nonzero part
by the definition of support. This contradicts the zero
integral.

The argument does not bound gradients inside a strong
core by weak-field formulas. It does require smoothness
through a genuinely cold edge, the stated torsion
completion, raising convention, exact closure and exterior
frame. Failure of any one requires a new test. The chosen
inertial stress estimates and cap transform with the whole
bath under a joint boost. No physical evolution, weak
interface continuation or claim about all AMT laws follows.
Analytic deduction after `8c8f201`.
