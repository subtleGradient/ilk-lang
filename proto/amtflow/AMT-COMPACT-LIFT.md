# What does transverse orthogonality cost a compact packet?

## Freeze AT7

Use the [strong orthogonality reading](AMT-LIFT-RATE-REVIEW.md)
and leading free transverse pair on open three-space. Test whether
the exact part of rotational velocity rate can be discarded, and
whether compact boundary data alone eliminate it. Predict a global
energy restriction, a closed-streamline compatibility test stronger
than that restriction, and an escape obstruction with zero exact
part. Distinguish actual wave transport, changes of chart and
degenerate load histories. No added mechanical law or launch.

## Result · setting the potential rate to zero stops compact waves

Keep the [pinned distinctions](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain)
between orthogonality of Clebsch gradients G and transverse
orthogonality T. In a constant inertial bath tetrad use coordinates
`(ct,x,y,z)/ℓ`, first signed-amplitude coefficients and the matched
matrix curl convention. Transform the tetrad, derivatives and initial
slice together under boosts. The leading wave cone is Minkowski's.
No finite-load cone, mechanical back-reaction or heat is assumed.

    ė=−curl b,   ḃ=curl e,    div e=div b=0,
    r=l grad β,   curl r=b,    T: e·r=0.

Assume smooth fields with compact initial support in a ball of radius
R, no singular periods or internal boundaries. In all of three-space
induction implies

    ṙ=e+grad χ

for some scalar χ, since the difference is closed. χ denotes only
a potential here, not retained heat. Its gradient changes a loaded
velocity, not merely the notation for the Clebsch pair. The argument
also applies to smooth angular charts with globally smooth r and
no excised axis.

### 1. A condition on every slice, not just asymptotic radiation

Differentiating T gives the spatial transport equation

    e·grad χ = r·curl b − |e|².

Integrating uses compact e,b and gives `∫|e|²=∫|b|²=W`, the total
free wave norm `W=∫(|e|²+|b|²)/2`. Thus maintaining T requires
equipartition **immediately**, before [eventual free equipartition](AMT-RECOIL-PULSE.md#2-exact-equipartition-after-one-radius).
In particular a nonzero pure slip or pure wedge pulse cannot start
an undriven smooth interval under these assumptions. This does not
forbid a drive changing the curl equations during loading.

The same test applies after weighting by any smooth first integral
of e on the left, keeping the right side in its displayed form.
Along each closed streamline `dx/dσ=e(x)` at that instant,

    ∮ (r·curl b − |e|²) dσ = 0.

At a stagnation point the right side must vanish pointwise.
Neither restriction follows from the unweighted integral.

For an explicit failed slice take two disjoint compact tori away
from the cylindrical axis. On the first put `e=f(ρ,z) θ̂` with a
nonzero smooth bump. On the second put `l=g(ρ,z)` with a nonzero
smooth bump and `β=sin θ` there, extended by an axis-avoiding
smooth cutoff equal to one on a neighbourhood of the second torus.
Set `r=l grad β`, `b=curl r`. These data have single-valued
potentials, G, T, both divergences zero and nonzero b. Scale f
to match the two integrated norms. Every nonzero e circle has
`r=b=0` nearby, so its integral is strictly negative. No smooth
single-valued χ can maintain T even to first order. This is a
countercontrol, not a discovery configuration.

### 2. A lower bound on what cannot be discarded

Along each fixed bath coordinate the norm of r changes at rate
bounded by `|grad χ|` because T cancels e. This holds almost
everywhere even at zeros by absolute continuity of the norm
(on a zero set the norm derivative vanishes almost everywhere).
If `grad χ=0`, the support of r cannot move or expand. Then b
also remains inside the initial ball, whereas the free 3D wave
has left that ball by `t>2R` by the spherical means formula.
Equipartition gives W zero. A curl-free static r is not excluded.

More quantitatively, for any `t>2R` let `A_t` be the shell
`t−R≤|x|≤t+R` supporting b and its derivatives. It is disjoint
from the initial ball. Since `∫r·curl b=∫|b|²=W`,

    W ≤ ‖curl b(t)‖₂ ‖r(t)‖_{L²(A_t)}
      ≤ √W₁ ∫₀ᵗ ‖grad χ(s)‖_{L²(A_t)} ds,
    W₁=∫(|curl e|²+|curl b|²).

The latter derivative norm is constant by applying the free pair
to the curls. No estimate divides by a vanishing channel. For
any sequence of N such times separated by more than `2R`, the
shells are disjoint; the triangle inequality in the vector of
shell norms gives

    √N W ≤ √W₁ ∫₀^{t_N} ‖grad χ(s)‖₂ ds.

This is a kinematic rate cost, not energy dissipation. Reversing
both curl signs changes the sign of the e term in ṙ and of the
streamline source, not the zero tests or cost.

### 3. What compact matching does not decide

Even smooth compact fields admit `e=b=0`, `r=f(t) grad β` with
a spatially compact smooth β and constant-in-space multiplier f.
G and T hold. If desired, taper the multiplier outside the support
of β. Different f with equal initial values change the rotational
load rate while preserving both wave equations and exterior rest.
This uses the velocity ledger, not a regular radius chart. It is
an underdetermination witness only, not a demonstration of energy
production in a closed system. Nor does it prove incompatible
rates for every possible selection rule. Global matching through
nonzero regular channels still needs a law. In particular solving
the streamline equation instantaneously at every time is not a
causal update. Analytic deduction after `6eb73e1`.
