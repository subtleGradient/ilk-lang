# Can unresolved field oscillations carry a persistent sublight pattern?

**No for a uniformly persistent, escaping sublight track under the
regularity and transport hypotheses below.** The proof uses momentum
balance of the *quadratic* field stress, not convergence of the fields.
It allows arbitrarily fine oscillations in field and density. It does
not exclude isolated focuses or a pattern traveling at light speed.

## Assumptions and choice of windows

Use the smooth, intact [heat law](AST-HEAT.md) and the budgets, material
bounds and heat escape (1) of [the ballistic-window argument](AST-PATTERN.md).
Keep translated `C¹` compactness of four-velocity. Drop both density
compactness and field compactness. In the η far-rest frame let a center
`y(t)` be Lipschitz with `|y′|≤v_*<1`. Suppose `limsup |y(t)|/t>0`
and a ball of fixed radius about it contains at least e positive relative
energy throughout all sufficiently late times. The same proof works
with integrated energy at least e per interval of some fixed length.
The persistence assumption concerns energy, not signed field amplitude.

Choose a fixed unit direction n and `a>0` so along a subsequence
`n·y(t)≥2at` (take a convergent subsequence of directions). Choose
record times `t_j→∞` of `n·y(t)−at` on the intervals ending at those
times of large displacement. Then `n·y(t_j)≥at_j+O(1)` and

    n·[y(t_j)−y(t_j−r)] ≥ ar,       0≤r≤t_j

if the track starts at zero time. A fixed later starting time just
shortens the interval. Translate by `(t_j,y(t_j))`. The centered tracks
converge along a subsequence locally uniformly to a Lipschitz path z
with `z(0)=0`, `n·z(t)≤at` for `t≤0`. We will average into the **past**.
Every fixed translated box is cold by (1); no straight-line motion is
assumed.

## What survives without strong compactness

The [memory-force estimate](AST-PATTERN.md#4-why-the-quadratic-stress-has-no-hidden-hot-term)
before the cold-compactness step still gives vanishing elastic distortion
in local spacetime L¹ and `min(χ,1) W→0` there. The intrinsic strain
equation uses bounded s, not convergence of s: the factor
`s^(1/3) X_b γ^(−1/2)` is bounded by the strain and boost bounds.
Thus the [entire velocity argument](AST-PATTERN.md#5-entire-mechanics-and-the-return-to-slices)
still gives `u→(1,0)` locally in `C¹`. Heat contributes vanishing
local energy and stress. These conclusions use the reciprocal evolution
and the full energy budget; they do not follow from dispersion alone.

Write `ρ=sΓ`, `w=u_sp/Γ`. The weak limits of ρ and `ρ²` are static:

    ∂t ρ + div(ρ w) = 0,
    ∂t ρ² + div(ρ² w) = −ρ² div w.

The right side and both spatial fluxes vanish locally by bounded ρ
and `C¹` convergence. Pass to weak limits on expanding boxes. Because
`Γ→1`, the limiting mechanical pressure excess and relative energy are

    p(x)=weak lim (ρ²−1)/2 ∈ L²(ℝ³),
    h(x)=weak lim (ρ−1)²/2 ∈ L¹(ℝ³),    h≥0.

The bounds follow from uniform density and the relative energy estimate.
These are **separate** limits: h can include density variance. No product
of weak limits is taken. The mechanical momentum density tends to zero,
and the spatial stress excess tends to `pI`.

Extract the upper lab Maxwell stress as a spacetime measure with
uniformly finite spatial mass per unit time. Write its energy, flux and
spatial stress as `U, j, S`. In particular `U≥0`, `|j|≤U`, `|S|≤C U`
by the optical dominant energy bound and containment of its cone in η.
The η trace defect is bounded in material rest by
`C min(χ,1) W` since the optical spatial stress is weighted by the
inverse of `I+χH` and H is bounded and positive. The trace is invariant
under η boosts. Thus even the unresolved part satisfies

    tr S=U,       ∂t j + div S + ∇p = 0.

The latter is total momentum balance. **Separate Maxwell momentum
conservation was not assumed.** The limiting relative energy is `h+U`.
Enlarge the original ball by a fixed positive allowance in the proof:
testing against cutoffs equal to one there transfers the lower bound
to every fixed time block along z. This uses local uniform convergence
of the tracks and spacetime measure convergence, not slice convergence.

## Moving virial with a sublight margin

In coordinates `x−z(t)` average over `−T<t<0` with a smooth nonnegative
weight `T⁻¹ f(t/T)` supported inside `(-1,0)` of integral one. Choose f
positive on a subinterval. Static h and p vanish under this average on
every bounded moving window: the path goes to infinity in the past and
the spatial tails are integrable for h and square integrable for p.
The averaged field energy therefore retains positive mass on a fixed
ball by the persistent block bound.

Extract weak spatial measure limits of the translated averages of
`U` and `S−j⊗z′`, denoted by A and B respectively. They are finite
on all space by the uniform energy bound. With divergence on the
second index,

    div B=0,        tr B ≥ (1−v_*) A.

Indeed test momentum balance with the moving spatial test function
times the time weight. The derivative of the weight costs `O(1/T)`;
the motion gives precisely the flux subtraction. Lipschitz translations
are allowed by smoothing the path first: the stresses have uniformly
bounded spatial mass per time, so convergence of velocities in time L¹
suffices. The inequality holds before averaging, even if `z′` has no
limit. No factorization of averaged products is needed.

Test `div B=0` against `x` times a smooth radial cutoff at radius R.
The cutoff error is bounded by a constant times the total variation
of B outside R, tending to zero. Hence `∫ tr B=0`. Strictly positive
`1−v_*` forces `A=0`, contradicting the retained mass.

## Scope

This removes the spatial fine-scale condition for this persistence
question, not for [one-time strong energy decay](AST-PATTERN.md).
Long intervals that occupy only a negligible part of the outward
journey need not contain the record windows used here. A null beam
can saturate the trace inequality. Lack of compactness of the velocity
gradient, unbounded material distortion outside the stated hypotheses,
failure of heat escape and a stationary center remain distinct issues.
