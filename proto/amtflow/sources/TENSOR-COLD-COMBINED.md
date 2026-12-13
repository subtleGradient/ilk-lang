# Can rotation evade the open-region test?

[PP §3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
separates the rest axis, transverse slip and spatial vorticity. The
[pressure cost](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
contains the squared rotational length ratio. At the
[centerline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271)
that ratio can vanish while a rotation entry survives. Bounding *every*
skew square by the reserve deficit would therefore exclude a case the
author discusses. But the same formula still charges slip without that
length ratio. We use only that inequality, conditionally on its stated
frame and domain.

**Our result.** For the regular, bounded-boost hypotheses below, an
open region of **full** rest `U=η` cannot border any nonflat tensor
in the same connected unforced domain. This includes arbitrary ratios
of rotation squared to deficit. It uses two tests of the *same* total
conservation equation, not two independently conserved physical stresses.
No initial-slice conclusion follows just by calling that slice open.

## What must be checked on the history

Use common inertial spacetime coordinates and the [projector, linear
stress and full connection hypotheses](TENSOR-COLD-SLICE.md#a-positive-time-component-without-a-rotational-length-bound)
there: `C¹` tensor, constant `Pc`, `0<q≤1`, bounded connection locally
with one fixed lift and completion, and **exact** source-free covariant
divergence of the [raised stress deviation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235).
The choice to use the [skew gradient torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
with the [weak cyclic equation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
in a mixed history needs its own justification. We only require the
contracted cyclic error `A^al Z_arl=O(E)` below, not an independent
skew divergence equation.

Read `M=η⁻¹(S−η)η⁻¹`, `d=1−q`, `A` the skew part with displayed
index positions, `E=tr_Euclidean M+Σ_{a<b} A_ab²`, `ρ=1/q`. Require
at each point a rest representative in a locally bounded rapidity range
such that

```text
|e_rest|² ≤ (1−σ)d,        σ>0 uniformly,       e_i=A_0i.
```

The load lock would give `1−σ=α³` for fixed `0<α<1`. For `d>0` the
symmetric samples determine the axis. For `d=0` we require **existence**
within the same bound, not an assignment of an unobserved axis. A
nonzero null skew fails this test; a purely magnetic one can pass.
See the [restricted slip floor](TENSOR-RESERVE-RAPIDITY.md).

## Two admissible multipliers

Use [the corrected flux notation](TENSOR-COLD-TORSION.md#a-corrected-flux-at-finite-amplitude).
In the following products `M V` has entries `M^al η_lh A^hb`.

```text
Π = M+A,       Q^ab = A^al η^br A_rl,      I=A_al A^al,
P₀ = Π + η⁻¹ I/4 − k M V,         P₁ = Π + Q − (k+1) M V.
```

For either `i=0,1`, `∂_a(ρPᵢ^ab)=O(E)` locally near flatness.
Indeed the [density calculation](TENSOR-COLD-SLICE.md#a-positive-time-component-without-a-rotational-length-bound)
uses `M=O(E)` and `A=O(√E)`; its product rule works for every constant
`θ`, with cyclic term `θ ρ η^br A^al Z_arl/2`. Set `L=diag(1,−1,−1,−1)`
in the **fixed sampling chart**. For a positive constant `β` test

```text
P = P₁ + β (P₁−P₀) L .
```

Right multiplication combines the four output equations with constant
coefficients, so `∂_a(ρ P^ab)=O(E)` still. Left multiplication would
alter which index is differentiated. A pointwise choice of `β` or
rest-frame reflection would create derivative terms. The reflection
here is only a test multiplier, not a different convention for raising
stress. In the difference `P₁−P₀` even the linear skew term cancels.

## Why one fixed positive weight works locally

On a compact neighborhood let `q≥q₀>0` and bound the rapidities. Work
on `E>0`, dividing the **quadratic forms** by `E`, never a state update.
The leading forms on a Euclidean unit covector `n` are

```text
f = nᵀ(M+Q)n / E,         g = nᵀ(Q−η⁻¹ I/4)L n / E .
```

The omitted symmetric terms from `M V` cost at most `O(√E)` after
normalization. Consider the compact closure of the parameters
`(q,d/E,Λ,A/√E,n)` with `Λ` the bounded rest boost. `M/E` is the
boosted `diag(1,1/q,1/q,1/q)` times `d/E`. Both forms are continuous
in these parameters. The normalization keeps the trace of `M/E` plus
the squared six-entry norm of `A/√E` equal to one at every limit.

1. In rest coordinates `nᵀQ n` is the Minkowski square of `n_a A^al`.
   The only negative term is `−(n_space·e_rest)²`. Hence `M+Q` there
   dominates `σ d Id`. Congruence preserves positivity and bounded
   boosts give a uniform positive multiple in the chart. Thus `f≥0`,
   and a zero requires `d/E=0` in the limiting parameters.
2. At every such zero the normalized skew is nonzero and purely
   magnetic in its rest representative. Consequently `I/E>0` and
   `Q/E` is positive semidefinite. The zero quadratic form implies
   `(Q/E)n=0`. Since `η⁻¹ L=−Id`, **`g=I/(4E)>0`** on the zero set.
3. By compactness `g` is uniformly positive in a neighborhood of that
   set. On the closed complement `f` has a strictly positive minimum
   and `|g|` a finite maximum. Choose a single `β>0` small enough that
   `β max|g|` there is less than half the minimum of `f` (no restriction
   if the maximum is zero). If the zero set is empty use the complement
   alone. Thus `f+βg` is uniformly positive. Restrict to sufficiently
   small `E` to absorb the omitted terms for this same `β`.

It follows that `sym(ρP)` is bounded above and below by positive
multiples of `E Id` near flatness. For example at pure rest rotation
`A_12=b` with `d=0`, `M+Q` misses both time and the rotation axis.
The combination has leading diagonal
`b² (β/2,1−β/2,1−β/2,β/2)`. Changing the sign of `β` would fail.

The [independent quantitative proof](TENSOR-COLD-COMBINED-CHECK.md#a-bound-without-taking-a-limit)
gives `0<β≤σ exp(−2B)/4` for rapidities up to `B`. Its comparison size
is `d+Σ A_ab²` over the six independent pairs, equivalent to ours for
bounded boosts near rest. A transverse boost of pure rotation gives
an exact failure of strict positivity once `β cosh(2B)≥2`.

## Consequence for a launch

Apply the [radial balance](TENSOR-COLD-BALL.md#a-radial-balance-and-a-finite-shell-prediction)
to `ρP`. At any interior limit of open flat neighborhoods, continuity
gives a small ball where the bounds hold. Start from a smaller flat
ball inside it and enlarge to cover the limit point. The set of points
with a flat neighborhood is therefore relatively closed as well as open.
Connectedness gives the claim.

This is stricter than [the initial-slice bound](TENSOR-COLD-SLICE.md)
but uses more assumptions. In particular, removing just the driven
nodes does not explain a compact loaded front if the remaining regular
unforced spacetime domain is connected and contains open full rest.
Test the domain, slip margin, boost, affine residual, cyclic term and
constitutive branch separately. An unresolved front is not permission
to seed a background load or pick a regulator. Discrete observations
of small residuals alone do not establish these continuum assumptions.
