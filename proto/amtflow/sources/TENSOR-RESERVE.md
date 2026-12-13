# How much slip must any comoving frame charge?

**Source premise.** Binyamin [deducts bulk and shear loads](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
from ambient capacity to obtain `q = α_s² = P_static/P_c`. In the
[continuum rest frame](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
the [lower mixed entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203)
are `−α v_perp/c`. Thus for fixed `α > 0` the slip deduction is their
squared norm divided by `α³`. Using the recording frame as rest would
silently choose the continuum velocity.

**Our pointwise bound.** Given one lower skew sample in an oriented
Minkowski orthonormal frame, put `e = (A₀₁,A₀₂,A₀₃)`, `b = (A₂₃,A₃₁,A₁₂)`.
Use the [signed contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
and the [Pfaffian term](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298):

```text
I = A_μν A^μν / 2 = |b|² − |e|²
J = Pf(A) = A₀₁ A₂₃ − A₀₂ A₁₃ + A₀₃ A₁₂ = e·b
R = √(I² + 4J²)
inf_observers slip deduction = (R − I)/(2α³) ≡ L.
```

Indeed `J² = det A` is unchanged by Lorentz congruence. In any observer's
frame `x = |e′|²` obeys `x(x+I) − J² = |e′×b′|² ≥ 0`. Since
`2x+I = |e′|²+|b′|² ≥ 0`, this gives `2x+I ≥ R`, with equality exactly
when the cross product vanishes (including either triple zero).

## Attainment and sign check

If `K = |e×b| = 0`, the given frame already minimizes, including parallel,
antiparallel and zero samples. Otherwise set `n = (e×b)/K`, `T = |e|²+|b|²`.
Choose the new time axis `γ(t − s n)` and spatial axis `γ(n − s t)`,
leaving transverse axes fixed, `γ = 1/√(1−s²)`. Evaluating the lower
form on these axes gives

```text
e′ = γ(e + s n×b)       b′ = γ(b − s n×e)
e′×b′ = γ²[(1+s²)K − sT] n.
```

For `R > 0`, `T²−4K² = R²`, so `s = 2K/(T+R) < 1` kills the cross
product. Check directly with `A₀₁ = a`, `A₃₁ = d`, `a,d > 0`, others
independent zero: `A′₀₁ = γ(a−sd)` and `A′₃₁ = γ(d−sa)`. Thus orthogonal
triples of unequal lengths lose the smaller triple at `s = min(a/d,d/a)`;
reversing the boost adds instead. For `a=d` (every nonzero null sample
up to rotation), `|e′|² = a²(1−s)/(1+s) → 0` as `s → 1`. No timelike
observer attains zero here: `I=0` would force both triples to vanish,
impossible under an invertible boost.

Independent check: start with parallel rest triples `a x̂, d x̂` and
evaluate on axes boosted along `+z` at speed `r` in units of `c`, with
factor `g`. The recorded triples are `g(a,−rd,0), g(ra,d,0)`. They give
`I=d²−a²`, `J=ad`, hence `α³L=a²` despite the larger recorded mixed norm;
`2K/(T+R)=r` returns the inverse boost for `0<r<1`.

## What this excludes

Under the [load partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156),
`q ≤ α_g² − L ≤ 1 − L`, strictly below the first ceiling for nonzero
null `A`. Thus `L ≥ 1` excludes a [finite positive-q rest matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L184).
Equality at the first ceiling requires a minimizing rest frame and zero
longitudinal and rotational costs. The boost supplies no such guarantee:
the [symmetric sector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L172)
must fit that frame, and a Clebsch wedge does not fix `λΩ dβΩ` (a constant
shift of `λΩ` preserves the wedge). The six entries determine neither
actual `q` nor a realizable field history. For the [random recordings](../report/cm-front3/RANDOM.md#what-changed-over-time),
concentration alone supplies neither invariant. Compare a [known-frame charge](TENSOR-WAVE-LOAD.md#what-the-samples-determine)
against `L` only as a control; neither the bound nor the boost sets the next sample.
