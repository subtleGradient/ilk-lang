# AT272 independent audit: cold sets and launch

## Freeze

Audit the [AT272 draft](AMT-CONE-COLD-SET.md) (blob `f4852401c6`).
Rebuild the weak test from [AT271](AMT-CONE-ROTATING.md); reject
loss of a pressure power, an uncontrolled time derivative or dependence
on the test parameter. Check the mean anchor, overlap propagation,
interior traces versus slice representatives, and both launch boundary
terms. Seek counterexamples to stronger readings. Analytic only;
no physical run or admission.

## Verdict · pass under the stated local hypotheses

I use [AT271 §4](AMT-CONE-ROTATING.md#4-the-actual-weak-derivatives)
as input. The alternative is about the symmetric deviation on a
connected open **spacetime** domain. Launch requires an additional
boundary identity. Neither conclusion determines the skew current.

### Test and pressure count

In AT271 (1) integrate the two lower time derivatives by parts.
In AT272 notation the right side has coefficients

    L = −d e − c p,    M = −W,    N = (D−d_s)e + (F−c_s)p.

The adjoint of `Div_X` in coordinate volume is `−X`; no derivative
of the test beyond first order remains. All pairings are continuous
on H¹₀ of an interior box. For fixed δ the reciprocal on `[0,1]`
is Lipschitz, so the cutoff test is admissible by density.

Put `r=e+δ`, `T=χ e_s/r`, `H=χ q Xp/r`. Moving the denominator
derivatives to the left gives exactly `∫(T²+H·AH)` since
`Xe=q² Xp`. The principal cutoff terms pair `2T` with `χ_s`
and `2H` with `A Xχ/q`. The lower denominator terms pair `T,H`
with `χ L/r, χ q M/r` respectively. Thus only one inverse q
occurs in any dual factor: `1/q=1+p`, `(e+p)/r≤2+p`.
These factors are uniformly L² on the box; the remaining cutoff
and N integrals need only L¹. Ellipticity and Young's inequality
bound T and H uniformly. Where χ is one, the coordinate gradient
of `log r` is `(T,qH−bT)`. No `p_s` estimate or uniform q margin
enters. Only the test depends on δ.

### From a loaded patch to traces

On a smaller ball with positive loaded measure choose a fixed
positive-measure subset E where `e≥a>0` by countable exhaustion.
For `f=log r`, `|mean_ball f−mean_E f|≤‖f−mean_ball f‖₂/√|E|`.
Poincaré bounds this and the subset mean is bounded directly.
Fatou on `|f|²` excludes a cold subset of positive volume; a.e.
convergence identifies the weak H¹ limit. Balls reachable from
this ball by finite chains of overlapping interior chart balls
form an open set with open relative complement. Each overlap has
positive volume, so connectedness propagates the anchor. Use a
countable subcover for the global a.e. claim. Disjoint components
could instead carry different constant states.

On a relatively compact smooth graph patch, flatten and take
one-sided H¹ traces. For fixed δ, Lipschitz composition commutes
with this trace (take parallel slices converging in L²). The
uniform trace bound on `log r` therefore bounds
`∫|log(Tr e+δ)|²`; a zero set of positive surface measure would
cost at least its measure times `|log δ|²`. This uses chart area,
even on a null graph. In particular each fixed interior time slice
has positive rest trace a.e. on the loaded branch. Fubini alone
would only give almost every slice. Arbitrary representatives,
isolated points and a boundary slice are outside this argument.

For a first-index conserved current, `∫ρ ψ dx` has derivative
`∫Jⁱ⁰ ∂iψ dx` for spatial test ψ, hence an absolutely continuous
representative locally. For nonnegative ψ it dominates the
continuous pairing with e at every interior time by `ρ≥e` a.e.
and H¹ time continuity into local spatial L². This transfers the
obstruction to a cold lab-energy patch without a pressure trace.

### Launch countertest

For a test Φ supported in the smaller launch cylinder, the
[first-order boundary pairing](AMT-CONE-HOLE.md#2-a-cap-wholly-inside-the-launch-patch)
with `∂νΦ` gives

    ∫_{t>0} S:Hess Φ = −⟨ρ₀,Φ_t(0)⟩ + ⟨div J₀⁰ˢᵖ,Φ(0)⟩,

where the spatial vector has components `J₀⁰ⁱ`, not `J₀ⁱ⁰`.
The two jets vary independently. When both coefficients vanish,
zero extension solves the scalar equation. With axis and pressure
moment through the patch, the added cold past connects via the
cylinder to the original component. Interior double divergence
alone supplies no such boundary data.

For example on a bounded ball, `0<t<1/2`, take the rest axis,
`e=t`, `p=t/(1−t)`, `J⁰ⁱ=x_i/3`, `Jⁱ⁰=−x_i/3`, `Jⁱʲ=p δij`,
`J⁰⁰=t`. Both first-index conservation equations hold: the energy
derivatives cancel and the momentum derivatives vanish. Initial
energy is zero but initial momentum divergence is one. Extending
S by zero produces a unit time delta in its double divergence.
This local example tests only the unrestricted skew-current
hypotheses; it has incoming boundary flux. It shows exactly why
the interior trace theorem cannot be applied directly at launch.
