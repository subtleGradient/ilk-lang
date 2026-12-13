# Independent audit of weak pressure regularity

## Freeze · AT270

Recompute the launch distribution and chart signs in
[AT270](AMT-CONE-STEKLOV.md). Try to break the variable-coefficient
estimate at the derivative commutator, zero averaging length and
weak test steps. Check which derivatives the endpoint sign controls
and whether they suffice for [AT269](AMT-CONE-MATERIAL.md), including
tilted launch. Analytic only; no physical admission.

## Verdict · passes for the smooth orthogonal chart and local L² pressure

Reviewed blob `b479131b300c`. The preliminary estimate is essential:
spatial smoothing need not preserve the sign of the product of the
two time differences. The proof uses that sign only after removing
the smoothing. No pressure time trace or uniform lower bound on q
enters.

### Launch and the adjoint

With `ψ=dφ` the [first-index trace](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
gives `−⟨ρ₀,φ_t⟩+⟨div j₀,φ⟩` at zero. The skew bulk drops out.
Both terms vanish locally by the cold conditions, even if the initial
momentum itself is nonzero. Thus the zero-extended symmetric tensor
has vanishing **double** divergence there. Transform this identity
on the whole local box; a tilted launch needs no new boundary test.
The added past has `p=e=0, q=1`.

Write `W=J/n²`, `K=Jg⁻¹` and `Lᵃ=W e Γᵃ_ss+Kⁱʲ p Γᵃ_ij`.
The Hessian contributes `−Lᵃ φ_a`, so the adjoint equation is

    (W e)_ss + ∂i∂j(Kⁱʲ p) + ∂a Lᵃ = 0.

In particular after division by W the coefficients of `e_s,p_s`
are `2W_s/W+n_s/n` and `tr(g⁻¹g_s)/2`, respectively. Spatial
derivatives of W and K cost only first and zeroth order terms.
Both principal signs are positive before testing: the temporal
pressure component cancels identically in the rest projector.

### Closing the estimate without assuming a gradient

For `D_h f=(f(s+h)−f(s))/h`, direct distributional averaging gives

    (a f_s)_h = a(s) D_h f + (D_h a) f(s+h) − (a_s f)_h.

The last two terms are bounded in L² independently of h. In the
preliminary test mollify this entire expression; no need to commute
`a(s)` through smoothing of `D_h f`. For a spatial derivative the
commutator kernel against p instead consists of a derivative of the
mollifier times a coefficient difference and a mollifier times a
coefficient derivative. Both are dominated by convolution kernels
of uniformly bounded L¹ norm on the enlarged box.

Integrating the remaining flux against `∂r(r∇p_{r,δ})` gives the
upper endpoint `A(s+h)∇p_{h,δ}` and the **negative** integral in
AT270 §2. The lower endpoint vanishes at fixed δ. With `X=X_δ(h)`
and `Z=‖χR‖₂`, the test gives

    λ X² ≤ C(h⁻² + X + Z) + X Z,
    X ≤ C(h⁻¹ + Z).

Here `λ>0` is local ellipticity. Even the cutoff flux term has
one χ left to pair with R. Thus `M=sup_{0<h≤H} h X_δ(h)` satisfies
`M≤C+CH M`; finiteness before absorption follows from the fixed
kernel gradient. Constants use a fixed larger box as H shrinks.

For each r the distributional limit identifies the gradient uniquely.
On a smaller box `r∇p_r` is bounded in L² and weakly measurable
by testing first against smooth functions and then using density.
Hence it is integrable in r with values in L². At zero the boundary
term vanishes **distributionally** since `r p_r→0` in L²; no strong
limit of `r∇p_r` is required. This justifies the unsmoothed flux
formula and its uniformly bounded remainder.

### Final test and contact

At fixed h the equation acts continuously on compactly supported
H¹ tests: the time flux is `D_h e`, the spatial flux is now L²,
and even `D_h p` is L² at fixed h. Thus `χ² p_h` is admissible.
After one integration by parts both principal pairings have the
same sign. For nonnegative p,

    D_h e D_h p = (1+p(s+h))(1+p(s)) |D_h e|² ≥ |D_h e|².

This controls `D_h e`, not uniformly `D_h p`. The latter appears
also with c, but `p_h D_h p=∂s(p_h²)/2` in L¹, giving the stated
minus sign when transferred to `χ² c`. All remaining errors are
at most linear in the two controlled norms. Weak limits therefore
give `q_s,∇_Y p∈L²_loc`.

On almost every label the continuous representative has a single
right limit at **every** interior time, including a label-dependent
arrival. Smooth positive lapse preserves this in proper time.
An incursion gives a positive-volume exposed piece in some box of
a countable cover by [AT269 §1](AMT-CONE-MATERIAL.md#1-contact-coordinates).
Its two required essential endpoints are impossible. This last step
needs the hypotheses through potential contacts, including L² up to
launch; interior estimates alone would miss contacts at launch.
