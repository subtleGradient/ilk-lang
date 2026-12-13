# Can unbounded pressure on moving causal sheets invade a cold ball?

## Freeze AT264

Extend [AT263](AMT-CONE-CURVATURE.md) to spacetime
singular sheets including null motion and intersections.
Preserve strict timelike cap normals and the exact
launch test. Include a projected-null exceptional
set if possible. Test which causal geometry really
matters and identify when the argument fails on
spacelike sheets. No separate sheet stress or
continuation assumed. Analytic only.

## Result · causal pressure sheets do not shrink the protected domain

Keep the [AT146 current and launch conditions](AMT-CONE-HOLE.md)
with local integrability but no q margin or pressure
tail test. On each compact launch subcylinder suppose
the closed set of points without a local essential
pressure bound consists of:

* a compact exceptional part with zero-volume spatial
  projection as in [AT263](AMT-CONE-CURVATURE.md);
* remaining points locally covered by regular C²
  hypersurfaces with spacelike or null normals.

Here local coverage means a neighborhood in which
the remaining singularities lie in a finite union
of such sheets. Their intersections need not be
transverse. Normals need only be non-timelike at
the covered points, using closed pieces locally.
Then the whole open inner light cone has zero
deviation energy. No restriction is put on how
fast pressure diverges near those sets subject
to integrability. There is still no additional
current supported **on** the sheets.

### 1. The curvature matrix for a moving test

For any C² f with `df=(−h,z)` uniformly timelike
and h positive write `v=z/h`. The normalized S
at the only possible loss of normal stiffness,
`q=0,w=v`, is the four-by-four matrix

    B(v)=[ |v|², vᵀ; v, v⊗v+(1−|v|²) Id ].

In particular for `a=(a₀,a_sp)`,

    B(v)[a]=(a₀+v·a_sp)²+(1−|v|²)(|a_sp|²−a₀²).

The matrix expression requires care with the time
slot: the limiting `S⁰⁰/(ρ+p)` is **|v|²**, not
one, since `p/(ρ+p)=1−|v|²` at q zero.
Equivalently use

    B(v)[a]=|a_sp+v a₀|²−|v×a_sp|².

This is nonnegative with kernel the line spanned
by `(−1,v)` (decompose a_sp parallel and perpendicular
to v). In particular every nonzero spacelike or null
normal has strictly positive contraction, uniformly
on compact normalized sets away from `|v|=1`.
For `f=F−t`, `B(v):∂² f` is exactly the graph
curvature used in AT263.

### 2. Add convex normal bends with small first derivative

Choose the event, compact cylinder and graph
`f₀=F−t` of AT263 using only the exceptional
projection for its curvature prescription. Thus
`B(∇F):∂² f₀≥1` on a neighborhood of that part.
All work can be restricted to a compact interior
spatial region containing `{f₀≥−δ₀,t≥0}` with a
small fixed slack δ₀ and the chosen upper time
bound. Keep the perturbation smaller than this
slack and the event and timelike margins. Choose
a smaller open neighborhood of the exceptional
part inside the positive-curvature region.
The remaining singularities outside it are compact.
Use a finite sheet cover with defining functions
`g_i`, and smooth nonnegative cutoffs `χ_i` compact
in their coordinate patches, equal to one on smaller
pieces that cover the required points of `g_i=0`.
The defining functions and cutoffs can be taken
through the launch boundary. On the selected compact
pieces `B(v)[dg_i]≥c_i>0` for every v in a fixed
closed sublight ball containing all perturbed v.

For positive a and δ define

    f=f₀+a Σ χ_i √(g_i²+δ²).

For `δ≤1` the C¹ change is bounded by `C a`
on the cylinder. The Hessian change is

    a Σ χ_i δ² (g_i²+δ²)^(−3/2) dg_i⊗dg_i + E,
    ‖E‖≤C′ a.

These follow by direct differentiation; the first
derivative of the square root as a function of g_i
has norm at most one. Every displayed rank-one term
has **nonnegative** B contraction even where another
sheet crosses it. First choose a small enough that
the cap margins persist and

    B(v):[∂² f₀+E] ≥ 1/2

on the exceptional neighborhood by continuity.
The same contraction has a finite lower bound −M
on the active compact region independently of δ.
Then choose δ so small that `a min c_i/δ>M+1`
when there are sheets to cover. At every selected
sheet point at least one term pays this amount.
Thus `B(v):∂²f` is strictly positive on the entire
active singular set and, by continuity, in a
neighborhood there. Neither a nor δ changes any
material field. They define a single smooth test
with finite second derivatives.

### 3. Apply and delimit

The [AT261 normal estimate](AMT-CONE-CONCENTRATION.md#1-a-timelike-cap-measures-velocity-mismatch-as-well-as-rest-energy)
holds for this f because h and `h²−|z|²` have
strict positive margins. As in [AT263 §3](AMT-CONE-CURVATURE.md#3-apply-the-exact-skew-cancellation),
compactness separates the parameter neighborhood
where the curvature term is positive from the
remainder where the normalized normal term is
bounded below. Off the singular neighborhood use
the local essential pressure bounds. The resulting
large-power gradient test and cold launch identity
give zero energy throughout the cap. Repeating
for strict events proves the stated domain on
interior slices, with the whole apparatus carried
under joint boosts.

For a spatial surface `g(t,x)=0` the condition is
`|g_t|≤|∇g|`, precisely a normal pattern speed
at most light. The material velocity need not equal
that pattern speed. A spacelike sheet can instead
have `dg` parallel to df, in which case its rank-one
bend pays **nothing** at the limiting state. Merely
making the coefficient larger does not fix that
zero. This argument does not decide such tangencies,
general rough sets or the arbitrary relative-pressure
case. Analytic deduction after `7d21831`.
