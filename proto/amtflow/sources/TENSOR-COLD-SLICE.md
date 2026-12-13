# What can enter a region initially at full rest?

[PP §3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
builds the symmetric sector from compliance and a timelike axis. The
[skew entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L188-L218)
record slip and scaled vorticity. At a [Clebsch centerline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271)
the rotational velocity can vanish while its curl does not. Thus `q=1`
alone does **not** imply the initial condition used here: `U=η`.

In [§5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425)
Binyamin conserves total stress, with [torsion from the covariant
skew gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
He uses [cyclic closure in the weak transverse derivation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859).
Extending that condition across a mixed front is **our hypothesis**.
Here we ask what histories it would exclude, not whether it supplies
a physical law. Derive everything below from common-chart tensor samples
and derivatives. No frame, pressure, particle or observed speed enters
as an independent input.

**Conditional result.** On the regular branch below, if an initial open
spatial ball has the full tensor `U=η`, it stays so inside its forward
Minkowski cone of dependence, provided the entire intervening region
is unforced. More precisely, a point at `t=x⁰=ct_physical>0` is covered
if its closed backward cone down to `t=0` is interior to the regular
domain and its base is inside the flat initial data. A disturbance
applied later in that cone invalidates the homogeneous test. This is a
support bound relative to one state, not well-posedness for general data,
a speed prediction for a driven front, or a reason to enforce closure.

## A positive time component without a rotational length bound

Use [linear stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
with constant `Pc` and [η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673).
Take `C¹` tensors and bounded connection on compact sets, `0<q≤1`,
either of the [two lifts and completions](TENSOR-AFFINE-DOMAIN.md).
In the [torsion calculation's notation](TENSOR-COLD-TORSION.md#exact-terms-and-signs)
`Π=M+A`, `M` is the raised symmetric deviation and `A` is raised skew.
Use the nonnegative chart size

```text
E = tr_Euclidean M + |e|² + |b|²,
e_i = A_0i,       b=(A_23,A_31,A_12)        (lower entries).
```

By [positivity](TENSOR-COLD-BALL.md#positive-symmetric-stress-with-the-mixed-signs-retained)
`E=0` iff `U=η`. Require `A^al Z_arl=O(E)` locally, where `Z` is the
lower cyclic sum of partial derivatives; `Z=0` suffices. This includes
no assumption that rotation squared is bounded by `1−q`.

Take the [corrected test flux](TENSOR-COLD-TORSION.md#a-corrected-flux-at-finite-amplitude)
at `θ=2`:

```text
P^ab = Π^ab + 2Q^ab − η^ab I/4 − (k+2) M^al V_l^b,
Q^ab = A^al η^br A_rl,     V_l^b = η_lh A^hb,    I = A_al A^al.
```

The derivation works with `E` replacing `d` in the estimates. Indeed
`M=O(E)` and `S⁻¹−η⁻¹=O(E)` near flatness even without bounded boosts,
since `M` is positive semidefinite and `S` is near `η`. Now `A=O(√E)`,
the torsion trace is `j_l+O(√E)` for `j^b=∂_a A^ab`, and
`ρ⁻¹∂_a(ρΠ^ab)=−k j^l V_l^b−∂^b I/4+O(E)=O(√E)` with `ρ=1/q`.
Consequently `j^l=−∂_a M^al+O(√E)`. Differentiating `M V` cancels
the two trace-current contributions after the cyclic identity for `Q`.
Thus

```text
∂_a(ρ P^ab) = ρ η^br A^al Z_arl + O(E) = O(E).
```

This corrected flux is a multiplier for the proof, not a replacement
stress law. `sym P=O(E)`, while `P` itself can be order `√E`.

Write `d=1−q`. At any event in any fixed inertial basis the projector
gives `M⁰⁰=d+N`, `tr_Euclidean M=d+3d/q+2N` with
`N=(1/q−q)|u_space|²≥0` on the loaded set and zero at flat symmetry.
Thus `M⁰⁰` controls the trace near rest, independently of rapidity.
Moreover

```text
(2Q−η⁻¹ I/4)⁰⁰ = (3|e|²+|b|²)/2 .
```

For every fixed `0<v<1`, covectors `n=(1,h)`, `|h|≤v`, are timelike.
A bounded change of inertial basis takes each to a time covector of
length at least `√(1−v²)`. The two chart sizes are comparable uniformly
in this family by congruence on `M` and invertibility on skew entries.
Since `M V=O(E^(3/2))`, near enough to flatness

```text
n_a P^ab n_b ≥ c_v E,      c_v>0 .
```

This uses the exact Lorentz transformation of a pointwise quadratic
form, not an assumption about simultaneous slices in different frames.
No positive constant uniform up to null directions is claimed.

## A compact test from the initial slice

Center the desired tip spatially at zero. Choose `0<v<1`, `ℓ>0` and
`T>0` so the closed cap `0≤t≤T−h(x)` lies inside the unforced region,
with base in the flat initial ball. Here

```text
h(x)=v(√(|x|²+ℓ²)−ℓ),      |∇h|≤v,        |∇²h|≤v/ℓ
```

in operator norm. These are smooth test surfaces only; no term of
the tensor law is changed. For `0<s≤T` use `φ=(s−t−h)_+^m`, integer
`m≥3`, and test the density divergence with `∂_b φ`. There is no
lateral boundary term; on the base `P=0`. The Hessian is symmetric,
so **all** skew terms in `P` drop out of this contraction. With
`z=s−t−h>0` and `n=(1,∇h)` the Hessian there is

```text
m(m−1) z^(m−2) n nᵀ − m z^(m−1) Hess h .
```

While the cap is near flatness, integration by parts therefore gives

```text
(m−1)c_v ∫ z^(m−2) E ≤ C(v,ℓ) ∫ z^(m−1) E
                       ≤ C(v,ℓ) T ∫ z^(m−2) E .
```

The constant comes from bounded `ρ sym P/E`, `∂(ρP)/E` where `E>0`,
and the fixed derivatives of `h`; it is independent of `m,s`. Choose
`m` with `(m−1)c_v>C(v,ℓ) T`. The cap must be flat. Small caps are
near flatness by continuity. If flat caps stopped at some `s<T`, their
closed limit would still be flat and a slightly larger cap would be
near flatness by compactness, a contradiction. This reaches `T`.

Any strictly interior backward cone can be covered by such a cap:
take `T` just above the desired time, then `v` near one and `ℓ` small.
The base radius is `√((T/v)²+2ℓ T/v)` and the side approaches the
cone uniformly. Each test uses finite parameters. The argument does
not extrapolate a discrete zero between samples or past a singularity.
Compare the [noncyclic escape](TENSOR-COLD-TORSION.md#exact-control-without-cyclic-closure)
before dropping the cyclic hypothesis.

The [independent local proof and null front](TENSOR-COLD-SLICE-CHECK.md#attempt-to-break-continuation)
use a bounded frame for the symmetric estimate. The trace choice here
removes that requirement. The [ordered algebra check](../report/cm-front3/COLD-FLUX.md)
also explains why time positivity does not imply spatial positivity.
