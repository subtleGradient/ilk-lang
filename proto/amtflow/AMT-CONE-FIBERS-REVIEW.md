# Independent audit of the fiber argument

## Freeze · AT267

Audit [AT267](AMT-CONE-FIBERS.md) (draft blob `c32e4f0`) analytically
under the [launch hypotheses](AMT-CONE-HOLE.md).

1. Test the extraction of uniform intervals, including exceptional
   sections, first support at launch and the quantifier on contacts.
2. Check the prescribed Monge–Ampère measure, ordinary and singular
   Hessians, and the order of height, slope and stress estimates.
3. Recover admissible tests, trace pairings and the direction of Fatou
   for locally integrable currents without a Hessian product assumption.
4. Check what the two endpoints imply for propagation and what remains
   possible for sparse excursions. Separate gaps from counterexamples.

## Verdict · passes for almost every spatial contact in E

An incursion would require both essential endpoints on the **same**
fibers. The argument needs neither a pressure bound off those fibers
nor an integrable bound on vertical variation. It does require the
whole current locally integrable **through launch** and the specified
weak launch identity. Interior conservation alone would not suffice.

### Which arrival?

Fix the cylinder and positive-volume compact E from
[AT266](AMT-CONE-TILTS.md). The compact support projects closed
sublevel sets for a. This first time belongs to spacetime support;
it need not be the first nonzero value of any chosen section. Almost
all loaded events have `t≥a(x)` by support, and the graph itself has
zero four-volume. Use a Borel representative of q, equal to one in
vacuum. For integers n with `1/n` below the top slack, take

    A_n = {x in E : ∫₀^(1/n) 1_{q(a(x)+u,x)<1/n} du = 0}.

These measurable sets cover precisely the positive essential lower
limits, modulo exceptional sections. Vertical translation preserves
time measure at each x, so changing representatives affects at most
a spatial null set. If one A has positive volume, choose a *spatial*
density point y in A and one supporting tilt there. No density in
tilt space or regularity of a outside E is required.

### Two different measures

On the ball B the zero-data Aleksandrov Dirichlet theorem applies:
the domain is strictly convex and `L³ 1_{B\A} dx` is finite, even if
both sets are dense. This prescribes the volume of the subgradient
image, **not** the trace of the distributional Hessian.

To see why the determinant is available, subtract the tangent plane
at a twice differentiability point and rescale space by h and height
by `h²`. The convex functions converge locally uniformly to the
quadratic with Hessian Q. By weak continuity their Monge–Ampère
measures converge to `det Q dx`; the rescaled measures are exactly
`h⁻³ MAψ(x+h·)` by subgradient scaling. At a density point of the
prescribed data this identifies `det Q`. The same scaling for the
distributional Hessian, using distributional convergence and measure
differentiation, identifies its Lebesgue density with Q almost
everywhere. Thus `tr Q≥3L` off A almost everywhere by AM–GM. Even
absolutely continuous Monge–Ampère data need not remove singular
Hessian mass; only its positive semidefinite sign is used.

If `m=−min ψ`, slopes smaller than `m/(2r)` cannot minimize the
tilted function on the boundary (diameter `2r`). Hence
`|B₁|(m/(2r))³≤L³|B\A|`. A supporting plane evaluated `r/8` along
its slope gives `|∂ψ|≤8m/r` on the inner `7r/8` ball. Fix a margin
b smaller than the tilt margin and a bound M for the base Hessian.
Choose L before shrinking r: then `m=o(r²)` and the slope loss is
`o(r)` in addition to the base `2r`. This controls every interior
mollification used in the test.

### Stress budget

On load put `D=1−|v|²≥d=1−(1−b)²` and `δ=1−(1−b/2)²`.
Completing the square for `df=(−1,v)` gives

    S(df,df)/μ = D e/μ + |w−v|² − |(w−v)×v|²
                ≥ d (q(1−|w|²)/(1+q) + |w−v|²).

Thus `c₁=d min(b²/4, ηδ/2)` works for mismatch at least `b/2`
or on active A, where `0<t−a(x)<r²/4<τ` almost everywhere
on load. For smaller mismatch outside A, `S_sp/μ≥(δ/2) Id`
and the correction pays `3Lδ/2>3M`. Everywhere `tr S_sp≤3μ`;
μ is locally integrable since `ρ=S⁰⁰` and `3p≤tr S_sp`.
Choose `k≥3` with `(k−1)c₁>3M r²/4` using the loaded height
bound. This proves strict positivity for the **limiting** active
integrand. Mollification need not preserve the bad-set trace bound.

### Launch and Fatou

For each fixed interior mollification take `Φ=χ(f_m)₊^k` with χ
multiplying the power. This is C², sufficient by compact C²
approximation across launch (extend briefly to negative times).
The top has slack. In the [weak identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
the full gradient gives

    ∫ S:∂²Φ = −⟨ρ₀,∂tΦ(0)⟩ + ⟨div j₀,Φ(0)⟩ = 0.

Here `j₀` traces `J⁰ⁱ`, not `Jⁱ⁰`. Skew cancels before dropping
cutoff terms: on their collar `U≤a−5r²/16` and `ψ_m≤0`, so the
power and its derivatives vanish on energy support. No rough trace
of the limiting graph or current on that graph is used.

Write I_m for the remaining weighted integrand. For a standard
nonnegative rescaled mollifier the Hessians converge to Q almost
everywhere by differentiation of measures, including zero density
of the singular part. Gradients converge there up to another null
set; spatial exceptions remain null in spacetime. The power weights
are continuous even at zero. Positivity of the mollified Hessian
and the normal term gives `I_m≥−Cμ` on a fixed compact patch,
independent of m. Therefore

    ∫(I+Cμ) ≤ liminf ∫(I_m+Cμ) = ∫ Cμ.

The limit I is nonnegative and strictly positive on active load in
the core almost everywhere. Its integral must vanish. Yet the open
core contains `(a(y),y)` with height greater than `r²/8`. Relative
support gives positive spacetime mass there even at launch. This
contradiction rules out every positive-volume A_n.

### Endpoint and scope

Intersect this full-measure conclusion in E with AT266's zero lower
mean of `P_c(1−q)`. An essential upper limit below one would bound
that mean away from zero. Thus every sufficiently short right interval
on almost every such fiber sees positive time measure near **each**
endpoint. There is no uniform fraction: as a scalar check, set q to
`2⁻ʲ` on `(2⁻ʲ,2⁻ʲ+2⁻³ʲ)` for positive integers j and one elsewhere.
Pressure is time integrable and the rest-energy mean tends to zero,
yet both essential endpoints occur. This is not a conserved history.

A right essential limit, in particular finite variation on some
whole right interval reaching arrival, excludes the pair. Local BV
only away from arrival does not. The hypothesis must cover almost
every relevant spatial fiber for the launch under test, including
arrivals at zero. The [slice argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
then gives cold energy traces on every interior slice of the strict
cone. This asserts neither boundary values nor unconditional exclusion
of incursions for arbitrary integrable histories.
