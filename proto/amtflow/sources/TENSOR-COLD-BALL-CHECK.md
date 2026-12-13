# Can an open unloaded ball border a load? Independent radial check

**Source reading.** Binyamin [charges motion and shear against static
reserve](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156).
With `q = αs²`, his [timelike direction and spatial projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
give rest diagonals `−q, 1/q, 1/q, 1/q`. Thus [subtracting the flat
baseline on the linear stress branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246)
makes **all four** diagonal deviations positive for `0 < q < 1`.
He balances [total raised stress, with torsion decay and then weak flat
background as reductions](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Use the [two-index η raising of the contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
for stress here. Substituting the [inverse of S used to build Levi-Civita](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788)
for the raised strain would reverse the rest deviations. See the
[tensor guide](wiki/tensor.md).

**Our conditional answer: no.** Given spacetime samples of `U`, derive
`S = sym U`, `q = (−det S)^(−1/2)` in the common background Cartesian
chart, and stress on the chosen branch. Test a continuum history satisfying
one of the two **exact** balances below. If `q = 1` on any open spacetime
ball, then `q = 1` almost everywhere on its connected open domain
(everywhere for continuous `q`). No loaded set of positive measure survives.
This is a necessary condition on histories, not a future-step rule.
Observed onset or propagation stays outside the derivation.

## Hypotheses and the skew cancellation

Write `T = T̂/Pc = B + W` with both indices up, `Pc` constant, `B`
symmetric, `W` skew, both locally integrable. In one chart `x⁰ = ct`
assume on each compact interior ball, as Euclidean quadratic forms,

```text
d = 1 − q ≥ 0,      0 < λ ≤ Λ < ∞,      λ d I ≤ B ≤ Λ d I.
```

Indeed the linear rest block is `d diag(1,1/q,1/q,1/q)`. A boost acts
by congruence, so bounds on the boost and its inverse and a positive
lower bound on `q` there suffice. No common rest frame is needed. The
[nonlinear correction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235-L246)
requires its own check of these inequalities.

Take `∂ᵢ Tⁱʲ = 0` with `D = 1, Γ = 0`, or take `∇ᵢ Tⁱʲ = 0` with
`Γ = LC(S)` for nondegenerate `C¹` symmetric strain and
`D = √|det S| = 1/q`. All indices run over spacetime. In the latter
case `Γⁱᵢₖ = ∂ₖ log D` by the determinant derivative. Thus the
[two connection terms in v6.1 `covariant_metric_divergence`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
give, distributionally,

```text
∂ᵢ(D Tⁱʲ) = −bʲ,      bʲ = Γʲᵢₖ D Bⁱᵏ,      |b| ≤ L D d.
```

For the weak form use `D v` as test covector in the original balance
(`C¹` compact tests follow by smoothing since all coefficients times
stress are locally integrable). Here `L` is finite locally by bounded
connection and the upper matrix bound. The trace term absorbs **the
whole** stress into the density;
the other term kills `W` by lower-index symmetry. Against a compactly
supported gradient covector `v`, integration by parts now gives
`∫ D Bⁱʲ ∂ᵢvⱼ dx = ∫ bʲ vⱼ dx` because the Hessian is symmetric.
No separate skew divergence, derivative bound on `W` or estimate of
`|W|/d` enters.

## A one-dimensional check with no surface regularity assumption

Fix a center `z`, `B_R(z)` compactly contained in the domain. Put
`r = |x−z|`, `n = (x−z)/r` using the Euclidean chart norm **only for
testing**. For any smooth `ψ` supported compactly in `(0,R)`, take
`v = ψ(r)n`, the gradient of `−∫ᵣᴿ ψ(s) ds` inside, extended by zero
outside. It is smooth at the center. Its derivative is
`ψ′ nnᵀ + (ψ/r)(I−nnᵀ)`. Define for almost every radius, with ordinary
surface measure (including the `r³` factor),

```text
F(r) = ∫_{∂B_r} D nᵀB n                  M(r) = ∫_{∂B_r} D d
G(r) = ∫_{∂B_r} D (tr B − nᵀB n)         H(r) = ∫_{∂B_r} b·n.
```

Polar integration gives `∫ [ψ′ F + ψ (G/r − H)] dr = 0`. Hence
`F′ = G/r − H` weakly, with a locally absolutely continuous representative
on `(0,R)`. There are three tangential directions, so

```text
λ M ≤ F ≤ Λ M,      0 ≤ G ≤ 3Λ M,      |H| ≤ L M,
|F′| ≤ (3Λ/r + L) F / λ.
```

On any annulus `0 < s ≤ t < R`, integrating the upper inequality with
an integrating factor gives

```text
F(t) ≤ F(s) (t/s)^(3Λ/λ) exp[L(t−s)/λ].
```

This never divides by `F`. Call a ball cold if `d = 0` almost everywhere
there. A cold inner ball supplies **positive**
`s` with `F(s)=0` arbitrarily near zero. Thus `F` vanishes throughout
`(0,R)` and `∫₀ᴿ M dr = 0`, proving the whole ball cold almost everywhere.
The set of centers with cold neighborhoods is open and relatively closed:
at any interior limit point `p` choose `B_{2ρ}(p)` compactly inside and
a cold center within `ρ/2` of `p`. Its radius-`ρ` ball is cold and covers
a neighborhood of `p`. Connectedness and a countable cover finish the proof.

## Attempts to break the argument

These are algebraic controls for the hypotheses, not physical histories.

* **One cold point.** In the unit four-ball let `d = |x|²`,
  `B = d I − (2/5)xxᵀ`, `W = 0`. Then `div B = 2x − (2/5)5x = 0`,
  `λ = 3/5`, `Λ = 1`, and `F` is proportional to `r⁵` at the origin.
  This saturates the flat estimate. Starting it at `s=0` would give a
  false conclusion even for smooth comparable matrices.
* **Lost radial control.** With `d` a smooth nonnegative function of
  `x⁰` alone, zero for `x⁰ ≤ 0` and positive after, `B = diag(0,d,d,d)`
  has zero partial divergence. The missing lower bound permits an open
  cold region. With `B = d I` instead, a jump in `d` across that plane
  balances on either side but leaves a surface delta in the divergence.
  Testing only off the interface misses it.
* **Genuine skew cancellation.** On `0 < x⁰ < 1` let `d = (1+x⁰)/4`,
  `B = d diag(1,1/q,1/q,1/q)`, `W¹⁰ = −x¹/4 = −W⁰¹`, other skew
  pairs zero. The partial divergences are `(1/4,0,0,0)` and
  `(−1/4,0,0,0)`. Dropping skew before the gradient test would reject
  this balance.

No test crosses an exterior boundary. A drive, excised singular set or
interface source requires checking connectedness and homogeneous balance
on the remaining open domain. A cold initial slice, isolated grid values
or a small stencil residual do not supply the open ball and exact weak
identity. In particular a grid alternating two constant rest blocks by
site parity has zero centered first differences in every direction.

Finally, even [vanishing symmetric contortion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1779)
can leave `Kʲᵢₖ Wⁱᵏ` in the second slot, besides any trace correction
`Kⁱᵢₖ Tᵏʲ`. The proof needs a bound like the one on `b` for any such
residual. It does not transfer automatically to the full affine law,
to approximate flat balance or to a singular limit at `q = 0`.
