# A spacetime ball through unloaded rest

Binyamin combines a [normalized timelike direction and its spatial
projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177).
The symmetric rest diagonals thus share one reserve `q=α_s²`; a common
frame can also have symmetric mixed entries. In the [linear stress
regime](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
subtract the flat baseline and divide out constant `Pc`. [Raising with
η](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
reverses the mixed signs. [Total stress has covariant divergence
zero](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425);
partial divergence is the approximation after torsion decays and the
remaining connection is negligible. Dropping skew from that law would
change it. Here skew cancels against a particular symmetric test gradient.
See the [tensor guide](../../sources/wiki/tensor.md) and [source pin
b31ebfc](../../sources/README.md#editions-and-navigation).

## Our test

Given only a full [AMTGRID1 recording](TENSOR.md#recording-contract), a
center node and radius `R`, derive `Π = η(U−η)η` only as needed for the
contraction. With `pᵢ=S^0i` **already raised**, `A=1−q`, `B=A/q`,
`d=A+B`, `m=|p|`, `k=d/2+hypot(d/2,m)` and `N=m²/k`, the symmetric
part `H` has blocks

```text
[ A+N       pᵀ      ]
[  p    B I + ppᵀ/k ].
```

This follows from the [projector inversion](TENSOR.md#two-representations-different-scopes).
At `q=1,p=0` the whole block is zero without selecting a frame. Avoid
assembling rounded `S±skew` pairs. For `q<1`, in the time/parallel
plane the determinant is `(A+N)(B+N)−m²=AB`, since `k=d+N`.
The perpendicular eigenvalue is `B`. Completing the square therefore
keeps the radial integrand nonnegative even for opposite mixed signs.

Use coordinate offsets `y=(Δct,Δx,Δy,Δz)`, `z=y/R`, `s=z·z` and
`w=(1−s)⁴` inside `s<1`, zero elsewhere. The Euclidean norm and component
pairing in the test covector `φν=yν w` are choices in this chart, not a
change of metric for stress. Its derivative is `I w−8 zzᵀ(1−s)³`.
With sample volume `dct dx³`, report the two nonnegative sums
`bulk=Σ tr(H) w dV` and `radial=Σ 8 zᵀH z (1−s)³ dV`. Their difference
approximates **minus** the source moment `−∫ φν ∂μΠ^μν d⁴y`, by
integration by parts. No boundary term, wrapping, stress differencing or
metric volume factor. One vanishing moment cannot establish conservation.

## Frozen before running

Isolated manufactured records only. Use `R=1.5 m`, `dx=R/n`,
`dct=R/(2n)`, centered grids covering `±R`, `n=3,6,12`. Compare in m⁴.
Require exact unloaded zero and exact invariance under adding skew
`2^90` to all six channels of the constant boost. For the nonzero
reference quantities below require relative errors below `10⁻⁴` at
`n=12` and at least tenfold improvement over `n=3`; for the constant
residual use absolute error divided by its continuum bulk. Keep intermediate
results even if the errors are nonmonotone.

1. Rest `q=1,p=0`. Constant boost `q=4/5,p=(2,−1,2)/10`: `tr(H)=5/4`,
   so both integrals equal `(5/4)π²R⁴/30`, residual zero. Huge skew
   tests storage arithmetic only; no claim of physical admissibility.
2. Rest profile `1/q=1+a s`, `a=1/2`, `p=0`: zero load at the center.
   Independently differentiate `H=diag(a s/(1+a s),a s,a s,a s)`.
   Angular means `⟨zᵢ²⟩=s/4` and shell volume `π²R⁴ s ds` give residual
   `−a π²R⁴/2 ∫₀¹ s²(1−s)⁴[3+(1+a s)⁻²] ds` (48-point Gauss–Legendre).
3. Oblique pair `q=4/5`, `p=±b z₀(e·z_space)e`, `e=(2,−1,2)/3`,
   `b=1/4`. The even blocks agree. Differentiating the mixed difference
   gives source moment density `2b[z₀²+(e·z_space)²]w`. Thus the **plus
   minus minus** residual difference is `−b π²R⁴/105`, with equal bulk.

Reject clipped support, bad centers/radii, incomplete, skew-only or
invalid records, including nonfinite skew outside the ball. These are
instrument checks, with no evolution or comparison to physical data.
