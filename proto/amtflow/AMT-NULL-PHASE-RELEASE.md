# Can simultaneous rate data excite a freely generated sonic amplifier?

## Freeze AT202

Start all clocks coincident with zero gradients and
zero skew. Use compact χ and σ rate disturbances on
that same slice only. Test exact separation of the
exceptional χ waves, projection of the freely arriving
seed, causal isolation from the opposite pulse, finite
transverse preparation and measurable gain as in
[AT201](AMT-NULL-PHASE-PULSE-SEED.md). Track any price in
distance, frequency, preparation energy or amplitude.
No later forcing or prescribed carrier. Analytic only.

## Result · one simultaneous release gives arbitrarily large finite gain

In this comparison the χ pulse can form by itself
from zero spatial gradients, with the σ seed already
present. Both initial rate profiles can be fixed in
the longitudinal direction. Increasing the transverse
preparation radius and reducing the seed as needed
gives arbitrarily large **finite magnetic gain** on
one departing sound pulse. The other pulse is not
removed from the equations. It is causally connected;
the argument below bounds its contribution instead.

### 1. Build the exact unseeded history

Let `c=1/√3` and use the [AT193 law](AMT-NULL-PHASE.md)
at fixed `0<a≤1/4`, `κ≠0`. Start the planar problem
with every clock zero at t zero, all rates one except

    χ_t=1+e H(x)+b J(x),

