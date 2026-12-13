# Does a supported rest slice close the temporal loophole?

## Independent audit freeze · AT63

Audit the [AT63 draft](AMT-DIRECTION-STILL.md) (blob `66ebcdc`).
Reject the construction if the nonlinear effort change leaves a principal
material derivative unclosed, loses a constraint, or requires extra power.
Check whether replay fixes perturbations, whether the prepared exterior
retains the [AT62](AMT-DIRECTION-LONG.md) coefficient and budget, and
whether arbitrary temporal Clebsch rates or a jump in acceleration can
alter the spatial test. Distinguish point rest, supported patch, right
release and smooth free history. Analytic falsifier only; no campaign.

## Verdict · passes for prescribed spatial force

The frozen blob landed in `4b98b1d`. A single simultaneous rest **patch**
closes the temporal loophole for this class of histories. Rest at one
event would not. The contradiction needs neither a freely moving receiver
nor an interval of free motion after preparation.

### Nonlinear efforts and constraints

At fixed material state z, write the electric Legendre transform as
`ℋ=d·E−ℒ(E,b,z)` with `ℒ_E=d`. Implicit electric variations cancel,
so `ℋ_X=(E,−ℒ_b)` for `X=(d,b)`. In fact Y is the X gradient of
`ℋ−d·(v×b)`. Its Hessian S is symmetric and positive near the cold
identity. For either flux f, expanding the added curl gives

    −curl(v×f)+P_v f = (v·∇)f−v div f.

Thus undoing the effort change yields the lab curl row **minus**
`v div f` on its right. The defect `g=div f` obeys `∂t g+div(vg)=0`.
Both constraints persist. Differentiating Y gives `S D₀X+Y_z D₀z`,
not an extra `(D₀S)X` term. Velocity derivatives and label gradients
and their rates are known from the smooth flow. The unknown shape
and entropy rates use algebraic efforts divided by the proper clock
factor to obtain bath transport rates. Substitution therefore leaves
time block `diag(S⁻¹,I)` and paired curl blocks symmetric because
each cross matrix is skew. This checks the nonlinear extension of
[AT51](AMT-REFERENCE-PREPARE.md). Finite propagation here requires
bounded speeds, not the cone inequality being tested.

### What the forcing buys

With the corrected conjugates, [AT45's work identity](AMT-ENTROPY-EXCHANGE.md)
gives `u·div T=0`. Hence for `F=div T`, `F⁰=v·F_sp`, and integrating
the cold-subtracted energy gives exactly the space-time integral of
that power. Compact support on a finite slab removes the outer flux.
Zero receiver power permits momentum exchange and energy inflow
through its boundary. The force can extend beyond the launch ball
and beyond the end of the prescribed motion.

Tabulate `F_sp(t,x)` on this solution. In replay its variation is
zero and `δF⁰=δv·F_sp` is lower order. The compatible solution is
therefore realized by [full-system uniqueness](AMT-DIRECTION-LOCAL.md#4-compatibility-and-actual-local-solutions)
with the original principal test. Recomputing the force to enforce
`δv=0` would invalidate this step.

### Coefficient and cost at one time

The first displacement is `grad X_L`. The commutator in the source
uses `[D(P+aP_s),a D P_s]=a[D P,D P_s]`; the two density factors
already cost two powers of ε. Higher motion variations cannot enter
degree four. The new gauge derivative is cubic in K and hence starts
at degree twelve. Outside the launch ball the label flow is identity;
the material rate linearization has no field input, so induction on
degree through four gives zero shape and entropy deviations there.
At each fixed L, smooth symmetric energy estimates on the finite slab
bound the error of the fourth-order expansion by `O_L(|ε|⁵)` from
its residual of that order, in a Sobolev norm controlling point values.

Use the [AT62 separated magnetic witness](AMT-DIRECTION-LONG-REVIEW.md#2-separate-before-taking-limits)
at one late s and `Φ=χ b₀(s)` on a nonzero ball. Put `I=∫χ|b₀|²>0`
and `J=∫|curl_y Φ|>0` (a compact gradient pairs to zero).
For large L, `|∫Φ·b_a|≥I/2`. The constrained optical estimate gives
`1−q≤1−q²≤C(|K|²+|n−1|²+|log B|²)` there. Thus the instantaneous
rotational charge bounds the limiting peak of `|r|/(|ε|⁴ a)` by
`C₀` independent of L, taking ε to zero at fixed `a=τ/L>0`.

For inclusion i of the patch, `i*R=λ d_space β+λ(u·∂β)i*u♭`.
At an isolated rest event the derivative of the second term can
still contain `λ(u·∂β)i*du♭`. On the patch `i*u♭` vanishes identically,
so its tangential derivative vanishes too. Pullback commutes with d;
no estimate of a temporal rate is involved. With AT62's fixed slot
conversion, spatial integration by parts now requires the limiting
peak to be at least `L|γ|I/(2J)`. Choose finite L making this exceed
`C₀`, then take small amplitude. No uniform nonlinear lifespan or
smooth dependence of the lift on amplitude is necessary.

### Release

The label closure and Gauss data are tangential and survive removal
of the source. The same regular state launches a local unforced right
solution of the proposed evolution, with no impulse needed. A jump in
normal derivatives affects neither the pullback nor the frozen symbol.
This tests admission **on** the release slice. It proves neither a
smooth prior switch-off nor persistence of the rest patch at positive
free time. A restriction to launch-only forcing would require a new
accessibility argument.
