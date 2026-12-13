# What information suffices to recover the hidden preparation?

## Freeze AT214

Use [AT213](AMT-NULL-PHASE-LABEL.md) to test a growing
number of independent indistinguishable collision pairs
at fixed charge totals within each ensemble. Seek a
matching label cost on that family. For general weak
states with compact deviations and known exterior X,
test reconstruction from the measured field, first
clock gradient and two local improved currents on one
slice. Address conditioning, locality and irreducible
data separately. Analytic only.

## Result · one bit per controlled collision; a separate whole-slice inverse

The label obstruction is extensive. Even adding the
local common shift current to the visible history
does not remove it. Conversely with two particular
local currents, the first **unnormalized** clock
gradient, F and one exterior phase, weak compatible
data admit a unique whole-slice reconstruction. This
inverse is not a prescription to evolve by instantaneous
communication.

### 1. An exact finite family

Place n copies of the [AT213 triples](AMT-NULL-PHASE-LABEL.md)
farther apart than twice the outer signal radius through
the common detector time T, including the compensation
bumps. Use the same δ for each. Independently choose
A or B in each triple. This gives `2ⁿ` compact data
sets with exactly the same global charges, energy,
momentum and angular momentum at fixed n. Translations
do not change orbital totals since each triple has
zero net momentum. Initial energy grows linearly with
n at fixed δ. The histories through T can be assembled
on the disjoint causal supports by uniqueness; no
small global high norm uniform in n is needed.

Before contact all the AT213 observations coincide.
So does the **common current field** since F vanishes
and the kinetic sum is symmetric in χ and σ. The n
later load readings distinguish every bit string,
by the same positive gap versus exact zero in each
cell. Any additional exact code predicting these
readings must therefore have at least `2ⁿ` possible
values conditional on the shared observations, or n
bits in a fixed-length binary code. Conversely one
bit per cell recording which clock received its second
bump suffices given the family recipe. The second
local current below distinguishes the launch choices
by weighting χ and σ unequally at a bump interior.
This is not a lower bound of n real scalar fields or
a minimality statement for all laws.

### 2. Algebraic inversion at known phase

Use the fixed Noether representatives in
[AT193 §1](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances),
not just the integrals of their densities. In the bath
chart let `p_i=dφ_i` be covectors, `p₀=dt`,
`j(p)=−2P′(−p²) p^♯`, and let `L_F p` denote the
vector with contraction into volume equal to `F∧p`.
Its Euclidean operator norm is bounded by the form
norm `|F|`. Given F and p_φ the metric-dependent
current `j_φ` including its axis reaction is computable.
Write the two **four-vector** observations as

    C=j_φ+j(p_χ)+j(p_σ)−f(X) L_F(p_σ−p_φ),
    B=j(p_χ)/2+j(p_σ)+f(X) L_F p_φ.

Eliminate χ first:

    j(p_σ)+f(X) L_F p_σ = 2B−C+j_φ−f(X) L_F p_φ,
    j(p_χ)=2[B−j(p_σ)−f(X) L_F p_φ].

The spatial entries of the current are essential to
this particular inversion. The first normalized axis
alone is not the assumed datum.

To specify a uniform weak chart put
`J=diag(3,−1,−1,−1)=j′(p₀)`. Choose a closed ball
of radius r about p₀ in the regular domain on which
`‖j′−J‖≤1/4`, and require `a |F|≤1/4`. The two
left sides are then Lipschitz perturbations of J
with derivative error at most 1/2. Thus either map
has inverse Lipschitz constant at most two on its
image, by integrating the error along line segments
and using the least singular value of J. If the
right side differs from the respective map at p₀
by at most `r/2`, the fixed point iteration with
linear part `J⁻¹` is a contraction of the ball into
itself. Shrink the input neighborhood so this holds
successively for σ and χ for **all** trial phases.
Such a neighborhood exists uniformly by compactness
of the period and exact equality at rest. No
assumption of solvability for distant data is made.

### 3. Recover the phase on a compatible slice

For trial X denote the preceding outputs by p_i(X).
Use `D_obs=(F,p_φ,C,B)` in this section. On the
initial slice the missing phase satisfies

    ∇X=G(D_obs,X)=[p_χ(X)−(p_σ(X)+p_φ)/2]_space.

Along any path from the prescribed exterior this is
an ordinary differential equation with a smooth
periodic right side. The true compatible lift solves
it, so uniqueness gives path independence on the
stated data. For arbitrary putative measurements,
disagreement between paths is a rejection condition,
as are failures of the remaining clock curl and
gauge constraints. There is no choice of a preferred
integration path to repair a mismatch.

For explicit conditioning, at fixed observations
implicit differentiation gives
`|p_σ′(X)|≤4(1+r)|κ| |F|` and
`|p_χ′(X)|≤4[(13/4)|p_σ′(X)|+(1+r)|κ| |F|]`
since `‖j′‖≤13/4`. Hence `|G_X|≤60(1+r)|κ||F|`.
Taking `C₀` a uniform bound for the observer-data
derivative on a smaller convex input chart, along a
unit-speed path of length L the phase discrepancy
between two compatible data sets is bounded by

    exp(60(1+r)|κ| ∫path |F₁| ds)
       [ |ΔX_ext| + C₀ ∫path |ΔD_obs| ds ].

Here split the difference first in phase at the
first data, then in data at fixed phase, and choose
consistent lifts. This is not a uniform local
condition number as L increases. The recovered
temporal gradients give the phase rate and all
metric-dependent momenta. The two arbitrary uniform
offsets preserving X are unobservable in this law.

### 4. Why knowing the exterior is not local knowledge

Even both currents can miss X on a field-free patch.
Take the B pair of AT213 with all initial gradients
zero in a ball covering its full detector past. Add
a **constant** χ offset there, tapering to the same
exterior far away. Compare offset zero with
`π a/(2κ)`. The taper may be made smooth and broad:
with no seed there it is an independent χ wave and
scales as in [AT188](AMT-NULL-TILT.md#3-mechanical-access-and-finite-detector-control)
or by small-gradient finite-time estimates. The two
solutions agree in all these local readouts until
contact in the inner ball, including both currents,
since F remains zero there before the two waves meet.
But the second-order field coefficient uses slope κ
in one and zero in the other. By the fixed-time
AT213 estimate the latter field is `O_T(|δ|³)` and
load `O_T(|δ|¹²)`, versus a positive eighth-order
coefficient in the former. The exterior taper is
visible on a full slice, so there is no contradiction
with §3. It communicates nothing superluminally:
the relative phase is already different at launch.

These are alternative observations for an inverse
test, not extra columns to store alongside independent
state. Keep gradients or their independent potentials
and the required phase reference, reconstructing the
currents and stress rather than recording them twice.
The apparatus and measurements transform together.
The comparison's extra information has not been
derived from PP's tensor. Analytic deduction after
`6f3b136`.
