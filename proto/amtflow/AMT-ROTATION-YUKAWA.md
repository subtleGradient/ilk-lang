# Must a nonzero subgap top mode have a Yukawa tail?

## Freeze AT94

Start with only the [AT89](AMT-ROTATION-LONGITUDINAL.md)
periodic comparison and its one-slice regularity. For a strictly
subgap highest frequency test exponential localization, sufficient
angular expansion and radial regularity for [AT93](AMT-ROTATION-TAIL.md),
and possible vanishing of the entire far amplitude. Check
derivative losses, lower modes and unique continuation. Keep
the threshold separate. No simulation.

## Result · every nonzero periodic return must reach the gap exactly

In the proposed coupled law under [AT88](AMT-ROTATION-RETURN.md)
and [AT89](AMT-ROTATION-LONGITUDINAL.md) hypotheses, a nonzero
periodic return must contain frequency **one** in material
units. In particular its period is an integer multiple of
`2π t_p`. This is a necessary resonance, not a family of
observed periods. The argument below obtains only one spatial
derivative of the asymptotic expansion and replaces the radial
regularity test in AT93 by a weaker open-set argument.

### 1. Decay of all modes below threshold

Suppose the highest positive frequency is `ω<1`, and set
`κ=√(1−ω²)>0`. There are finitely many modes by AT89; no
static component remains. For each frequency ν the four
transformed entries `Y=(√g Z,W/√g)` solve

    (−Δ+κ_ν²)Y=M_ν(x)Y,        κ_ν=√(1−ν²)≥κ.

