# Does the least spatial lift obstruct cold onset?

## Independent freeze

Audit [AT109](AMT-WEDGE-START.md) (draft blob `e81affe` after
`6cafbcf`) for both induction signs. Derive the minimum variation
without differentiating a projection. Check lapse placement, metric
rates, zero endpoints and defect cost. Test localization, boundary
flux and harmonic modes separately. Compare the hypotheses and
conclusions with [AT7](AMT-COMPACT-LIFT.md). Analytic only.

## Verdict · passes under the stated global pairing

The invariant is **zero minimum**, not generally constant minimum
when the norm changes. No support cone for r is needed in the L²
proof. Conversely even pointwise perpendicularity and initially
vanishing r and e allow a wedge to start if harmonic slip is admitted.
This is a condition on histories, not a material equation or a
[relativistic admission](RELATIVITY.md).

### Clock and minimum

With normal `u=N⁻¹∂t` in transported coordinates, contraction of
`F=b+σ N dt∧e` gives `σ e`. The temporal coefficient of dF is
`b_t−σ dₓ(N e)`, including `−σ dₓN∧e`. This uses the spatial
pullback, not the time derivative of a Hodge dual. It requires a
common interval of regular slices; local rest frames in a twisting
flow do not supply them. Closure and rest-slice solenoidality are
separate hypotheses.

Use a fixed reference L² space. Write `M=√detγ γ⁻¹/N` in coordinate
measure and let `A_s` minimize the M(s) norm squared in `r(s)+Z`.
The distributional kernel Z of dₓ is closed. Uniform upper and lower
bounds give a unique residual. Put `δ=r(s)−r(t)`. Then
`D=A_s−A_t−δ` belongs to Z. Subtracting the normal equations gives

    W_s(D,D) = −W_s(δ,D) − (W_s−W_t)(A_t,D).

Coercivity implies `D=O(|s−t|)` in L². Pythagoras gives exactly
`I(s)=W_s(A_t+δ,A_t+δ)−W_s(D,D)`. Thus

    I′ = Ẇ_t(A_t,A_t) + 2 W_t(A_t,r_t).

Here the subscript on A labels the slice. Modulo Z, `r_t=σ N e+j`
with defect lift j. Thus the second term is
`2σ[(e,r)−(e,z_*)]+2W_t(A_t,j)` in AT109 notation. Adding any
closed form to j costs nothing in this identity. Omitting `1/N`
would instead test e against `N z_*`, generally **not closed**.

In the frame `v=γ⁻¹/² A_t`, the weight derivative has matrix
`(tr H/2−∂t log N) Id−H` against `dvol_γ/N`, where
`H=γ⁻¹/² γ_t γ⁻¹/²`. This gives the stated C. Changing only a
spatially constant lapse rescales a static minimum by `1/N`.
With both pairings zero and no defect, `|I′|≤CI` preserves zero;
then `dₓ(N e)=0` and testing with `N e` kills e by positivity.
With j alone, on `I>0` the derivative of `exp(−K/2)√I` is at most
`exp(−K/2)‖j‖_W` by Cauchy–Schwarz. Integrate back to the last
zero by continuity (take integrable lift norm). The full squared
bound follows directly by multiplying by `exp(−K)`.

### Support and a counterexample from rest

On all of coordinate ℝ³ the L² density `√detγ γ⁻¹e` is transverse
to frequency while every L² closed covector is longitudinal almost
everywhere. No surface limit or square-integrable scalar primitive
is needed. In fact for cold onset with smooth e supported in a
common compact set over each finite interval, r need only be smooth
locally: use `q=σ∫₀ᵗ N e ds`. Then `dₓq=b`, so `r−q` is a global
gradient and pairs to zero by compact support of e. Apply the same
rate bound directly to `W_t(q,q)` since `q_t=σ N e`. Compact
**initial** support alone does not give this support assumption.

On a flat periodic box with unit lapse, take a smooth function a
vanishing for `t≤0`, positive thereafter, `h=∫₀ᵗ a(s) ds`, and
`f=sin x`. Set

    e = a (dx + f dy),      r = σ h (f dy − f² dx).

Then `div e=0`, `e·r=0`, and `r_t−σ e=−σ a(1+f²) dx` is closed.
Yet `b=σ h cos x dx∧dy` starts from zero. The missed pairing is
with harmonic dx: `(e,dx)=a Vol`. On a closed manifold test the
harmonic projection, not arbitrary loop integrals of a nonclosed e.
Restricting the same fields to a Euclidean ball gives a boundary
counterexample with normal flux. Zero normal trace suffices there
by integration against gradients. Extending periodically to ℝ³
violates L².

### What changes from AT7?

In fixed flat space `I′=2σ(e,r)` under exact solenoidal induction.
For the [AT7 free pair](AMT-COMPACT-LIFT.md), differentiating once
more gives `I″=2(‖e‖₂²−‖b‖₂²)` using `e_t=−σ curl b` and identifying
b with its spatial dual. Thus on the common domain constant minimum
recovers AT7's immediate equipartition. The [AT7 review](AMT-COMPACT-LIFT-REVIEW.md)
also tests nonzero outgoing waves and the cost of a Clebsch lift.
AT109 needs neither that chart nor the free e equation: driving
only e cannot start a cold wedge while retaining the other conditions.
It gives no shell growth estimate or equipartition for driven data.
For example, static compact r with nonzero curl and e zero passes
AT109's spatial conditions at positive minimum.
