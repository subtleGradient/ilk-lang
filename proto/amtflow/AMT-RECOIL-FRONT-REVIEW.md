# Independent audit of the recoil front

## Analytic freeze · AT149 at `8c8f201`

Audit [AT149](AMT-RECOIL-FRONT.md) in the inertial bath, light speed
one, for smooth compact coefficient histories. Exact identities and
inequalities only. This tests a necessary support condition under
[relativistic admission](../../.tasks/task-shatter-relativity.md#independent-relativistic-admission-before-physical-runs);
no solver, evolution proposal or physical admission.

* Reconstruct the double divergence from [AT148](AMT-RECOIL-CRITICAL.md).
  Reject a mixed sign or factor error for either orientation or slope.
  Probe longitudinal fields, cancellation and the critical slope.
* Check cap curvature, magnetic recovery and every boundary pairing
  without assuming empty time collars. Flag any extra endpoint data.
* Derive both branches, including empty slices and limiting slopes.
  Test forward and backward implications separately, then compare with
  free Maxwell support with and without a load margin. Reject any step
  requiring reversibility of the load or identifying an edge with a
  local characteristic.

## Verdict

**Pass for the edge theorem and Maxwell comparison.** The endpoint
condition is sufficient and can be weakened for `h≥1`. Qualify the
inward-wave illustration: a lone positive incoming shell solves the
scalar wave equation but misses a conserved integral of
[AT5](AMT-HYPER-PULSE.md#corrected-balance). A paired example below
passes both reduced balances. Neither example supplies a physical law.

### Mixed term and allowed slopes

Divide the AT5 scalar equation by `1+h`. Its entries are `βD−Z`
and `(D+Z)I`, with `β=(1−h)/(1+h)`. From the
[curl convention](AMT-RECOIL-SLAB.md#1-an-auxiliary-tensor-with-the-same-double-divergence),
`W_t=σ div(e×b)` and `m_t=(curl b)×b+(curl e)×e` for
`m=−σ e×b`. The latter cancels the divergence of the Maxwell
spatial stress by solenoidality. Thus adding this stress gives

    H_tt + 2 div m_t + ∂i∂j Pij = 0,
    H=βD+|e|²,   P=(D+|b|²)I−e⊗e−b⊗b.

For unit n write `u=n·e`, `q=n×e`, `p=b−(n·b)n`. Then

    s²H−2s n·m+n·Pn
      = (1+βs²)D−u²+s²|e|²+|p|²+2σs p·q
      = (1+βs²)D+(s²−1)u²+|p+σs q|² = N.

For `n=ẑ, e=x̂, b=−σs ŷ` the magnetic square cancels for either
signed s; reversing just b gives `4s²`. Parallel b drops out.
For `s²≤1`, `u²≤aD` gives the affine lower coefficient
`(1−s²)(1−a)+s²(1+β)`; for `s²≥1` discard the nonnegative
longitudinal term. Thus for `|s|≤v`, AT149's δ works even if
`v<1`. At `β<0`, pure D already gives zero at `|s|=1/√(−β)=c_*`
and a negative contraction beyond. Use strictly smaller v in the test.

### Boundary signs and the cap

Take `ψ=(n·x−g(t))₊^k` with a cutoff equal to one near the common
ball. Integrating the mixed term first in space gives exactly

    0 = ∫∫ (H ψ_tt + 2m·∇ψ_t + P:∇²ψ) dx dt
        + [∫ (H_t ψ − H ψ_t − 2m·∇ψ) dx]₀¹,

where the bracket means final minus initial. Strict endpoint gaps
kill H and m on the test support there, leaving `H_t ψ=βD_t ψ`.
This vanishes under AT149's hypotheses. Even for one-sided smooth
nonnegative D, its rate at a zero is nonnegative initially and
nonpositive finally. Thus the bracket is **nonnegative for β≤0**,
which suffices. For β positive one can apply the all-speed argument
on interior subslabs and extend vanishing by continuity.

For `f=n·x−g>0` the bulk integrand is
`k f^(k−2)((k−1)N−f g″H)` with `s=g′`. Choose integer `k≥3`
with `(k−1)δ>(1+a) sup f₊ sup |g″|` on the ball. The test is C²
at zero. Both D and the square must vanish in the cap, hence e and
p vanish. There `div b=∂n(n·b)=0`; the outward ray stays in the
cap to vacuum. This removes the parallel component without assuming
magnetic coercivity or time collars.

### Which branch survives?

The slope constraint requires g above both lines descending **away**
from their respective endpoints. Their maximum is convex and
v-Lipschitz; averaging symmetrically on the extended lines' maximum
and lifting slightly gives strict smooth majorants. Choose k anew
before each limit. Replacing empty endpoints by finite upper bounds
then sending those bounds to `−∞` gives, for `l<t<r`,

    R(t) ≤ max(R(l)−v(t−l), R(r)−v(r−t)).

Take `v↑c_*` for `h>1`; otherwise `v→∞` empties every interior
slice. For finite `R(t)` in the supercritical case:

* Forward `R(r)≤R(t)+(r−t)` eliminates the right branch, forcing
  `R(t)≤R(l)−c_*(t−l)`.
* Backward `R(l)≤R(t)+(t−l)` eliminates the left branch, forcing
  `R(r)≥R(t)+c_*(r−t)`.

Together they contradict occupancy. These comparisons need bounds
from intermediate slices. The retreat bound extends to the final
slice because every occupied point persists nearby by continuity.
Using `−n` tests the opposite spatial face separately.

For the free pair let M denote its union edge. Both wave velocities
are curls of slice data, so wave domain of dependence works both ways
from that same support. A nonzero pair stays nonzero by conserved W.
Since `M≤R`, forward containment gives

    M(l)−(t−l) ≤ M(t) ≤ R(t) ≤ R(l)−c_*(t−l).

This proves the claimed margin deadline, including immediate
contradiction at zero margin, without evolving the load backward.

### Control for the inward-wave illustration

With zero first skew, write `c=c_*`, `r=|x|`. A single incoming
`D=F(r+ct)/r` for a positive annular bump before focus has
`d∫D dx/dt=−4πc∫F`, incompatible with conserved `∫(1−h)D`.
Instead choose nonnegative smooth bumps F on `[A,B]` and G on
`[C,E]`, positive inside, with equal integrals and `0<C<E<A<B`.
For `0≤2ct<A−E` use

    rD=F(r+ct)+G(r−ct).

The field is zero near the origin, solves the radial wave equation
and conserves the integral by cancellation. To verify the
[first balances](AMT-RECOIL-CRITICAL.md#3-a-rejected-control-above-the-threshold)
set `H₀=(1−h)D`, `P₀=(1+h)D`, and take the antisymmetric second
skew with only time-space components

    A₂⁰ⁱ = (x_i/r) r⁻² ∫₀ʳ ρ² ∂t H₀(t,ρ) dρ.

It vanishes near zero and outside by conservation. Its divergence
is `∂t H₀`; differentiating and using `∂tt H₀=−ΔP₀` gives
`∂t A₂⁰ⁱ=−∂i P₀`. Every outer edge retreats as `B−ct`, yet
the incoming inner face `A−ct` enters the empty gap faster than
light from the D support. This distinguishes directional containment
from local propagation of the tested entries; the second skew can
occupy that gap and is not counted in R.
