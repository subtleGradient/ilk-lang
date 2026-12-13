# Signed balance controls for two tensor jets

Binyamin uses a [unit timelike direction and its spatial projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
to separate symmetric packing from skew slip and rotation. On the
[linear stress branch](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
he subtracts the flat baseline, then balances the [first slot of raised
total stress](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Identifying skew strain with plastic distortion makes its [covariant
gradient the torsion](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
Only zero symmetric contortion justifies adding half the torsion to
Levi-Civita. The [defect-free weak-load argument](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
uses raised skew divergence for spatial outputs and a separate lower
cyclic sum. Replacing the full gradient by that sum would erase the
nonzero torsion in the second control. See the [tensor guide](../../sources/wiki/tensor.md).

## Center predictions

Given only the synthetic [AMTGRID1 samples](TENSOR.md#recording-contract)
at the center and its axial neighbors, derive the signed divergences
and contracted cyclic sum below. Coordinates are center-relative,
`t=x⁰` in the recording's length units, `x=x¹`, `y=x²`. Both jets have
uniform `pᵢ=S^0i=0`. With `f(s)=1/8+s/16`, the lower skew entries are:

1. **Rotation:** uniform `q=3/4`, `A₁₂=f(t)`.
2. **Null:** uniform `q=1`, `A₀₂=A₁₂=f(t+x)`, i.e. `A=f(t+x) (dt+dx)∧dy`.

Include skew mates; all other independent skew entries vanish. Centered
differences reproduce these affine slopes exactly in real arithmetic.
These are hand-derived mathematical targets for the offline reader.
No load history, evolution or physical admissibility is inferred.

Every column below gives the **time** component of a raised vector;
all spatial components are zero. `D` is total divergence divided by
constant `Pc`. `H` lifts only the derivative in torsion.

| Jet | Connection | H | Partial | Trace × total | Output × symmetric | Output × skew | D⁰ |
|---|---|---|---:|---:|---:|---:|---:|
| Rotation | Partial or Levi-Civita | — | 0 | 0 | 0 | 0 | 0 |
| Rotation | Half | η⁻¹ | 0 | 0 | 0 | −1/128 | **−1/128** |
| Rotation | Half | S⁻¹ | 0 | 0 | 0 | −1/96 | **−1/96** |
| Rotation | Metric | η⁻¹ | 0 | 9/8192 | 1/384 | −1/128 | **−101/24576** |
| Rotation | Metric | S⁻¹ | 0 | 9/8192 | 1/384 | −1/96 | **−55/8192** |
| Null | All six choices | as applicable | 0 | 0 | 0 | 0 | **0** |

With `r` **down**, `A^al Z_arl` in `(0,1,2,3)` order is **`(−1/64,0,0,0)`**
for rotation and **`(0,0,0,0)`** for null, independent of the connection.
There is no half factor or final time raise here.

## Conventions and uniqueness

Extend the [action's raising convention](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
to stress. With `η=diag(−1,1,1,1)`, `d=1−q`, the [sample reconstruction](TENSOR.md#two-representations-different-scopes)
gives constant `S=diag(−q,1/q,1/q,1/q)`, so Levi-Civita vanishes.
At `q=1` no frame inversion is needed. Use [derivative-first slots](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825)
and the two products in v6.1 [`covariant_metric_divergence`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
on the normalized **deviation**:

```text
M = η⁻¹(S−η)η⁻¹ = diag(d,d/q,d/q,d/q)     Π^ab = M^ab + A^ab
D^b = ∂_a Π^ab + Γ^a_al Π^lb + Γ^b_al M^al + Γ^b_al A^al
Z_arl = ∂_a A_rl + ∂_r A_la + ∂_l A_ar
T^b_ij = Γ^b_ij − Γ^b_ji
       = H^br (∂_r A_ij − Γ^p_ri A_pj − Γ^p_rj A_ip).
```

Our [two completions and two lifts](../../sources/TENSOR-AFFINE-DOMAIN.md#choose-a-lift-and-a-completion-separately)
impose either `Γ=T/2` (half) or `Γ_aij=−Γ_jia` (metric, output lowered
with `S`). It suffices to exhibit a solution. The [contraction bound](../../sources/TENSOR-AFFINE-DOMAIN.md#sufficient-test-and-proof)
`2k ‖SH‖∞ ‖(S⁻¹A)ᵀ‖∞` with maximum row sums and worst `k=3/2` is
`3/8` or `9/32` for rotation (`η⁻¹` or `S⁻¹`), and `3/4` for null.
All are below one, so the solutions at the center are unique.

## Rotation: a plane calculation

Write `F=f(0)=1/8`, `g=f′=1/16`. Only `∂₀ A₁₂=g` and its mate
survive. Neither enters `∂_a A^ab`. But `Z₀₁₂=g`, so the two orders
in `A^al Z_a0l` give `F(−g)−Fg=−2Fg`.

On the 12 plane let `E₁₂=−E₂₁=1`, `E²=−I`. Put `h₀=−H⁰⁰`,
`h=H¹¹=H²²`; the pairs are `(1,1)` and `(1/q,q)`. Try just these
blocks, with all unlisted components zero:

```text
R_ij = Γ^0_ij      X_ij = Γ^i_j0      Y_ij = Γ^i_0j      i,j ∈ {1,2}.
R − Rᵀ = −h₀(g − F tr Y) E
X − Y  =  h F Xᵀ E.
```

Indeed the two lower-slot corrections to `∇₀ A₁₂` sum to `−F tr Y`;
`∇ᵢ A_j0 = −Γ^p_i0 A_jp = F(XᵀE)_ij`. All other gradients vanish
apart from skew mates. For **half**, `X=Y=0`, `R=−h₀g E/2` solves
both equations and the completion. Only `F(R₁₂−R₂₁)=−h₀Fg` contributes.

For **metric**, lowering the output gives `X=q²Rᵀ` and skew `Y`.
Set `X=u I+v E`; then `XᵀE=v I+u E`. The first equation fixes `v`,
the symmetric part of the second fixes `u`, and its skew part fixes `Y`:

```text
v = q² h₀ g/2       u = h F v       Y = (v−h F u) E
R = (u I−v E)/q².
```

Thus `Γ^a_a0=2u=q²Fg=9/2048` since `h h₀=1`. In the time column
the trace multiplies `d`, the output diagonal contributes
`(2u/q²)(d/q)`, and the skew pair contributes `−h₀Fg`. Their sum is
`2u d(1+q⁻³)−h₀Fg`. Spatial outputs vanish: the trace has only its
time entry, `Π^0i=0`, and both `X,Y` multiply mixed entries that vanish.

## Null: cancellation with nonzero torsion

Let `n=dt+dx`, `m=dy`, `B=n∧m`. Here `S=η`, `M=0`, `A=F B` at the
center and `∂_r A_ij=g n_r B_ij`. Both lifts coincide. The raised
partial in column 2 is `−g+g=0`; the others vanish separately.
`Z=0` because `n∧B=0`. Since `n²=n·m=0`, `n^p B_pj=0`. Try

```text
T^b_ij = g n^b B_ij
half:    Γ^b_ij = (g/2) n^b B_ij
metric:  Γ^b_ij = g n_i B^b_j,       B^b_j = η^bp B_pj.
```

Both differences give the stated torsion. The metric candidate is
skew in the lowered output and last slot. For half, each covariant
correction vanishes by contraction with `n`. For metric the products
inside the two corrections are proportional to `B^p_i B_pj=n_i n_j`
and `B^p_j B_ip=−n_j n_i`, so they cancel. This verifies the implicit
gradient in both cases. The trace vanishes by `n^p B_pj=0`; the last
product is `T^b_ij A^ij/2=0` since `B_ij B^ij=2(−1+1)=0`.