where H is smooth compact, nonzero with integral zero,
and J smooth compact of integral one. For this stage
the skew stays zero since φ and σ coincide. At a
fixed time t₀ large compared with the fixed support
diameter divided by c, the small-data χ solution has
separated exactly into two traveling waves. Indeed
the [exceptional invariants](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
start compact, move in opposite directions at speeds
of magnitude at least `c/2` by smooth dependence on
the fixed interval, and after separation move at
exactly ±c since each speed depends only on the absent
opposite invariant. The middle gradients and rate
are therefore those of rest. Place the initial support
around zero so the origin is in that middle region.

The middle value of `χ−t` is a smooth function of e,b
whose linear term is `b/(2c)` by the one-dimensional
wave formula. Thus there is `b=b(e)=O(e²)` making
the middle value zero exactly. Fix sufficiently small
nonzero e. For `t≥t₀` write

    χ=t+X_R(x−ct)+X_L(x+ct)

with disjoint compact profiles. The right profile has
linear term `e ∫_s^∞ H(u)du/(2c)` at argument s,
so `F_R=f(X_R)` is nonzero. Both profiles and their
derivatives are small, and
`m_R=F_R′, m_L=(f(X_L))′` have total L¹ norm `O(|e|)`.
The exact tilt and domain restrictions of [AT200](AMT-NULL-PHASE-PULSE.md)
hold. This adjustment produces equal exterior phases;
it does not prescribe a growing wavelength.

### 2. A large projection from the initial rate alone

At release also take `σ_t=1+δ F(x)G(y,z)` with fixed
smooth nonnegative compact bumps. All other initial
entries are unchanged. Work with the first variation
in δ, using [AT201's transverse sample](AMT-NULL-PHASE-PULSE-SEED.md#1-the-adjoint-detects-a-rate-perturbation)
at small positive k. Throughout the unseeded history
the coefficient is `m=∂x f(χ−t)`: the time derivative
wedges with the aligned dt. In laboratory coordinates
the coupled equations are two forced Klein–Gordon
equations with speeds 1,c, spatial operator `−∂x²+k²`
times speed squared, and forcings `√2 k m U` and
`√2 k m A/3`. The initial A and both displacements
vanish; `U_t=i F Ĝ(0,k)/√2`.

Take the right-pulse adjoint h of AT201. Its small-k
normalization can be made explicit. Reflection `s↦−s`
changes the adjoint pencil to the forward pencil
with `m_R(−s)`, whose primitive is `−F_R(−s)`.
The adjoint exists at the same λ by index zero.
The nonconstant inverse in [AT200 §1](AMT-NULL-PHASE-PULSE.md#1-resolve-the-singular-constant-component)
therefore normalizes `h_A=1+O(√k)` on the right
profile interval. The opposite one-sided inverse gives

    h_U(s)=√2 k/(6cλ) ∫_{u<s} exp[−(k²+3λ²)(s−u)/(6cλ)]
                                      m_R(u) h_A(u) du.

On any fixed bounded interval,
`√k h_U→√2 F_R/(6c r₀)` in C¹ with error `O(√k)`
by AT200's rate expansion and differentiation of this
integral. Here `r₀>0` is its right-pulse coefficient.
To the left of the right profile `h_U=0` exactly.
Outside that profile the adjoint A tails are the
reflected exponential tails of AT200, hence on the
left pulse for `t≥t₀`

    |h_A(x−ct)| ≤ C exp(−d k(t−t₀))

with e-independent exponent `d=c/√D`, `D=1−c²`,
for sufficiently small k at fixed e. This uses
separation speed `2c` and decay exponent at least
`k/(2√D)`. On fixed intervals h_A and its derivative
are bounded, by its equation and the exterior tail.

Use `L=∫ hᵀ[M u_t+(λ M+B)u] ds` as in AT201,
where t differentiation here holds `s=x−ct` fixed.
At t₀, on the fixed support of the sampled solution,
the small-k limit of U is the free k-zero sound wave
with initial velocity `V=i F Ĝ(0,0)/√2`. Errors in
the field and first derivatives are `O(k)` on this
fixed window by smooth dependence of the linear system.
In the moving chart this free wave is
`∫_s^(s+2ct) V(u)du/(2c)`. Applying `∂t−2c∂s`
gives exactly V(s). Thus

    √k L(t₀) = [√2/(2c r₀)] ∫ F_R(s) V(s) ds + O(√k).

Choose F supported where the leading primitive of H
has one strict sign, and G of positive integral. This
gives a nonzero coefficient without an imposed carrier
or a second launch. The common clock variation is
free and drops out of this projection.

### 3. Pay for the second pulse over the entire future

It would be incorrect to isolate the right pulse by
assuming sound is the fastest signal. Instead the
exact derivative for `t≥t₀` is

    L′−λ L=√2 k ∫ h_A(x−ct) m_L(x+ct) U(t,x) dx,

because the other possible product contains `h_U=0`
on the left. To bound U use the retarded one-dimensional
kernel for speed b equal to 1 or c:

    1_{|x|<bt} J₀(k √(b²t²−x²))/(2b).

This is the velocity propagator (substitution of the
Bessel equation inside the cone and the wavefront jump
give the delta velocity). Its absolute value is at
most `1/(2b)` by the angular integral for J₀. Hence
with `N(t)=sup_x (|A|+|U|)` the Duhamel bound is

    N(t) ≤ C_seed + C₁ k ∫₀ᵗ ‖m(s)‖₁ N(s) ds,
    C₁=√2 [1/2+1/(6c)].

The coefficient's spatial L¹ norm is uniformly `O(|e|)`
also before t₀ by compact support and smooth dependence.
Choose e small enough that `C₁ sup ‖m‖₁<d/2` before
choosing k. Then `N(t)≤C_seed exp(d k t/2)`. The
absolute integral of the projection error multiplied
by `exp(−λ(t−t₀))` is bounded over all future times
by `C k ∫₀^∞ exp(−d k t/2) dt=O(1)` uniformly as k
decreases. This cannot cancel the `k^(−1/2)` initial
projection. For one sufficiently small fixed k,

    |L(t)|≥½ |L(t₀)| exp(λ(t−t₀)),       t≥t₀.

### 4. From the projection to a finite compact experiment

The [AT201 energy argument](AMT-NULL-PHASE-PULSE-SEED.md#2-a-lower-bound-inside-the-pump)
applied with both profiles measures the peak of
`|(b₁)_x|` on **their union** for `t₀≤t≤T`.
Indeed the sampled initial norms at t₀ are bounded,
`‖m(t)‖₂` is uniformly bounded, and the forcing of U
is controlled by the transverse support area times
that peak. The same two integrations give a lower
bound `C₂ exp(λ(T−t₀))/(1+T)⁴−C₃/(1+T)³`, with
positive constants at fixed k. This guarantees gain
on at least one pulse; the projection alone does not
specify which magnetic peak dominates.

For the unseeded transverse taper multiply the initial
χ rate deviation by a smooth disk cutoff at radius R.
Use as approximate history the exact planar family
with that multiplier frozen on each transverse line,
including its **own** middle offset. For each fixed T
the family is smooth uniformly in the multiplier in
`[0,1]` by the same separation construction; it need
not have zero middle offset on taper lines. Deviations
are confined longitudinally to a fixed T-dependent
interval. The transverse derivatives cost `O_T(1/R)`
and their divergence or quadratic contribution costs
`O_T(1/R²)`. Thus the H^m residual is `O_T(1/R)`
as in [AT201 §3](AMT-NULL-PHASE-PULSE-SEED.md#3-the-transverse-cutoff-can-live-long-enough).
The same energy and overlap argument gives smooth
global-in-space compact data through T for R sufficiently
large and greater than the seed radius plus `2T`.
The exact field error from the linear response times
δ is at most `C_T δ²`. Initial nonlinear Gauss holds
since all spatial gradients vanish.

First choose T for twice any prescribed gain, then R,
then |δ| small enough to keep half the linear signal.
The preparation work grows as `e² R²` for fixed
longitudinal profiles. No initial separation increasing
with T, additional pulse timing or increasing seed
frequency is required. This is a constructed one-shot
rate release in the extra-clock comparison, not a
random discovery or proof of a lasting particle.
The measurement and signal bounds use the exterior
bath carried under joint boosts. Analytic deduction
after `801b844`.
