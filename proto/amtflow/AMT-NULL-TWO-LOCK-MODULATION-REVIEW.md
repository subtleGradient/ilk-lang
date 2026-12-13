# Independent audit of AT256 · slow compatibility and growth

## Freeze

Target [AT256](AMT-NULL-TWO-LOCK-MODULATION.md), Git blob
`dd1e3d1ac090974910cd8f2bc93377ffc618e98c`. Analytic test of
the [locked comparator](AMT-NULL-TWO-LOCK.md) in the jointly
carried bath. No [physical admission](../../.tasks/task-shatter-relativity.md).

Reject or narrow the conclusion if any check fails:

1. Track slow derivatives in the averaged gradient and current rows
   through degree three. Test for a free mean or a missed constraint.
2. Project the first-order relative pair independently. Check the
   normalized residual, carrier sign, fixed-charge control and sideband.
3. Verify the constrained negative test, gap, form domain, compactness
   and attainment without a radial assumption.
4. Lift the projected eigenvector into both unprojected evolution rows,
   checking regularity, phase component, signs and scope of growth.

## Verdict · pass for the envelope

The slow common rate is fixed through degree two. The real pair exists
for each positive localized constant-phase profile in the stated class.
In fact the growth exponent obeys `σ² ≥ 2λ ∫Q² / ∫|X|²Q²` about any
chosen origin. This bound concerns slow time only.

### Mean rows

Write g for the half-sum spatial gradient, h for the half-sum rate
minus one, and subscripts for degrees. In mass units the diagonal
source cancels. With `D=∂θ+ε²∂S` the rows are `Dg=ε∇h` and
`Db=ε div(g + nonlinear terms)` because the spatial current starts
at **minus** g. Hence `g₁,b₁` are independent of θ. The two first
gradients agree since their difference is `ε∇z`. Averaging degree
two gives `div g₁=0` and `∇(b₁/3)=0`; curl compatibility and L²
remove both fields. Leading Maxwell fields likewise have zero curl
by the next averaged rows and zero divergence by Gauss, so vanish.

Now `∂θ b₂=∂θ g₂=0`. The degree-three means give

    ∇⟨h₂⟩ = ∂S g₁ = 0,       div g₂ = ∂S b₁ = 0.

There is no quadratic spatial flux left at this degree: each pressure
correction multiplies a vanished first gradient. Thus `g₂=0` by curl
and L², and `⟨h₂⟩=0` by isolation. In particular `∂S b₂` enters
only at degree four. The inverse rate at momentum `1+d` is
`1+d/3−d²/3+7d³/27+O(d⁴)` from [AT250 §3](AMT-NULL-TWO-LOCK.md#3-exact-uniform-dynamics-and-first-frequency-shift).
Gradient squares start at degree four; both the wedge and G start
at degree two, so cubic overlap efforts start no earlier than six.
Thus `3h₂=b₂−J²` and `b₂=|A|²/2`. These are coefficient identities;
no bounded inverse of a spatial derivative on arbitrary L² errors
or instantaneous acoustic evolution has been used.

### Rotate before projecting

Set `w=j−3iz/2`. Opposite lock sources and the inverse rate give

    (D+i)w = ε² Δz/2 + 2i b j − (7i/9)j³ + O(ε⁴).

Here the pressure flux difference beyond its linear part is degree
three before divergence. At degree one `w₁=A exp(−iθ)`, hence the
coefficients of `exp(−iθ)` in `J,z₁,J³` are respectively
`A/2,iA/3,3|A|²A/8`. Average after multiplication by `exp(iθ)`:
the fast derivative plus i cancels on every periodic correction.
Dividing by ε³ gives

    A_S = i ΔA/6 + i(1/2−7/24)|A|²A

in the coefficient limit. The divided remainder is `O(ε)` uniformly
in H³: averaging is bounded, the retained slow derivative on degree
two costs ε⁴, and at most two spatial derivatives hit the bounded
H⁶ profiles. The assumed H⁴ equation errors allow even one spatial
derivative in replacing the relative gradient. This argument needs
no second time derivative of a residual.

For unit amplitude the carrier therefore slows by `5ε²/24`; deleting
the b term instead speeds it up by `7ε²/24`. In the frame rotating
at `+5/24`, the unit-background Fourier rows are `u_S=pv`,
`v_S=(5/12−p)u`, `p=|K|²/6`, matching [AT251](AMT-NULL-TWO-SIDEBAND-REVIEW.md#direct-projection).
Neither homogeneous control is an isolated profile.

### Spectral test and an explicit denominator

Use real L², `L₋=−Δ/6+λ−5Q²/24`, `L₊=L₋−5Q²/12`.
Both have domain H² by bounded perturbation. Local compactness and
uniform decay make the potentials relatively compact, leaving essential
spectrum `[λ,∞)`. Integration against `L₋Q=0` gives the form
`∫Q²|∇(h/Q)|²/6` on compact tests. H¹ density gives nonnegativity;
on every compact ball division by Q is bounded on H¹, so zero energy
forces the quotient constant there. Connectedness gives precisely
one kernel vector up to scale. Thus `B=L₋|Q^⊥` has a positive gap,
and its square-root domain is H¹ intersected with that subspace.

Exterior comparison with `exp(−b|X|)`, `0<b<√(3λ)`, works since
the exterior potential exceeds λ/2 and Q vanishes at infinity.
Unit-ball interior estimates then give polynomially weighted H²
control. In particular `f=3Q/2+X·∇Q` is in H¹ and perpendicular
to Q by integration by parts. Differentiating the profile operator
on `s^(3/2)Q(sX)` gives `L₊f=−2λQ−5Q³/24`. Thus

    (f,L₊f) = −(5/32)∫Q⁴ = −3λ∫Q²,

using [AT255 §4](AMT-NULL-TWO-LOCK-CORE.md#4-integral-tests-and-size-direction).
Independently, commuting the Laplacian through `|X|²` gives
`L₋(|X|²Q)=−2f/3`. With Π projecting off Q,

    B⁻¹f = −(3/2) Π(|X|²Q),    (f,B⁻¹f) = (3/2)∫|X|²Q².

This verifies the sign and factor in the stated growth bound.

### Attainment and lift

Minimize `‖By‖²−(5/12)‖Q B^(1/2)y‖²` on unit vectors in Dom B.
The subtraction is bounded by `C‖By‖‖y‖`, giving a closed lower
bounded form and graph-bounded minimizing sequences. Their square-root
images are bounded in H¹, hence compact after multiplication by Q
by local Rellich and small tails. The test `B^(−1/2)f` is in Dom B
and has strictly negative quotient. A weak graph limit has form value
at most the negative infimum by lower semicontinuity; norm below one
would contradict minimality after normalization. Thus the minimum
`−σ²` is attained and bounded above by the test quotient.

For a minimizer set `u=B^(1/2)y`. Testing with `B^(−1/2)g` for
every H¹ vector orthogonal to Q yields in distributions

    L₊u = −σ² B⁻¹u + cQ,       c=(u,L₊Q)/‖Q‖².

The right side is H², so first `u∈H²` by elliptic regularity and
then `v=−L₊u/σ∈H²`. Applying L₋ kills precisely the phase term:
`L₋v=σu` and `−L₊u=σv`. Dropping c prematurely could violate the
second row. Only u must be orthogonal to Q for norm tangency.
Changing v to −v reverses the exponent. This proves a growing mode,
not that f itself is an eigenfunction. Neither the coefficient error
nor this variational bound controls a parent Floquet exponent, exact
charge constraints at higher orders, or long-time nonlinear evolution.
