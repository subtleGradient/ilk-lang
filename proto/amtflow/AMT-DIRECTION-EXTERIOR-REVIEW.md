# Does the force-only collision exclude a weak single pair?

## Independent freeze · AT76

Audit [AT76](AMT-DIRECTION-EXTERIOR.md) (blob `ee473768a2e2`):
check the prescribed-field comparison off the gauge equations,
the first possible post-return source, separation from **both**
launches and the boundary terms in the local curl test. Allow a
slot error and track its cost. Analytic only, on a fixed finite
bath interval in the smooth weak domain.

**Pass for a vanishing local rotation.** The two gradient drives
alone suffice. In fact on a fixed compact part of the cold exterior
any such single pair must have rotation L¹ norm bounded **below**
independently of the small nonzero drive amplitude. This does not
exclude a branch retaining hidden load at zero drive.

## 1. Which equations have the slower cone?

Hold the actual inertial two-form K fixed, not its rest components.
In the [label rows](AMT-DIRECTION-LOCAL.md#1-state-and-off-constraint-system)
the vacuum action then has identically zero material derivatives.
The optical correction starts quadratically in material deviations;
the [directional term](AMT-REFERENCE-DIRECTION.md) contains both
`h²` and a commutator zero at cold rest. Differentiating a rest
projection cannot remove these zeros. Thus at constant cold entries
the field-dependent label momentum vanishes **as a function of K**:
even its derivative against `∂K` is zero. Neither the natural metric
rate nor entropy production starts there. Cold solves the unforced
material subsystem; it need not solve the gauge rows with this K.
Using total stress divergence for the comparison would require that
missing gauge equation.

Restrict the action Hessian first. With mechanical blocks U,H,
mixed block W and parameter column Q, complete the square in
`Y=δP−H⁻¹Qδz` using this restricted H. For unit l, `T v=v⊗l`,
the directional time form plus or minus spatial form divided by V
leaves, after the positive parameter and `Y∓Tv/V` squares,

    v·U v ± 2 v·W T v/V − (T v)·H T v/V².

At zero field and cold rest W vanishes and the subtracted numerator
is `α|v|²+(1+α/3)(v·l)²`. Hence any fixed `c_L<V<1` gives strict
positivity uniformly in l, persisting in bath coordinates by
continuity. The parameter shift is on amplitudes; differentiating
K in the material equations costs no unknown derivative.

For the difference w from constant cold, the symmetrized source is
bounded by `C|w|` on each force-free backward cone (C may depend on
the actual field derivatives). The shrinking-ball flux is
`−wᵀ(V A⁰+Aⁿ)w≤0` with outward normal n. Interior coefficient
derivatives cost at most C times energy. Zero initial energy thus
gives exact rest outside `|x−x_i|≤R+Vt`. This estimate does not
slow the gauge characteristics.

## 2. What can reach the test region?

For the [linear return](AMT-DIRECTION-EMISSION.md), both X and
`P_t` vanish after T, so original and elastic shape, velocity,
density and memory all have zero first variation there. Entropy
already does. In particular `M−I/3` and `B_elastic−I` are each
`O(ε²)`: subtracting their scalar parts makes the commutator
`O(ε⁴)`, hence `h²[M,B_elastic]=O(ε⁸)`. The quadratic optical
correction multiplies a field starting at degree four, again
giving degree at least eight. These counts hold with derivatives
by the smooth coefficient recursion: solve the constant linearized
system successively through degree seven, then estimate its degree
eight residual against the actual solution in a Sobolev norm
embedding into C¹. Time derivatives follow from the evolution.
The time and profiles must be fixed before shrinking ε.

Thus degrees four through seven obey both source-free Maxwell laws
after T. Their Cauchy data, including time derivatives, lie in
balls of radius `R+T` by coupled support. A backward sphere of
radius `t−T` must intersect one of those balls, giving precisely
`t−2T−R ≤ |x−x_i| ≤ t+R`. No such inner radius follows for the
exact field.

Apply the [proper-rotation translation test](AMT-WEDGE-RADIATION.md)
with elapsed time `t−T` and speed `V′>(1+V)/2`, below one.
The two margins for a shell point against its own and the other
material ball are at least

    (1−V)t−2(T+R),       D−2R−(1+V)t,

respectively. The first is positive at late finite t; the second
exceeds `(2V′−1−V)t+2(1−V′)T`. The enlarged launch balls at T
are disjoint too. Thus the quartic source has no mixed product
during preparation, and free superposition thereafter gives the
chosen nonzero total helicity coefficient H₄. Rigidly moving the
scalar profiles preserves gradient forcing and zero integrated
force and torque. Power uses the true velocity. No receiver force
or nonlinear material return enters.

## 3. Local test with imperfect identification

Write `B=Σ₄⁷ εʲ b_j` on the chosen slice. Each solenoidal coefficient
has a compact potential on three-space. On each slightly enlarged
material ball it is curl-free, hence a gradient. Subtract the
gradient of the primitive times a cutoff equal to one on a smaller
collar and supported in the enlargement. The enlargements are
disjoint. This gives a polynomial potential A compact in the open
exterior, with unchanged curl and helicity. Fix a compact exterior
set S containing all coefficient supports of A and B.

Let `curl r=γ b_actual+e`, γ constant nonzero. For a regular
[single pair](AMT-TOPOLOGY.md#2-what-the-clebsch-lift-adds),
`r·curl r=0` on this stationary patch, without a temporal rate
condition. Put `d=curl r−γ B`. Integrating only where A is compactly
supported yields

    γ² ∫ A·B = −∫ r·d − γ ∫ A·d

where the first integral on the right is over S (its integrand
vanishes off B). There is no trace term at either material front.
If `‖e‖∞=O(|ε|⁸)` on S, then `‖d‖∞≤C|ε|⁸` there. Consequently

    γ² |H₄+O(|ε|)| ≤ C (‖r‖₁,S + |γ| ‖A‖₁,S).

Since `‖A‖₁,S=O(|ε|⁴)`, this proves the lower bound. Keeping only
through degree six would generally cost `‖r‖₁,S/|ε|` instead;
mere local convergence would no longer suffice. Uniform `q→1`
is sufficient by the positive PP budget, even without derivative
control. Leading slot agreement alone is insufficient.

This transfers the [AT68](AMT-DIRECTION-HELICITY.md) obstruction
to force-only preparation with the stated smallness qualification.
It neither supplies a global rest slice nor inherits the supported
experiment's exclusion of arbitrary large lifts. It is a falsifier
for this comparison, not [physical admission](../../.tasks/task-shatter-relativity.md).
