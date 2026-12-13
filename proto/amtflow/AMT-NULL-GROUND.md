# Is uniform clock rest an energy ground state at fixed charges?

## Freeze AT192

Keep [AT181](AMT-NULL-PUMP.md) with compact perturbations,
all Gauss and gradient constraints, and the full translation
energy. Derive the three separately improved shift charges,
then test arbitrarily small pointwise data at large spatial
scale for lower energy at the same charges, momentum and
angular momentum as rest. Bound the cost of any compensating
rate data and check gauge or boundary ambiguities. Separate
an energetic failure from actual dynamical access.
Analytic only.

## Result · the three-clock comparison has no fixed-charge energy floor

For **every nonzero κ**, there are smooth compact
perturbations with all three improved shift charges,
linear momentum and angular momentum equal to those
of rest, but with arbitrarily negative **total energy
difference** from the same uniform exterior. All physical
gradients relative to rest and all two-form entries can
be made arbitrarily small pointwise. This invalidates
a ground-state interpretation of this comparison on
unrestricted spatial scales. It does not describe a
source-free history going from rest to those data.

### 1. Hold the correct charges fixed

Use [AT181's orientation and sources](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).
For each cyclic triple `(i,j,k)` define

    ι_Ki d⁴x=φ_j F∧dφ_k,       K_i⁰=−φ_j b·∇φ_k.

Then `∂μ K_i^μ=S_i` by closure. The finite relative
shift charges and translation energy difference are

    Q_i=∫ (j_i⁰−1+κ φ_j b·∇φ_k) dx,
    ΔE=∫ (T⁰⁰−T⁰⁰_rest) dx.

There is no gauge potential in either integral. Adding
a constant to a clock changes the charge by a multiple
of `∫ b·∇φ_k=0`. Interchanging j,k with a compensating
sign is also immaterial by parts. Improvements by
spatial divergences have zero integral for compact
perturbations with the same exterior. The spatial
improvement flux vanishes outside the perturbation.

The [AT183 common work](AMT-NULL-PUMP-DECAY.md#1-statement-and-common-shift-work)
is precisely

    ΔE−Σ Q_i = ∫ H_tan dx − κ ∫ X b·∇Y dx,
    X=χ−φ,      Y=σ−φ.

Indeed the sum of the three cyclic products equals
the last product after spatial integration by parts.
The extra term can have either sign. To decide whether
this matters for translation energy, the **individual**
charges must be restored, not just their sum.

### 2. A compact constrained core

On the initial slice use `φ=0`, `χ=X`, `σ=Y`, all
three rates one and `E=0`. Choose fixed smooth compact
real functions f,h in the unit ball, axisymmetric with
respect to z and even in z, with nonzero
`C=∇f×∇h` somewhere. For example multiply `x²+y²`
and `z²` respectively by the same radial cutoff equal
to one on a smaller ball. Let

    b₀=sign(κ) curl C,         y_vec=x_vec/L,
    X=λ L f(y_vec),   Y=λ L h(y_vec),   b=λ b₀(y_vec).

Here λ is positive and small. The fields satisfy
`div b=0`, `D=0` since the first axis is at rest and
`J=E·b=0` in the constitutive law, and the gauge
charge `J⁰` vanishes since `∇φ=0`. Both Gauss conditions
therefore hold, and all clock gradients are compatible.
No cavity, singular chart, boundary charge or gauge
holonomy is used. This is a reverse energetic control.

The signed integral is **positive** before subtraction:

    κ ∫ X b·∇Y dx = |κ| λ³ L⁴ ∫ |C|² dy_vec =: P_L.

This follows by moving curl onto `f∇h`. All of it
enters `Q₁`; the other two topological charge terms
vanish. The three raw momentum-density deviations
`j_i⁰−1` are `O(λ²)` here: the rates are fixed, the
spatial gradients affect Y_i quadratically and the
normalized first axis at zero spatial gradient is
independent of its rate. The field overlap contribution
to that temporal derivative is zero. Consequently

    Q₁=P_L+O(λ² L³),         Q₂,Q₃=O(λ² L³),
    ∫core H_tan dx=O(λ² L³).

The spatial translation momentum is purely meridional:
the field momentum vanishes and the remaining entries
are `−Σ j_i⁰ ∇φ_i`. By axial symmetry there is no
integrated transverse momentum and by reflection in z
no longitudinal momentum. The orbital angular momentum
density is azimuthal and integrates to zero. These
statements use the full symmetric stress, not the
subtracted dilation current.

### 3. Restore all three charges cheaply

Far outside the core, take a smooth nonnegative radial
bump η of unit integral supported in a fixed annulus
`2<|y_vec|<3`. Use radius scale `M=L²` for `L>1`.
Leave every clock value and the two-form unaltered there,
and set the three temporal momenta exactly to

    j_i⁰=1−Q_i M⁻³ η(x_vec/M),

where the Q_i on the right denote the core values.
In this annulus only the independent pure clocks remain,
and their momentum maps `s↦2s P′(s²)` have derivative
three at one. Thus the rates are uniquely realizable
near one with changes `O(max |Q_i|/M³)`. The charges
cancel exactly. There is no momentum, angular momentum
or Gauss cost from the annulus. Its tangent-plane work
is bounded by `C Σ Q_i²/M³` by Taylor's theorem on a
fixed regular interval. Its raw energy difference need
not be positive: that is why the fixed-charge comparison
was necessary.

With the full charges now zero,

    ΔE=−P_L + O(λ² L³) + O((P_L+λ² L³)²/L⁶).

For example `λ=L^(−1/2)` gives a negative term of
order `L^(5/2)`, core cost `O(L²)` and annular cost
`O(L⁻¹)`. All pointwise gradient and field deviations
tend to zero, while the potential differences X,Y
are not uniformly small. The full data lie strictly in
the regular coupled domain for large L. Each admits
local smooth evolution. The κ zero control lacks P_L
and has positive tangent work near uniform rest.

This is not a negative absolute local Hilbert density:
the comparison removes the same infinite constant bath
on both sides by integrating the compact difference.
The family is also not small in [AT183's localized norm](AMT-NULL-PUMP-DECAY.md),
nor in the scale-sensitive tilt bound of
[AT187](AMT-NULL-PUMP-CORE.md). Zero relative momentum
and the energy comparison refer to the common rest
apparatus carried under joint boosts. Additional conserved
sector labels, a restricted preparation space or a
different interaction require their own test. Neither
reachability at the same energy from exact rest nor
vacuum decay follows. Analytic deduction after `20b0a02`.
