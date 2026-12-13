# Is the material exactly stationary in the outgoing wave?

## Freeze AT76

For the unmodified [AT54](AMT-DIRECTION-LOCAL.md) directional
comparison, test whether cold mechanics in an arbitrary weak
gauge wave has an exact sublight domain of dependence. Do not
assume a prescribed gauge wave solves the coupled system. Use
only gradient forcing in [AT68](AMT-DIRECTION-HELICITY.md).
Check field tails through seventh order after a linear return
and whether a localized helicity test removes the need for
receiver support or a bound on temporal Clebsch rates. State
the needed smallness of hidden rotation. Analytic only.

## Result · no support force is needed for the weak-lift exclusion

In this particular directional theory the material stays **exactly**
at cold rest beyond a slower cone, even in the actual nonlinear
outgoing wave. Two compact gradient forces from the cold past can
give a collision there whose spatial wedge has no regular single-pair
velocity tending to zero locally in L¹ with the drive. The argument
needs no control on the Clebsch clock or derivatives of that
velocity. It uses the absence of a linear material susceptibility
of the field energy at cold rest. It is not a general property
of a medium carrying radiation.

### 1. An exact slower domain for material variables

Use the unmodified [AT54 action and label rows](AMT-DIRECTION-LOCAL.md#1-state-and-off-constraint-system).
Fix a finite interval of a smooth small coupled solution, and in
the **material equations only** regard its actual inertial K
and first derivatives as given smooth coefficients. These rows
are valid because the full solution obeys the gauge equations.
There is no assertion that an arbitrary K on a cold background
solves those equations. In particular use the label Euler rows,
not a divergence of a gauge stress evaluated off its equations.

The constant material state with rest coframe, ζ one and natural
metric identity solves these forced-coefficient material rows
where the spatial force vanishes, for **any** such K. Indeed
subtract the η vacuum action, which is independent of all material
variables. The [remaining optical coefficient](AMT-REFERENCE-DIRECTION.md#4-full-weak-frozen-symbol-not-just-the-selected-pole)
vanishes quadratically in `h=n−1,C=log B` and the polarization
at least cubically. Their first material derivatives are zero at
cold rest for every K; the spacetime derivative of that identically
zero first derivative also vanishes there. The remaining cold
mechanical stress is constant and the relaxation and production
are zero. No K-dependent external force is applied.

With K prescribed the principal argument of [AT54 §3](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone)
applies to the material Hessian alone: delete the wave variables
before shifting the six parameter gradients by the inverse
mechanical stiffness. Terms involving derivatives of K are now
lower order smooth functions of the material entries. At cold
zero field the rank-one graph test at speed V has mechanical
gap at least

    m+1−(1+4α/3)/V² > 0

for any fixed `c_L<V<1`, with `c_L²=(1+4α/3)/(m+1)`.
Both corrected energy blocks are positive. Thus the entire
material extension including the stationary offsets has a
strict V bound in bath coordinates on a sufficiently small
neighbourhood by continuity in the state, K and unit direction.
This is a bound for the material rows with K given, **not**
the fastest speed of the full coupled system.

Compare the actual material entries with the constant solution
using the same K on both sides. On shrinking V balls in the
force-free region the symmetric difference estimate has
nonpositive lateral contribution and only a bounded multiple
of the difference energy in the interior, including the terms
with prescribed derivatives of K. Zero initial difference
therefore remains zero. From compact driving inside radius R
balls centered at x_i beginning after time zero, the material
is exactly cold outside the union `|x−x_i|≤R+Vt`. The argument
uses neither a small but discarded speed difference nor
independent data for the wave. Joint boosts transport these
domains with the experimental bath.

### 2. Why orders five through seven matter

Take the [AT57 gradient profiles](AMT-DIRECTION-EMISSION.md)
and their rigid copies, supported until time T. Each has an
exact **linear** material return after T. Expand the true
solution through order seven on any fixed finite interval by
the smooth symmetric residual estimate of AT57, taking enough
spatial derivatives for a uniform `O(|ε|⁸)` remainder in
the field and its first derivatives. The first nonzero field
order is four. After T all material deviations are `O(ε²)`
including the reference distortion. Thus

    L−I=O(ε⁴),    J_dir=O(ε⁸),    (L−I)K=O(ε⁸).

The vacuum part is invariant under the material boost, so
motion alone introduces no lower-order source. Consequently
through order seven the inertial field coefficients solve
vacuum Maxwell after T, including both Gauss equations. They
are not assumed zero at orders five through seven.

By baseline support during the drive, at T each coefficient
is supported inside the launch balls enlarged by T. Hence
the free Cauchy formula for each entry in three space dimensions
puts their subsequent supports in the union of shells

    t−2T−R ≤ |x−x_i| ≤ t+R

at late t. For disjoint enlarged balls the initial wave data
can be separated by zero extension. This support statement
is for the coefficients, not for the exact field remainder.

### 3. Place the shells wholly in stationary material

Fix a number `V′` strictly between `(1+V)/2` and one.
Apply [AT69](AMT-WEDGE-RADIATION.md) to the fourth-order free
wave starting at T with initial support radius `R+T` and
separation parameter V′. It gives, at sufficiently large
finite t, two properly rotated copies with center distance

    D > 2[R+T+V′(t−T)] > 2R+(1+V)t

and nonzero combined magnetic helicity coefficient. The linear
mechanical sources are disjoint, so quartic superposition holds.
Require also `t−2T−R>R+Vt`. Each entire shell is then outside
**both** material balls, with strict room for collars. Choose
t and the two forces first; the true solution remains in the
small domain through t by taking ε sufficiently small afterwards.
The spatial forces are gradients, with zero integrated force
and torque at each instant and power set by the actual velocity.
They are zero after T everywhere.

### 4. Localize the helicity test, not the physical equations

At this t write `B=Σ_{j=4}^7 εʲ b_j` for the magnetic polynomial.
It has a smooth potential A of the same polynomial orders
compactly supported **inside the cold exterior**. To construct
it coefficientwise, first choose a compact potential as in
[AT69 §3](AMT-WEDGE-RADIATION.md#3-translate-a-proper-rotation).
It is a gradient on each slightly enlarged material ball because
the coefficient curl vanishes there. Subtract gradients of
the two primitives cut off within the disjoint enlarged balls,
leaving zero on collars of the material balls. Hence

    curl A=B,    ‖A‖₁=O(|ε|⁴),    ∫ A·B=ε⁸ H₄+O(|ε|⁹),

with nonzero H₄ by construction. No analogous cutoff is
applied to the actual magnetic field or the material velocity.

Assume a smooth single-pair rotation r on this cold region,
with `curl r=γ b_actual` for a constant nonzero conversion γ.
The projected relation is exactly this ordinary curl because
the material is stationary throughout the region. Then
`r·b_actual=0` pointwise. With integrals on the exterior,
integration by parts gives

    ∫ r·B = γ ∫ A·b_actual = γ ε⁸ H₄+O(|ε|⁹),
    ∫ r·B = ∫_{supp B} r·(B−b_actual).

The second line is bounded by `C |ε|⁸ ‖r‖_{L¹(supp B)}`.
All supports lie in a fixed compact exterior set. Thus the
lift cannot tend to zero there in L¹. In particular any
continuous weak-load reading with `q→1` uniformly there
fails, since the positive PP budget bounds `|r|²≤α³(1−q)`.
No assertion about a nonvanishing hidden load as ε tends to
zero is necessary. The leading-order identification alone
would not justify this estimate: it uses the direct slot
relation, or an error at most `O(|ε|⁸)` in that curl relation.

This removes the supporting-force qualification of AT68 for
small continuous lifts in the specified comparison. It does
not require a global rest foliation through the launch regions
or assume exact nonlinear Huygens propagation. It still does
not authorize physical evolution past the earlier cone or
velocity-identification failures. Analytic deduction after
`44f266f`.
