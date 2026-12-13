# Can the combined flux see rotation at full reserve?

Binyamin [projects orthogonally to a unit timelike axis](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177).
In this rest frame [slip costs its square, but the rotation charge also
contains a squared length ratio](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218).
With the other loads absent, [zero Clebsch radius can leave a nonzero curl
at full reserve](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271).
Setting skew to zero whenever the symmetric deficit vanishes would lose
that case. Binyamin [subtracts the flat baseline on the linear stress
branch](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
and [conserves total raised stress by covariant divergence on the first
slot](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Identifying skew with plastic distortion gives [torsion from its covariant
gradient; adding half to Levi-Civita assumes zero symmetric contortion](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen comparison

Given a single lower tensor sample `U` in a common chart, split `S,A`
by transposition. Extend the [action's background raising](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
to stress divided by constant `Pc`. Derive both [test fluxes](../../sources/TENSOR-COLD-TORSION.md#a-corrected-flux-at-finite-amplitude)
and combine them **in this chart**. These multipliers and inequalities
are ours. Compare exact rational matrices only; no evolution, estimate
of derivatives or physical observations enter.

```text
η = diag(−1,1,1,1)       M = η(S−η)η       F = η A η       Π = M+F
I = Σ_ab A_ab F^ab       V = η F           Q = F η Fᵀ
P₀ = Π + η I/4 − k M V                  P₁ = Π + Q − (k+1) M V
H = sym[P₁ + β(P₁−P₀)L]                 L = diag(1,−1,−1,−1)
```

Use `β=1/1024`, `k=1/2,1` throughout. `L` acts on the **second**
slot only. At rest with `q=1−d`, write `h=d/q`, `e_i=A_0i`,
`b=(A₂₃,A₃₁,A₁₂)`. Independently require the mixed row

```text
H⁰ⁱ = −(e×b)_i − (k+1)(d+h)e_i/2 + β(d−h)e_i/2 .
```

The two mixed entries of `MV` are `d e_i` and `h e_i`; putting `L`
on the first slot reverses the last term. Require that error to be
detectable on the mixed rest sample.

### Bounded fixtures

Generate `S=diag(−q,1/q,1/q,1/q)` in rest axes and the skew pairs
above. Put `f=2⁻¹⁷`, `z=(0,0,1)`, `v=(2,−2,1)/3`, `w=(1,2,−2)/3`.
For **each** row use both rest and a boost along `(2,−1,2)/3` with
`γ=5/4`, `sinh=3/4` (positive mixed entries on contravariant vectors;
inverse congruence on `U`). The boost is fixture metadata, not a frame
inferred at `S=η`.

| Case | d | e | b |
|---|---:|---|---|
| Pure rotation | 0 | 0 | `f z` |
| Rotation with tiny deficit | `2⁻⁹⁶` | 0 | `f z` |
| Slip plus rotation | `2⁻³⁵` | `f v/2` | `f w` |
| Symmetric only | `2⁻²⁰` | 0 | 0 |

Require rest `|e|²≤d/2` (equality in the mixed row), Frobenius
`‖A‖≤2⁻¹⁶` at rest, and nonzero chart mixed skew on boosted pure
rotation. No bound of skew squared by `d`. Require all four leading
principal minors of `H` positive in order `0,1,2,3` in all 16 cases.
For pure rotation at rest predict
`diag H/f²=(β/2,1−β/2,1−β/2,β/2)` with zero off-diagonals.
On both pure rotation fixtures (rest and oblique), require failure of
strict positivity with `β=0` and with `β=−1/1024`.

### Growing boosts

Keep pure rotation `d=0`, `b=g z`, `g=f/r²`, and boost along axis 1.
Take `r=1,2,4,8,16,32,64,128`, `c=(r+1/r)/2`, `s=(r−1/r)/2`.
The chart skew tends to zero even as `γ=c` grows. In units of `g²`,
`Q` has `01` block `(s,c)(s,c)ᵀ` and trailing diagonal `(1,0)`.
Since `I=2g²`, the symmetrized correction adds
`β diag(a,−a,−1/2,1/2)`, `a=(r²+r⁻²)/4`. Predict the second minor
divided by `g⁴` equals `βa(1−βa)` exactly. Expect positive definiteness
through `32` and a negative second minor at `64` and `128` for both
`k`. Stop and retain any mismatch; do not retune.

## Results

**All 64 leading minors were positive** across the 16 bounded cases
(Sylvester's criterion). This includes `d=0` and `|b|²/d=2⁶²` on the
tiny-deficit row. The [checker](../../shatter/amt_cold_combined_check.py)
formed the raised deviation directly from `U`, split it by transposition,
then formed `P₀` and `P₁` separately. No rest parameters entered the
flux calculation. Both mixed-row checks distinguished the wrong slot.
The half-deficit slip fixture tests an algebraic inequality; it does
not assert that such a slip satisfies the full source load relation.

All eight pure-rotation negative controls failed strict positivity as
predicted. At rest `β=0` leaves time and the rotation axis in the
kernel; reversing the sign makes both negative. This persists as a
failure of positivity after the oblique boost: for `M=0`, take any
nonzero covector `n` in the kernel of `Q`. The `Q L` term then drops
out of its quadratic form and `η L=−Id` leaves `β I |n|²/4`, with
`I=2f²>0`. The positive sign lifts those directions.

**A fixed positive β does not cover unbounded boosts.** All eight
growing-boost ratios matched the frozen formula at both `k`. Around
the sign change:

| r | Second leading minor / `g⁴` | Positive definite? |
|---:|---:|:---|
| 32 | `3298536980479/17592186044416` | yes |
| 64 | `−16777217/281474976710656` | no |
| 128 | `−54043195998208001/4503599627370496` | no |

Indeed `(s²+βa)(c²−βa)−s²c²=βa(1−βa)` since `c²−s²=1`.
For any fixed `β>0`, eventually `βa>1` while the only independent
chart skew entries have magnitudes `sg,cg=O(f/r)`. Thus a smaller
chart neighborhood alone cannot fix this family. The finite bounded
controls check signs and slots, not a uniform lower bound.

## Receipt

Preregistration `a3a74a0`; checker blob
`eec431fcf52bed9aa7a0ac1b9ee75a52bc05b18f`; preprint blob
`03763aebdefad695680bbf4619936bdbfe4d0572`. One isolated tosh run,
nice +15 total, 30 CPU seconds and 256 MiB virtual memory limits.
The lane was removed after the run.

```sh
tools/ilk-remote --lane cm-cold-combined --no-merge --rm tosh -- \
  nice -n 10 bash -ec 'ulimit -t 30
ulimit -v 262144
exec python3 -B proto/amtflow/shatter/amt_cold_combined_check.py'
```
