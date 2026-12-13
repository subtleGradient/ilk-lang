# Does orbital control imply a persistent moving energy peak?

## Freeze CT3

For [CT2](AST-CUBIC-TRAVEL.md) with its weaker regularity assumptions,
test actual concentration and displacement, not just distance to an
orbit. Predict a fixed-radius positive scalar-energy core on all slices
and uniform long-interval drift close to the reference velocity as
initial error tends to zero. No finite first moment, prescribed center
or integrable absolute scalar work. Use the full excess current.
Separately test global decay of mechanical excitation using the
low-frequency step of [the small-release proof](AST-CUBIC-SCATTER.md)
without assuming linear scalar scattering near a bound cycle.
Conditional analytic result only.

## CT3 result · a track, not only separate good snapshots

For any fixed binding charge q, fixed velocity vector V with `|V|<1`
and requested speed error `η>0`, there is a fixed radius and a
sufficiently small CT2 initial error such that a continuously tracked
ball retains a positive fraction of the scalar energy on **every**
slice. Its center speed differs from V by less than η almost everywhere.
The statement is uniform in the length of the interval on which the
CT2 assumptions hold. The radius and error threshold may depend on η.
There is no assertion of a unique microscopic peak or convergence
to a particular orbit.

### 1. Use a genuinely conserved local current

Let `ρ=ρ_f+ρ_m` be scalar energy plus relative material energy,
`J=J_f+J_m` their flux. Subtract the [rest and label current](SC1-RECURRENCE.md#4-lab-budgets-without-assuming-label-compensation)
in the fixed η bath frame. Use `∂tρ+div J=0`, not separate scalar
conservation. The total `B=∫ρ` is constant. On the small material
branch the pointwise coercivity in [the bounded law](AST-CHARGE-COST.md)
gives `ρ_m≥0`. Moreover

    |J_f|≤ρ_f,        |J_m|≤C ρ_m.

The first is Cauchy–Schwarz and positive V potential. For the second,
the rest-subtracted material flux is momentum density minus `(m+1)nv`,
where `n=sΓ` and v is material velocity. The two linear terms cancel.
The remainder is bounded by a constant times
`|v|(|δ|+|v|+|Z|+χ)` by the boosted stress formula, including the
bounded `sH_s` correction. This is controlled by the local quadratic
mechanical terms and heat. C is a flux estimate, not a physical signal
speed. The scalar momentum integral equals `∫J_f` by symmetry.

Write `E_*=Γ_V I(q)>0`, `P_*=V E_*`. Every exact member of the
moving minimizing set has those same integrals by [the boost audit](AST-CHARGE-REVIEW.md).
The set is compact modulo translations in lab energy space by
[CT2](AST-CUBIC-TRAVEL.md). Close data therefore have close scalar
densities and fluxes in L¹: use Cauchy–Schwarz for quadratic terms
and the H¹ embeddings for the potential through degree six. In
particular for any sufficiently small θ positive one can choose
R finite and then the CT2 initial error small enough that uniformly
in time

    |B−E_*| + |∫J−P_*| ≤ θ E_*,
    ∫outside B_R(y) ρ ≤ θ B,        ∫ρ_m ≤ θ B

for some y on each slice. These y need not be continuous or measurable.
This uses the actual energy-space compactness, not merely bounded norm.

### 2. A center from energy alone

Choose a smooth radial convex function Φ on three-space equal to
`|z|²/2` through radius `4R`, with radial second derivative decreasing
smoothly from one to zero between `4R` and `5R`, zero thereafter.
Then `|∇Φ|≤5R` and `0≤D²Φ≤I`. Define X by minimizing over x

    ∫ [Φ(x−z)−Φ(−z)] ρ(t,z) dz.

The subtraction makes this finite without any first moment. This is
a proof observable on the full density, not a modification of stress,
state or propagation. At y the derivative has norm at most
`(1+5θ)RB`. Throughout `|x−y|≤2R` the Hessian is at least
`(1−θ)B I` because the entire good ball lies in the quadratic part.
For `θ<1/7` the outward derivative on that boundary is positive.
Convexity gives a unique minimizer inside, independent of the choice
of y. Thus `B_{3R}(X)` contains at least `(1−2θ)B` scalar energy.

Differentiate the zero-gradient condition using the full conservation
equation. With `D=D²Φ(X−z)` the exact identity is

    (∫D ρ) X′ = ∫D J.

Bounded derivatives allow spatial cutoffs to be removed by finite
energy and the flux bound. For smooth localized solutions the implicit
function theorem gives the derivative; equivalently bounded flux and
the uniform Hessian lower bound give a locally Lipschitz path and the
identity almost everywhere. Since D is the identity on the good ball,

    |X′−V| ≤ [ |∫J−BV| + (max(1,C)+|V|) θB ] / [(1−θ)B].

This tends to zero with θ. Select θ before fixing the radius and
initial error. In particular the speed can be made strictly sublight,
and for nonzero V one can demand strictly positive progress along V.
Integrating gives `|X(t)−X(s)−V(t−s)|≤η|t−s|` on every subinterval.
This is a macroscopic center of energy in the bath frame. It does
not identify the same material parcels, fix the internal phase or
imply that every pointwise maximum travels smoothly.

### 3. If the regular interval lasts forever

Assume now all CT2 hypotheses persist for positive time. The
[low-frequency mechanical argument](AST-CUBIC-SCATTER.md#why-the-mechanical-conclusion-is-global)
uses no scalar scattering until its last energy-limit step. Indeed
`∫d²<∞`, the flux and memory remainders are in `L²_t L²_x`, and
the scalar force in `L²_t L^{6/5}_x` by bounded scalar energy and
the same compensation estimates. Restarting the projected damped
system at late times gives `‖P_low X_m‖₂→0` for the material triple
`X_m=(n−1,j,Z)` of CT2. Here `P_low` projects to `|k|≤1`; the
remaining squared norm is bounded by `2d²`.

Replace the scattering step as follows. Let `h=∫nχ` and
`L=∫ρ_m−h`. Then `L≍‖X_m‖₂²` by the same coercivity after removing
heat, and L is uniformly Lipschitz in time:

    |L′| ≤ ‖U_t‖₂ ‖H_U‖₂ + ∫R_loss ≤ constant.

The first product is bounded by the energy and uniform density
control; the second by the spatial integral of squared shear plus
fourth powers of velocity. No absolute time integrability is needed.
If L repeatedly exceeded a fixed positive value, it would remain
positive on disjoint intervals of fixed duration. Once the low part
is small this would contradict `∫d²<∞`. Thus

    ‖X_m‖₂ → 0,       E_scalar → B−lim h.

Heat increases in integrated label measure and is bounded. Field
momentum and charge converge by CT2. Uniform Lipschitz control also
turns decay of the mechanical L² norms into uniform amplitude decay.
The scalar energy remains concentrated up to the specified small
error; no convergence to a single soliton or radiation partition is
proved. This argument concerns an initially near-minimizing cycle,
not its creation from the bath. Analytic deduction after `f41155e`.
