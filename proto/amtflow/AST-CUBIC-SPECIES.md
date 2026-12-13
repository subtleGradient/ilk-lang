# Does energy minimization select identical species?

## Freeze CS1

Fix one [bounded C3 law](AST-CUBIC.md) in flat η with the strict
mass gap. Test whether the [rest minimizing energy](AST-CHARGE-REVIEW.md)
is concave in positive internal charge, and whether equal sharing
between two separated minimizers is energetically preferred. Require
strictness, possible corners and the free threshold without assuming
uniqueness, a quantitative fixed-total-charge transfer test, actual
finite-separation comparison with zero total momentum, and implications
for proper frequencies and invariant masses. Distinguish variational
preference from a dynamical transfer rate or spontaneous selection.
Analytic reverse test only.

## Result · a sharp onset, then a continuum of distinct masses

There is a preferred **edge** but no preferred equal division.
At the onset charge a localized minimizer ties the free infimum.
Above onset, minimum rest energy increases continuously while every
minimizing proper frequency decreases strictly with increasing charge.
Putting slightly more charge in one of two equal cycles and less in
the other lowers their total energy, even for suitable finite-distance
data. This is a direction in the space of states, not a decay law.

### 1. The useful variable is charge, not charge squared

Use `c=1`, `M,g,λ>0`, `μ²=M²−3g²/(16λ)>0` and the [fixed-charge
functional](AST-CHARGE-REVIEW.md#stronger-result-on-the-invariant-branch)
with `A=∫|∇u|²`, `N=∫|u|²`. This is the exact scalar branch at
unit proper density, full occupancy, relaxed cold material and zero
material velocity. No mechanical exchange occurs there. For each
positive q the map `u(x)=f(x/q^(1/3))` is bijective. Hence

    I(q)=inf_f [ q^(1/3) A(f)/2 + q (∫V(|f|)+1/(2N(f))) ].

Each trial curve is concave and its linear coefficient is at least
μ. The infimum is concave (intersect hypographs), finite, continuous
and satisfies `I(q₂)−I(q₁)≥μ(q₂−q₁)` for `q₂>q₁`. Spreading and
the [large-ball trial](AST-CHARGE-REVIEW.md#L76) give `I≤Mq` and
`I(q)/q→μ` at infinity. The [positive charge bound](AST-CHARGE-COST.md#1-a-charge-gap-from-the-free-radiation-comparison)
and dilation therefore give a finite `q_*>0` with `I=Mq` through
`q_*` and `I<Mq` thereafter. A finite minimizer at any q gives
a strictly concave upper trial touching I there, since `A>0`.
In particular no minimizer can occur below `q_*`: dilating it to
any larger charge still below onset would beat the free threshold.

### 2. The onset itself has a localized state

Take positive minimizing profiles at `q_j↓q_*` from above. Their
H¹ norms are bounded by the mass gap. By the Q3 inequality
`A_j N_j>4/(g² S⁶)` their gradients cannot go to zero, and
`∫F_j⁴>2A_j/g` prevents vanishing. Correct the rates to charge
`q_*` by projection; the cost change tends to zero since N stays
away from zero. As in the [compactness proof](AST-CHARGE-REVIEW.md#L98),
translate to extract a nonzero weak H¹ limit F, with a.e.
convergence, and let `N_j→n`. If `N(F)<n`, put `p=q_* N(F)/n`.
The norm and power splittings give

    M q_* ≥ J_p(F) + I(q_*−p) ≥ M p + M(q_*−p).

Equality would make F a minimizer at `0<p<q_*`, excluded above.
Hence there is no missing mass. The remaining gradient and potential
cost must vanish by positivity, giving strong H¹ convergence and
attainment. The elliptic profile and decay arguments apply to F.
This does **not** make every threshold minimizing sequence compact:
arbitrarily spread free trials still tie in the limit.

For any attained charge q and profile F the dilation trial through q
is `T(tq)=t I(q)−(t−t^(1/3)) A(F)/2`. Its slope at q is

    T′(q)=[I(q)−A(F)/3]/q = q/N(F) = ω.

For the middle equality, vary the spatial scale in `J_q` at fixed
q: `A/6+∫V=q²/(2N)`. The tangent with slope ω lies strictly
above I at every other positive charge. Consequently for any two
attained charges `q₁<q₂`, regardless of multiplicity,

    ω₁ > [I(q₂)−I(q₁)]/(q₂−q₁) > ω₂.

At differentiability points `I′=ω`; no differentiability assumption
at corners is needed. In particular the left derivative at onset is
M and the right derivative is at most `M−A(F)/(3q_*)<M`. Thus
the first minimizing cycle has a proper frequency separated from
the free mass even as the binding energy tends to zero. The branches
at higher charge approach frequency μ by concavity and the asymptotic
slope. By the [stress boost calculation](AST-CHARGE-REVIEW.md#L57)
the invariant mass is I(q), not the detector phase frequency or
the energy in a boosted frame.

### 3. Equal sharing is an energetic maximum along a transfer path

Take two identical minimizing profiles of charge q at or above onset.
Scale their volumes by `1±z`, `|z|<1`, keeping the same angular
frequency. Their separate charges become `q(1±z)`. Without any
re-minimization the sum of energies changes by exactly

    A(F)/2 [(1+z)^(1/3)+(1−z)^(1/3)−2]
       = −A(F) z²/9 + O(z⁴).

This strict saving is not a comparison between two different total
charges. The states along this trial need not be exact rotors.
For unequal attained charges the linear variation of this construction
for a transfer dq from the smaller to the larger is
`(ω_large−ω_small)dq<0`.

For an actual finite separation D put the scaled profiles on the
same slice at `±D e₁/2`, add them as real fields U, and set
`U_t=i(2q/∫U²) U`. Total charge is exactly `2q`, momentum density
zero pointwise, and energy is invariant rest energy. Reflection
interchanges z and −z. On `|z|≤1/2` this energy converges in C²
in z to the preceding sum as D grows: every overlap and its first
two derivatives contains decaying factors from both centers with
at most polynomial distance weights from differentiating dilations.
Uniform exponential bounds follow from the profile equation and
tail, and the denominator tends to `2N(F)` with two derivatives.
The charge in the right half similarly tends in C¹ to `q(1+z)`
when the right volume is increased. Thus for every sufficiently
large finite D the equal split is stationary by reflection and has
strictly negative curvature along this true charge-transfer path.
The reference pair itself need not be stationary under evolution.

### 4. What this excludes

An energy minimum at fixed **total** internal charge does not
explain repeated identical nonzero masses in this isolated scalar
sector. Even the lower edge is a coexistence point with spreading
sequences, not a selection mechanism. The [phase-current result](AST-CUBIC-PAIR.md)
allows transfer of either sign; it does not enforce downhill flow.
The full mechanical law can exchange charge and store heat, and
the trial compares energies rather than conserving energy dynamically.
No fusion rate, instability eigenmode, particle spectrum or natural
formation is deduced. Analytic result after `09f4172`.
