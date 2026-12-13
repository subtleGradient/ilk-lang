# Independent check of the periodic spectral cutoff

## Freeze · AT87 review

Audit [AT87](AMT-ROTATION-SPECTRUM.md) in the material rest
foliation, accepting [AT86](AMT-ROTATION-CLOCK.md) and checking
the handoff to [AT85](AMT-ROTATION-BAND.md). Reconstruct both
divergences and the conjugation, test one-slice regularity against
the actual scalar estimate, and check absorption, weight limits,
compact support and the spectral endpoints. Reject any need for
uniformity in harmonic number or unassumed decay. Analytic only;
no campaign or physical admission.

## Verdict · passes under the stated derivative bound

Reviewed `66bfd26` after freeze `054aa45`. The positive-energy
argument works per harmonic. The finite-band obstruction is
essential to the conclusion about the whole state. Below I make
the absorption finite before taking limits and give a separate
check of the last unique-continuation step.

### From one slice to a diagonal principal part

For [AT65](AMT-ROTATION-RECOIL.md), `a>0` and `p=0` give
`|X|²=(1−g)/a`, so AT86 makes the squared amplitude stationary.
It is bounded and integrable by the branch and energy bounds.
On the specified slice, Taylor expansion over unit segments bounds
the gradient of each component u. Uniform continuity and L² then
give uniform decay (otherwise take disjoint balls around peaks).
This proves the far limit of g for all times.

For `v=χ(x/R)u` with a fixed smooth ball cutoff and `R≥1`,
both `‖v‖₂` and `‖D²v‖∞` are uniformly bounded. Integrating
`−v div(|∇v|²∇v)` gives `‖∇v‖₄⁴` and bounds it by
`C‖v‖₂ ‖D²v‖∞ ‖∇v‖₄²`. Thus `∇u∈L⁴` by exhaustion.
In `D²g` the gradient products are L² by Hölder and the
remaining terms are L² by `u∈L²`, `D²u∈L∞`. Likewise
`g−1, ∇g∈L²∩L∞`. Since `g>2/3`, this suffices for every
entry below. Smoothness alone on an unbounded slice would not
justify the uniform derivative estimates.

With convention `exp(iωt)`, the [canonical equations](AMT-ROTATION-MASS.md)
give `d̂=iωZ/g`, `b̂=curl Z` and
`iωd̂=−curl(g b̂)−gZ`. Taking divergence gives `div(gZ)=0`;
for `ω≠0`, transverse d also gives `div(Z/g)=0`. Adding and
subtracting after normalization gives `div Z=0` and
`Z·∇l=0`, `l=log g`. Differentiating the latter yields

    g⁻¹ curl(g curl Z) = −ΔZ − ∇l·∇Z − (D²l)Z.
    √g (−Δ − ∇l·∇)(Y/√g) = −ΔY + (Δl/2 + |∇l|²/4)Y.

Hence `Y=√g Z` solves `(-Δ−λ)Y=WY` with `λ=ω²−1` and
`W=D²l+[ω²(g⁻²−1)−Δl/2−|∇l|²/4]I`, including the positive
Hessian sign. Period averaging bounds `‖Z‖₂` by the common
`‖X‖₂`. Since W is bounded, `ΔY∈L²`, hence `Y∈H²` by
Fourier transform. This supplies a global gradient for cutoffs.

### Scalar estimate, matrix absorption and order of limits

Checked [Koch–Tataru v1, §§1–2](https://arxiv.org/html/math-ph/0508052)
directly. For `λ>0`, constant `V=λ` gives A1 with `τ₀=0`;
`τ₁=1/2` works in both Theorem 3 and Proposition 4. Use (7)
on each real component with the same weight. Write `s=|x|`,
`v=φ_R ψ_N Y`, with φ rising from zero to one on `[R,2R]`,
ψ falling to zero on `[N,2N]`, `N>2R>2`, using smooth scaled
cutoffs. Assign the commutators to `f₁` and `Wv` to `f₂`.

On each doubled dyadic annulus A the restriction norms satisfy

    ‖Wf‖_{W^(−1/4,4/3)(A)} ≤ C ‖W‖_{L²(A)} ‖f‖_{W^(1/4,4)(A)}.

Use the Frobenius norm pointwise, Hölder, and the bounded
inverse Bessel potential on Lᵖ: extend the product by zero
on the left and take the infimum over extensions of f on the
right. This also verifies A2 with only its first part. Restrict
W to `s>R` since v vanishes elsewhere. With `f=e^h v`, summing
in dyadic ℓ² and over components costs only a fixed factor.
Choose R so the tail L² norm absorbs this term uniformly in
N and the weight parameters. All norms are finite at this step.

For fixed large τ and fixed small **positive** ε, (10) gives
`h(log s)=(log s)/2+O_{τ,ε}(1)` at infinity and (8) gives
`ρ⁻¹=O(√s)`. Thus the outer weighted commutator costs at most

    C(τ,ε) (‖∇Y‖_{L²(N<s<2N)} + N⁻¹ ‖Y‖_{L²(N<s<2N)}).

It vanishes as N grows. Retain only the weighted L² left side
on any fixed shell `2R<A<s<B`. Next send ε down to zero:
normalized at `s=1`, h tends there and on the inner cutoff to
`2τ(√s−1)`. The ρ factors on these fixed shells have only
polynomial dependence on τ. The inner commutator therefore
loses by `exp(−2τ(√A−√(2R)))` as τ grows. This proves compact
support without presupposing any weighted Sobolev tail.

The translated cap in AT87 works: its potential norm tends to
zero by absolute continuity, and constant V allows any center.
Alternatively, enclose the compact support in a slab of width L.
For `U=exp(k x₁)Y`, the conjugated left side is the sum of
`−Δ−λ−k²` and `2k∂₁`. These commute and have purely imaginary
cross inner product by Plancherel. Therefore

    ‖W‖∞ ‖U‖₂ ≥ 2k ‖∂₁U‖₂ ≥ (2πk/L) ‖U‖₂

by the interval Dirichlet inequality. Large k forces Y zero.

### Endpoint and scope

The potential depends on ω; this is not a spectral classification
of one fixed matrix operator. For a finite proper period T the
remaining indices satisfy `|j|≤floor(T/(2π))`, including equality.
Smooth Fourier uniqueness gives a finite sum everywhere, with
smooth spatial coefficients. AT85 applies since `g→1` and the
stationary cold material equation still holds. It removes this
sum, including the static mode for which the second divergence
was unavailable. Then `d=r_t/g` and `b=curl r` vanish. No
threshold absence theorem, moving-bath conclusion or exclusion
of nonperiodic localization follows from the positive-energy step.
