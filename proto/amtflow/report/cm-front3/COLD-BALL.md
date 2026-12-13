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
   gives source moment density `2b[z₀²+(e·z_space)²]w`. Thus the residual
   difference `residual(+p)−residual(−p)` is `−b π²R⁴/105`, with equal bulk.

Reject clipped support, bad centers/radii, incomplete, skew-only or
invalid records, including nonfinite skew outside the ball. These are
instrument checks, with no evolution or comparison to physical data.

## Receipt · tosh, December 13

Frozen at `97f2787`. [Offline reader and controls](../../shatter/amt_cold_ball.py),
preprint blob `03763aebdefad695680bbf4619936bdbfe4d0572`. All frozen
criteria passed. Unloaded rest gave three exact zeros at each resolution.
Adding huge skew left all three boost results identical.

| n | Boost bulk | Boost radial | Boost residual | Rest profile residual | Oblique difference |
|---:|---:|---:|---:|---:|---:|
| 3 | 2.0793704205 | 2.0885746057 | −9.20419e−3 | −0.4617446963 | −0.1185525607 |
| 6 | 2.0818500433 | 2.0818501350 | −9.17399e−8 | −0.4424801533 | −0.1189562411 |
| 12 | 2.0818693911 | 2.0818650942 | +4.29691e−6 | −0.4424059743 | −0.1189638485 |
| Continuum | 2.0818696784 | 2.0818696784 | 0 | −0.4424119982 | −0.1189639816 |

The boost residual **worsened from 6 to 12** and changed sign: at 6 the
two quadrature errors almost cancelled. Both sums improved individually.
At 12 the rest profile had bulk `0.9150599492`, radial `1.3574659235`
and relative residual error `1.36e−5`. The oblique pair had equal bulk
`1.5842705911` but residuals `−0.0635479405` and `+0.0554159080`;
the difference had relative error `1.12e−6`. Inspect both sums and refine
before interpreting a small difference on another record.

The reader validates the entire memory-mapped payload in blocks of at
most 8,192 nodes. Bad centers, radii, clipped time and spatial support,
out-of-chart coordinates, nonfinite channels, pending, skew-only and
truncated payloads were rejected. Reproduce from the repository root:

```sh
tools/ilk-remote --no-merge --rm --lane cm-cold-ball tosh -- \
  nice -n 10 prlimit --as=536870912 --cpu=60 -- \
  env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR=. \
  ilk-python proto/amtflow/shatter/amt_cold_ball.py check
```

For a supplied file on the compute host, replace `check` with
`ball PATH T X Y Z R` (zero-based sample indices, then radius in metres).
JSON keys are `bulk`, `radial`, `residual`. Full support checks extent,
not resolution; even a ball containing only one nonzero-weight node may
fit inside a recording.

## Independent command-line comparison

Before running: shape `(13,9,11,10)`, center `(5,4,6,4)`, `Δct=1/8`,
`Δx=1/4`, `R=5/8`. For integer offsets `t,x,y,z` from the center take
`q=1` on `x=y=0`, otherwise `q=(12+t−x)/32`. Use the manufactured
`W=(t+z,x−y,x+y)/32`, `p=(1/q−q)W/(1−|W|²)`, lower skew slots
`(1,…,6)/16`. Evaluate the full ordered raised projector deviation
including skew against the two test matrices using exact rational
offsets. Compare the CLI's three volume-weighted sums with that reference
within `1e−14` absolute. This checks noncubic strides and a subset with
flat **symmetry** (the skew entries are nonzero),
not an evolution.

On tosh (nice +10, 512 MiB address cap, 15 CPU seconds), reader SHA-256
`c2a7919cb5fac2edadee874c1547af447e504529a4d3b0ec258f68e4ac64645c`,
401 interior nodes gave `bulk=0.2027733356810536`,
`radial=0.25454896385998776`, `residual=−0.05177562817893416`.
Maximum absolute discrepancy from exact rational sums: `1.631e−16` or less.
See the [continuum bound](../../sources/TENSOR-COLD-BALL.md) for the
distinction between a sampled moment and an exact local balance.