Here Z,W denote that mode's original spatial and temporal
potential. The [AT89 matrix](AMT-ROTATION-LONGITUDINAL.md#2-above-gap-test-and-endpoints)
is bounded and tends uniformly to zero. Indeed on the chosen
slice the physical entries `X=(r,d,b,p)` go uniformly to zero
by L² and bounded first derivatives. Their gradients go to
zero by Taylor's inequality and the uniform Hessian bound.
Thus even `∇²g` tends to zero, since `g=1−a|X|²`.

For every `0<μ<κ_ν`, `exp(μR)Y` is square integrable,
`R=|x|`. Test the equation with `h² Y` taking real parts,
`h=exp(μ min(R,L))`. Integration by parts gives

    ∫ |∇(hY)|² + ∫ (κ_ν²−|∇log h|²)|hY|²
       = Re ∫ h² Y* M_ν Y.

This uses bounded Lipschitz weights for each L and global H²
from AT89. Absorb the exterior where the matrix norm is less
than half the positive gap `κ_ν²−μ²`; the fixed interior cost
is uniform in L. Pass to the limit. Interior Laplacian estimates
on nested unit balls now give `|Y|+|∇Y|=O(exp(−μR))`:
use H² from L², then boundedness by Sobolev, then W²,⁴
from the bounded right side and embed into C¹.

This also controls Z,W and first derivatives since g is regular.
Recover the original entries by curl, `p=−w/g` and
`d=(r_t−∇w)/g`. Summing the finite modes gives X uniformly
`O(exp(−μR))` for every `μ<κ`. On the one specified slice
Taylor's inequality on short segments then gives
`|∇X|=O(exp(−μR/2))` (use length `exp(−μR/2)`).
Consequently `M_ν=O(exp(−μR))` including its Hessian terms,
and `g−1,∇g` decay exponentially. No bounded third derivatives
or uniform estimates in the period are assumed.

### 2. The top angular amplitude and the needed orders

For the top mode write `f=M_ω Y`. It decays at every rate
less than `2κ`. The whole-space inverse of `−Δ+κ²` on L²
is convolution with `K(x)=exp(−κR)/(4πR)`. Hence the leading
amplitude of Y after dividing by `u=exp(−κR)/R` is

    A₄(n)=(1/4π)∫ exp(κ n·y) f(y) dy.

It is real analytic in direction n by exponential integrability.
The expansion through `R⁻²` and its **first Cartesian derivatives**
are the free expansion in [AT93](AMT-ROTATION-TAIL.md#1-the-scalar-has-no-leading-amplitude)
with errors `O(u R⁻³)` before dividing by u. Here is a way
to see why the free coefficient recurrence holds even without
differentiating f. At fixed y expand

    K(Rn−y)/u = exp[κ(R−|Rn−y|)] R/(4π|Rn−y|)

in `1/R` at zero. For `|y|≤R/2` the Taylor remainder through
second order is bounded by `C R⁻³ (1+|y|)^m exp(κ|y|)`
for some fixed m, also for the first spatial derivative of
the expansion after restoring u and dividing by u. Indeed
the square root `|n−y/R|` stays above 1/2 and rationalizing
the exponent difference removes the apparent pole. Each fixed-y
kernel solves the free equation near infinity, so its analytic
series satisfies the AT93 recurrence termwise. Integrate the
coefficients, including angular derivatives, against f.
On `|y|>R/2` the extra exponential in f absorbs all powers
by the triangle inequality; the singularities `|x−y|⁻¹`
and `|x−y|⁻²` are locally integrable. This proves the claimed
orders. Undoing the g weights changes none of the coefficients.

The leading axis and divergence equations of AT93 therefore
give `A₄=(A,0)` with tangent null A, and the next two scalar
coefficients vanish. In particular `∇W=O(u R⁻³)`. To avoid
any assumption about `∂R g`, suppose the second-order
coefficient of `Z·Z/u²` is nonzero somewhere on `A≠0`
(the first-order coefficient vanishes by the tangent-line
calculation in AT93). On an open connected angular patch
and for **all** sufficiently large R its modulus then gives
`|Z·Z|≥c u²/R²`. The identity on `W≠0` in AT93 forces W
identically zero on this entire exterior patch. The local
AT84 argument then forces `∇g=0` throughout the patch because
`Z·Z≠0` there. Its constant g must equal one by the limit at
infinity, impossible for nonzero Z. Thus the same angular
transport equation holds and [AT93's winding contradiction](AMT-ROTATION-TAIL.md#3-angular-zeros-cannot-supply-the-missing-curvature)
forces `A₄=0`.

### 3. A zero far amplitude improves the decay repeatedly

For clarity the zero coefficient cannot just be interpreted as
a faster polynomial prefactor. Use Fourier convention `exp(−iξ·x)`.
If f decays at rate b greater than κ, its transform is holomorphic
on the complex tube `|Im ξ|<b`. On the complex characteristic
quadric `ξ·ξ=−κ²` in this tube it vanishes identically. Indeed
it vanishes on `iκ S²` by the amplitude integral, and in
holomorphic local coordinates this sphere is a real slice
of full real dimension two in the complex surface (solve for
one nonzero component). The identity theorem extends the zeros
over the connected intersection: for `ξ=p+i q`, `p⊥q`,
`|q|²=κ²+|p|²`; shrink p to zero adjusting the length of q.

Thus `G=hat f/(ξ·ξ+κ²)` extends holomorphically there by
division at a simple zero of the denominator. It is uniformly
L² on shifted real planes in any smaller closed tube: on bounded
real parts by compactness, elsewhere by the bounded numerator
and quadratic denominator in three dimensions. For every
`|η|<b`, inverse transforming `G(ξ+iη)` gives `exp(η·x)Y`
in distributions. This follows by shifting the contour against
compact smooth test functions, whose transforms decay rapidly
on the intervening planes. Plancherel and a finite cover of
directions by caps give `exp(βR)Y∈L²` for every `β<b`.
The local estimates of §1 recover the same pointwise rates.
Since M decays at a fixed positive rate, f now gains that
rate again. Its amplitude remains zero, so iteration gives
every exponential rate for Y and its gradient.

### 4. Faster than all exponentials is impossible here

For a compact smooth test vector v supported off the origin,
write `h=R exp(τR)v`. In `dR dΩ` the conjugated free operator
is the sum of a symmetric and a skew part

    A=−∂R²+(−Δ_S)/R²+κ²−τ²,      B=2τ ∂R.

The cross term is the nonnegative form of
`[A,B]=4τ(−Δ_S)/R³`. Dropping it and using the half-line
Hardy inequality `‖h/R‖₂≤2‖∂R h‖₂` gives in spatial volume

    τ ‖exp(τR) v/R‖₂ ≤ ‖exp(τR)(−Δ+κ²)v‖₂.

Apply this to Y cut off inside radius ε and equal to Y
outside `2ε`, first cutting off at infinity and removing that
cutoff for each τ by §3. Absorb the potential by
`sup R|M_ω|<∞` for large τ. Only the inner commutator remains,
bounded by `C_ε exp(2τε)`. Sending τ to infinity kills Y
outside `2ε`. Arbitrary ε and continuity give zero everywhere,
contradicting the choice of top mode.

This excludes strictly subgap periodic localization, including
the mixed polarization, for this comparison only. At κ zero
neither the initial exponential estimate nor the Yukawa
transport applies. Frequency and spatial sections refer to
the same inertial bath; the resonance is not a coordinate
frequency imposed on other observers. Analytic deduction
after `8aba0a4`.
