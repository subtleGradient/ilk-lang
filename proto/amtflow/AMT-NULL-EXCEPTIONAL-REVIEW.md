# AT179 independent review: what prevents planar breaking?

## Freeze

Review [AT179](AMT-NULL-EXCEPTIONAL.md), working blob
`47e6b116b5869fef2aff9a65b8062f61293c3ab3` over `512548f`.
Analytic only, exact inequalities. Reject if either acoustic eigenvector
changes its own speed, if matching leaves freedom or changes cold stress
or sound, if an allowed mixed variation defeats the block or full cone
estimate, or if the weak planar data lack signed emission, finite separation
or a smooth exact continuation. Use the old pressure and the tighter
frozen-axis cone as negative controls. Compare jointly transformed states
and apparatus. This OURS action test cannot supply missing material
channels or grant [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict: passes for weak planar data

The change removes self-steepening while retaining the signed sound
signal. Two independent checks are especially useful: differentiate the
principal polynomial directly, then substitute a translating profile
into the **nonlinear current**. Neither requires extrapolating an
amplitude expansion to infinite time.

### Both roots and normalization

Outside overlap write `τ=φ_t`, `χ=φ_x`, `Y=τ²−χ²`. The current is
`2P′(τ,−χ)`. Compatibility `χ_t=τ_x` fixes a right eigenvector
`r=(−λ,1)`. With `S=τλ+χ` the current equation gives

    D=P′(λ²−1)+2P″ S²=0.
    ∂ᵣD|λ fixed = 6P″ S(1−λ²)−4P‴ S³
                = 4S³ [3(P″)²/P′−P‴]   on D=0.

The roots are simple (discriminant `4P′(P′+2YP″)>0`), and `S=0`
would require a light root orthogonal to a timelike gradient. Thus
`∂ᵣλ=0` for either sign iff `(P′⁻²)″=0`, where the quantity differentiated
twice is `1/(P′)²`. The old quadratic pressure fails at rest. The
constant affine branch gives luminal sound; strict subluminality forces
negative slope. Matching `P′,P″` gives value 4 and slope −8 at one,
so positivity and the pressure offset fix

    d=√(3−2Y),    P=3/4−d/2,    n=√Y/d,    c²=d²/3,
    energy=2YP′−P=3/(2d)−3/4.

At one, `(P,n,energy,c²)=(1/4,1,3/4,1/3)` and `P‴=3/2`.
Energy and current diverge at the upper endpoint even though pressure
stays finite. Uniqueness is on the matched connected interval only.

### Full variations, including axis motion

Use [AT175 notation](AMT-NULL-CLOCK.md#2-keep-the-moving-axis-hessian).
The reciprocal term still contributes `C W″` and the positive square:
only the scalar block changes, to `3ρ²/d³−|g|²/d`. In the specified
rest tetrad `1/d>0.9`. The time block is positive since `z=h=0`.
For the spatial block, `|z|≤√2|g|` and
`|δX+X δW/t|≤(√(2W)|h|+2W²|z|)/t`. Squaring with factor `2/t`
costs at most `0.61|h|²+0.001|g|²`. Including axis curvature costs
at most another `(2|h|²+1.5|g|²)/225` by Young's inequality.
Both fit strictly inside `13|h|²/15+0.9|g|²`. This gives the local
positive Legendre symmetrizer, with cold Maxwell and acoustic blocks
decoupled and reduction constraints stationary.

For either sign `|v|>q`, put `m=√(256/255)`. Then `|h|≤m|e|`,
`|g|≤m|ρ|`, `e·h=0`. The field diagonal for `e≠0` strictly exceeds
`C|e|²` since `A>C`, `At²≤1` and `q²=1−Ct²`. The clock gives at
least `0.9(5/2−m²)ρ²`. The two adverse axis coefficients inside
`C W″` are bounded by

    4√(2W(1+m²)) m/s < 3,      4W m/Y < 0.51

on `|e||ρ|` and `ρ²` respectively. The remaining stress term is
nonnegative. Absorbing the cross term leaves at least
`(1.34−5.01/225)ρ²+C|e|²/2`, with strict field margin even at
`C=0` for `e≠0`. No nonzero principal amplitude can have zero form
there. All normals are covered, so symmetric energy flux bounds the
ray cone too. This is a local state-domain bound in the moving rest
tetrad. The [tighter-cone counterexample](AMT-NULL-CLOCK.md#4-a-mixed-characteristic-outside-the-original-cone)
survives verbatim: at one the entire Hessian agrees, including the
nonzero off-diagonal on the gauge null probe. Likewise `s j_sp`
still supplies `−2C E×b` to the rest energy flux; changing the
isotropic pressure does not remove the reciprocal momentum exchange.

### Emission and exact continuation

For [AT177 data](AMT-NULL-SOUND.md), the rest current linearizes to
`(1+3a,−g)` through first order in the clock perturbation. The first
extra flux is `−8ε⁶ f₊²h₋²(h₋²−f₊²)` with no temporal counterpart
at uniform clock. Field corrections start at cubic order, denominator
corrections at second, and pure clock nonlinearities at order twelve.
Thus the fixed-window smooth dependence estimate still gives `O_C¹(ε⁸)`
error after the sixth-order term. Integrating the flux derivative
along either sound ray, then integrating by parts with the ray label
as weight, gives for `h=α f` the moment of `a−σ c₀ g`:

    −(4/3) ε⁶ α²(α²−1) (∫ f²)(∫ f⁴) + O(ε⁸).

The factor 1/2 comes from the two incident null coordinates. Both
signs emit for `α>1` and nonzero f; one wave alone gives zero exactly.

When either field component F or G vanishes identically, the other
free wave plus arbitrary isolated clock solution is exact. Smoothness
therefore factors the other-derivative terms in that component's row
by the component itself. Its zeros propagate, so on a fixed interval
the weak supports follow strips with speeds uniformly near ±1.
After light separation the clock data lie in a common bounded interval
by finite propagation. From `n=s/d` one gets `d log n/d log s=1/c²`;
combining current and compatibility gives AT179's transported
`J_σ=θ+σ H`. Since `d atanh c/d log s=−1/c`, the speed depends
only on the opposite invariant. For small enough data its signed
magnitude lies between `c₀/2` and `(1+c₀)/2`. Thus a further time
greater than the initial clock support diameter divided by `c₀`
separates the two invariants; the faster lights also outrun both in
fixed time. Choose the whole interval first, then smallness for smooth
existence. At separation `J_σ=σ(a−σ c₀g)/c₀+O(|(a,g)|²)`, so the
moment detects actual nonzero outgoing invariants.

Finally on each isolated profile `v=σ c₀` is constant. Compatibility
and the exterior rest state give `τ+vχ=1` (the simple-wave tangent
is `r`). Set `φ=t+p(x−vt)` locally, `w=p′`. Directly,

    d²=1+4vw+2(1−v²)w²=(1+2vw)²,
    jˣ−v j⁰=[−v−(1−v²)w]/d=−v.

Smallness fixes the positive branch. The constant comoving flux proves
exact translation for arbitrary such shapes. Gradients glue through
rest gaps, allowing constant potential offsets. The four ordered
supports cannot meet again, `R=0` and `q=1` thereafter. This global
forward conclusion concerns the plane solution only; compact cutoffs
inherit any chosen finite detector history, not an infinite one.
